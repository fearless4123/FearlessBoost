import copy
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from fearlessboost import startup
from fearlessboost.catalog import BASE_ACTIONS, HIGH_PERFORMANCE, Catalog, registry
from fearlessboost.core import engine as core
from fearlessboost.core.audit import History
from fearlessboost.core.model import Action, RegistryStep

from .fake import FakeSystem

KEY = r"Software\Vendor\App"


def action(**changes):
    values = dict(id="test.two", title="Two values", summary="s", benefit="b", risk="r", category="Test",
                  steps=lambda s: [RegistryStep("HKCU", KEY, "A", "REG_DWORD", 1),
                                   RegistryStep("HKCU", KEY, "B", "REG_SZ", "x")])
    return Action(**{**values, **changes})


class Base(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.history = History(Path(folder.name))
        self.system = FakeSystem()
        self.action = action()
        self.engine = core.Engine(Catalog([*BASE_ACTIONS, self.action]), self.history)

    def apply(self, *actions):
        plan = self.engine.plan(self.system, list(actions))
        return self.engine.apply(self.system, plan, plan.fingerprint)


class EngineCase(Base):
    def test_preview_never_writes(self):
        self.system.writable = False
        plan = self.engine.plan(self.system, self.engine.catalog.actions)
        self.assertTrue(plan.ready)
        self.assertEqual([], self.system.writes)
        self.assertEqual([], self.history.all())

    def test_apply_verifies_and_undo_restores_the_exact_previous_state(self):
        self.system.add_key("HKCU", "Software")
        before = copy.deepcopy(self.system.registry)
        session = self.apply(self.action)
        self.assertEqual("completed", session["entries"][0]["status"])
        self.assertEqual(("REG_DWORD", 1), self.system.reg_get("HKCU", KEY, "A"))
        entry = self.engine.undo(self.system, session["id"], 0)
        self.assertEqual("reverted", entry["status"])
        self.assertEqual(before, self.system.registry)  # including the keys the write created

    def test_undo_restores_type_and_value(self):
        self.system.put("HKCU", KEY, "A", "REG_SZ", "old")
        session = self.apply(self.action)
        self.engine.undo(self.system, session["id"], 0)
        self.assertEqual(("REG_SZ", "old"), self.system.reg_get("HKCU", KEY, "A"))

    def test_undo_keeps_keys_that_something_else_now_uses(self):
        session = self.apply(self.action)
        self.system.put("HKCU", KEY, "Other", "REG_SZ", "keep")
        self.engine.undo(self.system, session["id"], 0)
        self.assertEqual({"Other": "keep"}, self.system.reg_values("HKCU", KEY))

    def test_wrong_approval_is_rejected(self):
        plan = self.engine.plan(self.system, [self.action])
        with self.assertRaises(core.PolicyError):
            self.engine.apply(self.system, plan, "something else")
        self.assertEqual([], self.system.writes)

    def test_action_outside_the_catalogue_is_rejected(self):
        plan = self.engine.plan(self.system, [action(id="not.reviewed")])
        with self.assertRaises(core.PolicyError):
            self.engine.apply(self.system, plan, plan.fingerprint)
        self.assertEqual([], self.system.writes)

    def test_value_changed_after_the_preview_is_not_overwritten(self):
        plan = self.engine.plan(self.system, [self.action])
        self.system.put("HKCU", KEY, "A", "REG_DWORD", 7)
        session = self.engine.apply(self.system, plan, plan.fingerprint)
        self.assertEqual("failed", session["entries"][0]["status"])
        self.assertEqual(("REG_DWORD", 7), self.system.reg_get("HKCU", KEY, "A"))

    def test_failure_rolls_the_action_back_and_is_reported(self):
        self.system.put("HKCU", KEY, "A", "REG_DWORD", 5)
        self.system.fail_on = "B"
        entry = self.apply(self.action)["entries"][0]
        self.assertEqual("failed", entry["status"])
        self.assertIn("denied", entry["detail"])
        self.assertEqual(["reverted", "failed"], [s["status"] for s in entry["steps"]])
        self.assertEqual(("REG_DWORD", 5), self.system.reg_get("HKCU", KEY, "A"))
        self.assertFalse(self.engine.can_undo(entry))

    def test_value_windows_does_not_keep_is_a_failure(self):
        self.system.ignore = "A"
        self.assertEqual("failed", self.apply(self.action)["entries"][0]["status"])

    def test_one_failure_does_not_stop_other_actions(self):
        self.system.fail_on = "A"
        session = self.apply(self.action, self.engine.catalog.get("windows.game_mode"))
        self.assertEqual(["failed", "completed"], [e["status"] for e in session["entries"]])

    def test_undo_leaves_later_changes_alone(self):
        session = self.apply(self.action)
        self.system.put("HKCU", KEY, "A", "REG_DWORD", 9)
        entry = self.engine.undo(self.system, session["id"], 0)
        self.assertEqual("completed", entry["status"])
        self.assertEqual(("REG_DWORD", 9), self.system.reg_get("HKCU", KEY, "A"))
        self.assertIsNone(self.system.reg_get("HKCU", KEY, "B"))

    def test_edited_history_cannot_reach_another_target(self):
        session = self.apply(self.action)
        path = self.history.folder / f"{session['id']}.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        other = RegistryStep("HKLM", r"SOFTWARE\Target", "Evil", "REG_DWORD", 1)
        data["entries"][0]["steps"][0].update(key=other.key, before=other.desired)
        path.write_text(json.dumps(data), encoding="utf-8")
        self.system.writes.clear()
        self.engine.undo(self.system, session["id"], 0)
        self.assertFalse([w for w in self.system.writes if w[1] == "HKLM"])

    def test_history_identifier_cannot_leave_the_folder(self):
        with self.assertRaises(ValueError):
            self.history.load("..\\..\\settings")

    def test_interrupted_run_can_be_undone(self):
        plan = self.engine.plan(self.system, [self.action])
        saved = self.history.save

        def crash(session):
            if any(s["status"] == "completed" for s in session["entries"][0]["steps"]):
                raise KeyboardInterrupt
            saved(session)

        self.history.save = crash
        with self.assertRaises(KeyboardInterrupt):
            self.engine.apply(self.system, plan, plan.fingerprint)
        self.history.save = saved
        session = self.history.all()[0]
        self.assertTrue(self.engine.can_undo(session["entries"][0]))
        self.engine.undo(self.system, session["id"], 0)
        self.assertIsNone(self.system.reg_get("HKCU", KEY, "A"))

    def test_admin_actions_wait_for_permission(self):
        self.system.admin = False
        locked = action(id="test.admin", requires_admin=True)
        plan = self.engine.plan(self.system, [locked])
        self.assertEqual("needs_admin", plan.items[0].status)
        self.assertEqual([], plan.ready)


class CatalogCase(Base):
    def test_power_plan_round_trip(self):
        session = self.apply(self.engine.catalog.get("power.high_performance"))
        self.assertEqual(HIGH_PERFORMANCE, self.system.active)
        self.engine.undo(self.system, session["id"], 0)
        self.assertEqual("Balanced", self.system.plans[self.system.active])

    def test_missing_power_plan_is_unavailable(self):
        del self.system.plans[HIGH_PERFORMANCE]
        plan = self.engine.plan(self.system, [self.engine.catalog.get("power.high_performance")])
        self.assertEqual("unavailable", plan.items[0].status)

    def test_already_set(self):
        self.system.put("HKCU", r"Software\Microsoft\GameBar", "AutoGameModeEnabled", "REG_DWORD", 1)
        plan = self.engine.plan(self.system, [self.engine.catalog.get("windows.game_mode")])
        self.assertEqual("already", plan.items[0].status)

    def test_no_action_touches_security_or_update_settings(self):
        blocked = ("windows defender", "windowsfirewall", "sharedaccess", "windowsupdate", "wuauserv", "\\lsa")
        for item in BASE_ACTIONS:
            for step in item.steps(self.system):
                self.assertFalse([b for b in blocked if b in step.key.lower().replace("\\\\", "\\")], item.id)

    @mock.patch.dict("os.environ", {"APPDATA": "missing", "ProgramData": "missing"})
    def test_startup_entry_round_trip(self):
        self.system.put("HKCU", startup.RUN, "Chat", "REG_SZ", r'"C:\Apps\chat.exe" --tray')
        item, = startup.items(self.system)
        self.assertEqual(("Chat", "Enabled"), (item.name, item.state))
        session = self.apply(startup.action({"source": "user", "name": "Chat", "enable": False}))
        self.assertEqual("Disabled", startup.items(self.system)[0].state)
        self.assertEqual(r'"C:\Apps\chat.exe" --tray', self.system.reg_values("HKCU", startup.RUN)["Chat"])
        self.engine.undo(self.system, session["id"], 0)
        self.assertEqual("Enabled", startup.items(self.system)[0].state)

    def test_startup_parameters_are_validated(self):
        for bad in ({}, {"source": "x", "name": "a", "enable": True}, {"source": "user", "name": "", "enable": True},
                    {"source": "user", "name": "a", "enable": "yes"}):
            self.assertIsNone(startup.action(bad))
        unknown = startup.action({"source": "user", "name": "Nobody", "enable": False})
        self.assertEqual("unavailable", self.engine.plan(self.system, [unknown]).items[0].status)

    def test_registry_helper(self):
        self.assertEqual("A", registry("HKCU", KEY, "A", "REG_DWORD", 1)(self.system)[0].name)


if __name__ == "__main__":
    unittest.main()
