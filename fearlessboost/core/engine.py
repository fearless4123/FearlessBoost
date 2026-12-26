"""Plan, approve, apply, verify and undo. This is the trust boundary.

The interface can only hand over action identifiers. Definitions come from the catalogue,
values are read again right before every write, and undo only touches targets that the
catalogue still lists for that action.
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field

from .audit import History
from .model import Action, State, Step

READY, ALREADY, UNAVAILABLE, NEEDS_ADMIN = "ready", "already", "unavailable", "needs_admin"
PENDING, COMPLETED, SKIPPED, FAILED, REVERTED = "pending", "completed", "skipped", "failed", "reverted"


class PolicyError(RuntimeError):
    """The request broke a safety rule. Nothing was changed."""


@dataclass
class Change:
    step: Step
    before: State


@dataclass
class PlanItem:
    action: Action
    status: str
    changes: list[Change] = field(default_factory=list)
    reason: str = ""


@dataclass
class Plan:
    items: list[PlanItem]

    @property
    def ready(self) -> list[PlanItem]:
        return [item for item in self.items if item.status == READY]

    @property
    def fingerprint(self) -> str:
        """Identifies exactly what was shown, so an approval cannot cover anything else."""
        shown = [
            [i.action.id, i.action.version, i.action.params,
             [[c.step.key, c.before, c.step.desired] for c in i.changes]]
            for i in self.ready
        ]
        return hashlib.sha256(json.dumps(shown, sort_keys=True).encode()).hexdigest()


class Engine:
    def __init__(self, catalog, history: History | None = None):
        self.catalog = catalog
        self.history = history or History()

    # -- preview ------------------------------------------------------------------

    def plan(self, system, actions: list[Action]) -> Plan:
        system.refresh()
        admin = system.is_admin()
        return Plan([self._inspect(system, action, admin) for action in actions])

    def _inspect(self, system, action: Action, admin: bool) -> PlanItem:
        try:
            changes = [Change(step, step.read(system)) for step in action.steps(system)]
        except Exception as error:  # noqa: BLE001 - one unreadable target must not hide the rest
            if action.requires_admin and not admin:
                return PlanItem(action, NEEDS_ADMIN, reason=str(error))
            return PlanItem(action, UNAVAILABLE, reason=str(error))
        if not changes:
            return PlanItem(action, UNAVAILABLE)
        needed = [c for c in changes if not c.step.satisfied(c.before)]
        if not needed:
            return PlanItem(action, ALREADY, changes)
        if action.requires_admin and not admin:
            return PlanItem(action, NEEDS_ADMIN, needed)
        return PlanItem(action, READY, needed)

    # -- apply --------------------------------------------------------------------

    def apply(self, system, plan: Plan, approved: str, consent: str = "", restore_point: bool = False) -> dict:
        """Apply a plan the user has approved. ``approved`` is the fingerprint they saw.

        ``consent`` is the identifier of a risky action the user agreed to separately.
        """
        if not plan.ready:
            raise PolicyError("There is nothing to apply.")
        if approved != plan.fingerprint:
            raise PolicyError("The plan is not the one that was approved.")
        for item in plan.ready:
            known = self.catalog.get(item.action.id, item.action.params)
            if known is None or known.version != item.action.version:
                raise PolicyError(f"Not in the reviewed catalogue: {item.action.id}")
        ready = {item.action.id: item.action for item in plan.ready}
        for action in ready.values():
            if set(action.conflicts) & set(ready):
                raise PolicyError("Two of the selected settings contradict each other.")
            if action.tier == "risky" and (len(ready) > 1 or consent != action.id):
                raise PolicyError("This change needs its own consent.")
        if restore_point:
            try:
                system.restore_point()
            except Exception as error:  # noqa: BLE001 - without the safety net, stop before any change
                raise PolicyError("No restore point could be created, so nothing was changed.") from error

        entries = [
            {
                "action": item.action.id,
                "version": item.action.version,
                "params": item.action.params,
                "title": item.action.title,
                "status": PENDING,
                "restart": item.action.restart,
                "steps": [
                    {"key": c.step.key, "label": c.step.label(), "reversible": c.step.reversible,
                     "before": c.before, "after": c.step.desired, "status": PENDING}
                    for c in item.changes
                ],
            }
            for item in plan.ready
        ]
        session = self.history.create("changes", entries)
        for item, entry in zip(plan.ready, entries):
            self._apply_item(system, item, entry, session)
        return session

    def _apply_item(self, system, item: PlanItem, entry: dict, session: dict) -> None:
        done: list[tuple[Change, dict]] = []
        for change, record in zip(item.changes, entry["steps"]):
            step = change.step
            try:
                if not step.same(step.read(system), change.before):
                    record.update(status=SKIPPED, detail="Changed since the preview.")
                    raise RuntimeError("A value changed since the preview.")
                step.write(system, step.desired)
                if not step.satisfied(step.read(system)):
                    # The write may have landed partly, so it is part of what gets undone.
                    done.append((change, record))
                    raise RuntimeError("Windows did not keep the new value.")
            except Exception as error:  # noqa: BLE001 - every failure must reach the record
                if record["status"] == PENDING:
                    record.update(status=FAILED, detail=str(error))
                for later in entry["steps"]:
                    if later["status"] == PENDING:
                        later["status"] = SKIPPED
                entry.update(status=FAILED, detail=str(error))
                self._undo_partial(system, done)
                self.history.save(session)
                return
            record["status"] = COMPLETED
            done.append((change, record))
            self.history.save(session)
        entry["status"] = COMPLETED
        self.history.save(session)

    @staticmethod
    def _undo_partial(system, done: list[tuple[Change, dict]]) -> None:
        for change, record in reversed(done):
            if not change.step.reversible:
                continue
            try:
                change.step.write(system, change.before)
                if not change.step.same(change.step.read(system), change.before):
                    raise RuntimeError("The previous value could not be verified.")
                record["status"] = REVERTED
            except Exception as error:  # noqa: BLE001
                record["detail"] = f"Could not restore the previous value: {error}"

    # -- undo ---------------------------------------------------------------------

    @staticmethod
    def can_undo(entry: dict) -> bool:
        # "pending" survives only when the app was interrupted right after a write.
        return any(s["status"] in (COMPLETED, PENDING) and s["reversible"] for s in entry.get("steps", []))

    def undo(self, system, session_id: str, index: int) -> dict:
        """Restore the recorded values of one action."""
        session = self.history.load(session_id)
        entry = session["entries"][index]
        action = self.catalog.get(entry["action"], entry.get("params", {}))
        if action is None:
            raise PolicyError("This action is no longer in the reviewed catalogue.")
        if action.requires_admin and not system.is_admin():
            raise PolicyError("Administrator permission required")
        # History files are user-writable, so they never decide *which* target is written.
        allowed = {step.key: step for step in action.steps(system)}
        problems = 0
        for record in reversed(entry["steps"]):
            if record["status"] not in (COMPLETED, PENDING) or not record["reversible"]:
                continue
            step = allowed.get(record["key"])
            try:
                if step is None:
                    raise RuntimeError("The target is no longer available.")
                if not step.same(step.read(system), record["after"]):
                    raise RuntimeError("Changed by something else since; left as it is.")
                step.write(system, record["before"])
                if not step.same(step.read(system), record["before"]):
                    raise RuntimeError("The previous value could not be verified.")
                record["status"] = REVERTED
                record.pop("detail", None)
            except Exception as error:  # noqa: BLE001
                problems += 1
                record["detail"] = str(error)
            self.history.save(session)
        entry["status"] = COMPLETED if problems else REVERTED
        entry["detail"] = "Some items were skipped. Review the details." if problems else ""
        self.history.save(session)
        return entry
