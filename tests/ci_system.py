"""Apply and undo the catalogue on real Windows. Only for disposable CI machines.

Not collected by unittest. Refuses to run unless the workflow explicitly allows it.
"""

import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path

from fearlessboost import startup
from fearlessboost.catalog import Catalog
from fearlessboost.core import engine as core
from fearlessboost.core.audit import History
from fearlessboost.core.system import WindowsSystem, system32

if os.environ.get("GITHUB_ACTIONS") != "true" or os.environ.get("FEARLESSBOOST_SYSTEM_TESTS") != "1":
    sys.exit("This script changes Windows settings and only runs on the CI machine.")


# Windows may refuse these. Then the app has to say so and leave the previous state.
MAY_REFUSE = ("risky.edge_remove", "risky.defender_cloud_off", "risky.defender_pua_off", "risky.defender_tasks_off",
              "risky.realtime_off", "risky.webview_remove", "graphics.visual_c", "games.process_lasso")


def state(system, action) -> dict:
    return {step.key: (step, step.read(system)) for step in action.steps(system)}


def main() -> int:
    system = WindowsSystem(allow_writes=True)
    system.reg_set("HKCU", startup.RUN, "FearlessBoostTest", "REG_SZ", r"C:\Windows\notepad.exe")
    system.power_activate("381b4222-f694-41f0-9685-ff5bb260df2e")  # these machines start on High performance
    engine = core.Engine(Catalog(), History(Path(tempfile.mkdtemp())))
    actions = [*engine.catalog.actions,
               startup.action({"source": "user", "name": "FearlessBoostTest", "enable": False})]
    failures = 0
    rules = ""
    for action in actions:
        if action.id == "games.process_lasso_cs2" and system.lasso_path():
            # Setup leaves the window open. A person exits it from the tray icon.
            subprocess.run([system32("taskkill.exe"), "/f", "/im", "ProcessLasso.exe"], check=False)
            time.sleep(5)
            rules = system.lasso_config()
        plan = engine.plan(system, [action])
        item = plan.items[0]
        if item.status != core.READY:
            print(f"SKIP  {action.id}: {item.status} {item.reason}")
            continue
        before = state(system, action)
        consent = action.id if action.tier == "risky" else ""
        entry = engine.apply(system, plan, plan.fingerprint, consent)["entries"][0]
        undone = engine.undo(system, engine.history.all()[0]["id"], 0) if engine.can_undo(entry) else entry
        system.refresh()
        good = entry["status"] == core.COMPLETED or undone["status"] == core.REVERTED
        time.sleep(1)  # give Windows a moment to write a value back, as it did for startup flags
        after = state(system, action)
        for key, (step, value) in before.items():
            if entry["status"] == core.COMPLETED and not step.reversible:
                same = step.satisfied(step.read(system))
            else:
                same = key in after and step.same(after[key][1], value)
            if not same:
                good = False
                print(f"      {key}\n        before {value}\n        after  {after.get(key, ('', 'gone'))[1]}")
        refused = entry["status"] == core.FAILED and action.id in MAY_REFUSE
        failures += not good and not refused
        print(f"{'PASS' if good else 'REFUSED' if refused else 'FAIL'}  {action.id}: {undone['status']} {undone.get('detail', '')}")
        for step in undone["steps"]:
            if step.get("detail") or not good and step["status"] != core.REVERTED:
                print(f"      {step['label']}: {step['status']} {step.get('detail', '')}")
    if rules:
        missing = [line for line in rules.splitlines() if line not in system.lasso_config().splitlines()]
        print("Process Lasso configuration:", system.lasso_path(), "changed lines:", missing)
        failures += bool(missing)
    system.reg_delete_value("HKCU", startup.RUN, "FearlessBoostTest")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
