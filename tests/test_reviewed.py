"""Safety rules and round trips of the reviewed settings, on the simulated Windows."""

import copy
import re
import tempfile
import unittest
from pathlib import Path

from fearlessboost import guides, reviewed
from fearlessboost.catalog import HIGH_PERFORMANCE, Catalog
from fearlessboost.core import engine as core
from fearlessboost.core.audit import History

from .fake import FakeSystem

ROOT = Path(__file__).resolve().parents[1]


class Reviewed(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.system = FakeSystem.with_hardware()
        self.catalog = Catalog()
        self.engine = core.Engine(self.catalog, History(Path(folder.name)))

    def plan(self, *names):
        return self.engine.plan(self.system, [self.catalog.get(name) for name in names])

    def apply(self, *names, **options):
        plan = self.plan(*names)
        return self.engine.apply(self.system, plan, plan.fingerprint, **options)


class ConsentCase(Reviewed):
    def test_risky_action_needs_its_own_consent(self):
        for consent in ("", "risky.lsa_off", "yes"):
            with self.assertRaises(core.PolicyError):
                self.apply("risky.smartscreen_off", consent=consent)
        self.assertEqual([], self.system.writes)
        session = self.apply("risky.smartscreen_off", consent="risky.smartscreen_off")
        self.assertEqual("completed", session["entries"][0]["status"])

    def test_risky_action_cannot_travel_with_others(self):
        for other in ("windows.game_mode", "risky.lsa_off"):
            with self.assertRaises(core.PolicyError):
                self.apply("risky.smartscreen_off", other, consent="risky.smartscreen_off")
        self.assertEqual([], self.system.writes)

    def test_contradicting_actions_are_rejected(self):
        with self.assertRaises(core.PolicyError):
            self.apply("power.gaming_plan", "power.high_performance")
        self.assertEqual([], self.system.writes)

    def test_failed_restore_point_stops_everything(self):
        self.system.restore_points = False
        with self.assertRaises(core.PolicyError):
            self.apply("windows.game_mode", restore_point=True)
        self.assertEqual([], self.system.writes)
        self.assertEqual([], self.engine.history.all())

    def test_refused_defender_change_is_reported(self):
        self.system.tamper_protection = True
        entry = self.apply("risky.defender_pua_off", consent="risky.defender_pua_off")["entries"][0]
        self.assertEqual("failed", entry["status"])
        self.assertEqual(1, self.system.defender["PUAProtection"])


class CatalogueCase(Reviewed):
    def steps(self, *tiers):
        return [(a, step) for a in self.catalog.tier(*tiers) for step in a.steps(self.system)]

    def test_recommended_set_applies_and_reverts_as_a_whole(self):
        names = [a.id for a in self.catalog.tier("recommended")]
        before = copy.deepcopy((self.system.registry, self.system.plans, self.system.active))
        session = self.apply(*names)
        self.assertEqual({"completed"}, {e["status"] for e in session["entries"]}, session["entries"])
        self.assertEqual([], self.plan(*names).ready)
        for index in reversed(range(len(session["entries"]))):
            entry = self.engine.undo(self.system, session["id"], index)
            self.assertEqual("reverted", entry["status"], entry)
        self.assertEqual(before, (self.system.registry, self.system.plans, self.system.active))

    def test_every_action_applies_and_reversible_ones_restore_the_state(self):
        for action in self.catalog.actions:
            with self.subTest(action.id):
                self.system = FakeSystem.with_hardware()
                before = self.system.snapshot()
                plan = self.plan(action.id)
                self.assertEqual("ready", plan.items[0].status, plan.items[0].reason)
                consent = action.id if action.tier == "risky" else ""
                session = self.engine.apply(self.system, plan, plan.fingerprint, consent)
                entry = session["entries"][0]
                self.assertEqual("completed", entry["status"], entry)
                if self.engine.can_undo(entry):
                    self.assertEqual("reverted", self.engine.undo(self.system, session["id"], 0)["status"])
                    self.assertEqual(before, self.system.snapshot())

    def test_actions_that_can_be_combined_never_share_a_target(self):
        owners: dict[str, object] = {}
        for action, step in self.steps("recommended", "optional"):
            other = owners.setdefault(step.key, action)
            if other is not action:
                self.assertTrue(other.id in action.conflicts or action.id in other.conflicts,
                                f"{other.id} and {action.id}: {step.key}")

    def test_conflicts_are_known_and_mutual(self):
        for action in self.catalog.actions:
            for name in action.conflicts:
                self.assertIn(action.id, self.catalog.get(name).conflicts)

    def test_essential_protection_is_out_of_reach_for_every_action(self):
        blocked = ("realtime", "real-time", "firewallpolicy", "mpssvc", "windowsupdate", "wuauserv", "enablelua",
                   "tamperprotection", "windefend", "disableantispyware")
        for action, step in self.steps("recommended", "optional", "risky"):
            self.assertFalse([b for b in blocked if b in step.key.lower()], action.id)

    def test_only_separate_consent_lowers_protection(self):
        watched = ("defender", "smartscreen", r"\lsa", "mitigationoptions", r"\ci\config")
        for action, step in self.steps("recommended", "optional"):
            self.assertFalse([w for w in watched if w in step.key.lower().replace("\\\\", "\\")], action.id)

    def test_recommended_actions_can_be_undone(self):
        for action, step in self.steps("recommended"):
            self.assertTrue(step.reversible, action.id)

    def test_user_tools_are_never_on_the_removal_list(self):
        names = {step.name for step in self.catalog.get("risky.all_apps").steps(self.system)}
        self.assertFalse(names & {"Microsoft.WindowsStore", "Microsoft.ScreenSketch", "Microsoft.SecHealthUI",
                                  "MicrosoftCorporationII.WindowsSubsystemForLinux", "Microsoft.VisualStudioCode",
                                  "Microsoft.DesktopAppInstaller", "Microsoft.4297127D64EC6"})

    def test_every_action_is_documented(self):
        text = (ROOT / "docs" / "SETTINGS_RESEARCH.md").read_text(encoding="utf-8")
        for action in self.catalog.actions:
            if not action.id.startswith("app."):
                self.assertIn(f"`{action.id}`", text)


class StepCase(Reviewed):
    def test_stricter_existing_value_is_kept(self):
        self.system.put("HKLM", reviewed.POLICIES + r"\Windows\DataCollection", "AllowTelemetry", "REG_DWORD", 0)
        self.assertEqual("already", self.plan("privacy.diagnostics").items[0].status)

    def test_existing_bitsum_plan_is_left_alone(self):
        self.system.plans[HIGH_PERFORMANCE] = "Bitsum Highest Performance"
        self.system.active = HIGH_PERFORMANCE
        self.assertEqual("already", self.plan("power.gaming_plan").items[0].status)

    def test_windows_11_settings_are_unavailable_on_windows_10(self):
        self.system.put("HKLM", r"SOFTWARE\Microsoft\Windows NT\CurrentVersion", "CurrentBuildNumber", "REG_SZ", "19045")
        self.assertEqual("unavailable", self.plan("windows.widgets").items[0].status)

    def test_virtual_adapters_and_missing_options_are_skipped(self):
        steps = self.catalog.get("network.adapter_power").steps(self.system)
        self.assertEqual({"PnPCapabilities", "*EEE"}, {s.name for s in steps})
        self.assertEqual(1, len({s.path for s in steps}))

    def test_runtime_names_are_told_apart(self):
        steps = {s.package: s.display for s in self.catalog.get("graphics.visual_c").steps(self.system)}
        samples = {"Microsoft Visual C++ 2005 Redistributable": "2005.x86",
                   "Microsoft Visual C++ 2005 Redistributable (x64)": "2005.x64",
                   "Microsoft Visual C++ 2010  x64 Redistributable - 10.0.40219": "2010.x64",
                   "Microsoft Visual C++ 2013 Redistributable (x86) - 12.0.40664": "2013.x86",
                   "Microsoft Visual C++ 2015-2022 Redistributable (x64) - 14.40.33810": "2015+.x64",
                   "Microsoft Visual C++ v14 Redistributable (x86) - 14.50.35719": "2015+.x86"}
        for display, expected in samples.items():
            self.assertEqual([f"Microsoft.VCRedist.{expected}"],
                             [package for package, pattern in steps.items() if re.search(pattern, display)])

    def test_islc_limits(self):
        for installed, limit in ((15.8, 6144), (31.7, 12288), (63.6, 24576)):
            self.assertEqual(limit, guides.standby_limit_mb(int(installed * 2**30)))


if __name__ == "__main__":
    unittest.main()
