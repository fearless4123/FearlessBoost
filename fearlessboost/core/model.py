"""Action contract (docs/ARCHITECTURE.md): what a reviewed change is allowed to be.

An ``Action`` never contains a command line. It lists ``Step`` objects, and each step
knows how to read, write and describe exactly one target.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from typing import Callable

State = dict  # JSON-compatible description of a target's state


class Step:
    """One target. ``read`` and ``write`` use the same state format, so undo is a write."""

    kind = ""
    reversible = True
    desired: State

    @property
    def target(self) -> dict:
        raise NotImplementedError

    @property
    def key(self) -> str:
        return json.dumps([self.kind, self.target], sort_keys=True)

    def read(self, system) -> State:
        raise NotImplementedError

    def write(self, system, state: State) -> None:
        raise NotImplementedError

    def satisfied(self, state: State) -> bool:
        return self.same(state, self.desired)

    def same(self, left: State, right: State) -> bool:
        return left == right

    def label(self) -> str:
        raise NotImplementedError

    def show(self, state: State) -> str:
        raise NotImplementedError


@dataclass(frozen=True)
class RegistryStep(Step):
    hive: str
    path: str
    name: str
    type: str
    value: object
    accept: tuple = ()  # values that already do the same or more

    kind = "registry"

    @property
    def desired(self) -> State:
        return {"exists": True, "type": self.type, "value": self.value}

    @property
    def target(self) -> dict:
        return {"hive": self.hive, "path": self.path, "name": self.name}

    def read(self, system) -> State:
        found = system.reg_get(self.hive, self.path, self.name)
        if found:
            return {"exists": True, "type": found[0], "value": found[1]}
        state: State = {"exists": False}
        # Remember which keys the write will create, so undo can remove exactly those.
        parts = self.path.split("\\")
        for depth in range(1, len(parts) + 1):
            if not system.reg_key_exists(self.hive, "\\".join(parts[:depth])):
                state["missing_from"] = depth
                break
        return state

    def write(self, system, state: State) -> None:
        if state["exists"]:
            system.reg_set(self.hive, self.path, self.name, state["type"], state["value"])
            return
        system.reg_delete_value(self.hive, self.path, self.name)
        parts = self.path.split("\\")
        for depth in range(len(parts), state.get("missing_from", len(parts) + 1) - 1, -1):
            if not system.reg_delete_empty_key(self.hive, "\\".join(parts[:depth])):
                break

    def satisfied(self, state: State) -> bool:
        return self.same(state, self.desired) or state["exists"] and state["value"] in self.accept

    def same(self, left: State, right: State) -> bool:
        fields = ("exists", "type", "value")
        return [left.get(f) for f in fields] == [right.get(f) for f in fields]

    def label(self) -> str:
        return f"{self.hive}\\{self.path} : {self.name or '(Default)'}"

    def show(self, state: State) -> str:
        if not state["exists"]:
            return "not set"
        return '""' if state["value"] == "" else str(state["value"])


@dataclass(frozen=True)
class PowerPlanStep(Step):
    """Switch the active plan. Plans named in ``accept`` already count as satisfied."""

    guid: str
    name: str
    accept: tuple[str, ...] = ()

    kind = "power_plan"

    @property
    def desired(self) -> State:
        return {"guid": self.guid, "name": self.name}

    @property
    def target(self) -> dict:
        return {"setting": "active_plan"}

    def read(self, system) -> State:
        guid = system.power_active()
        return {"guid": guid, "name": system.power_plans().get(guid, guid)}

    def write(self, system, state: State) -> None:
        system.power_activate(state["guid"])

    def same(self, left: State, right: State) -> bool:
        return left["guid"] == right["guid"]

    def satisfied(self, state: State) -> bool:
        return self.same(state, self.desired) or state["name"] in self.accept

    def label(self) -> str:
        return "Active power plan"

    def show(self, state: State) -> str:
        return state["name"]


@dataclass(frozen=True)
class Action:
    id: str
    title: str
    summary: str
    benefit: str
    risk: str
    category: str
    # Returns the concrete steps for this computer. An empty list means "not available here".
    steps: Callable[[object], list[Step]]
    version: int = 1
    risk_level: str = "low"  # low, medium, high
    # "recommended": part of the suggested set. "optional": the user picks it.
    # "risky": lowers protection or removes much; only alone and with a separate consent.
    tier: str = "recommended"
    conflicts: tuple[str, ...] = ()  # actions that must not be in the same plan
    requires_admin: bool = False
    restart: str = ""  # "", "sign-in" or "restart"
    params: dict = field(default_factory=dict)
