"""Apply and undo the catalogue on real Windows. Only for disposable CI machines.

Not collected by unittest. Refuses to run unless the workflow explicitly allows it.
"""

import os
import sys
import tempfile
from pathlib import Path

from fearlessboost import startup
from fearlessboost.catalog import Catalog
from fearlessboost.core import engine as core
from fearlessboost.core.audit import History
from fearlessboost.core.system import WindowsSystem

if os.environ.get("GITHUB_ACTIONS") != "true" or os.environ.get("FEARLESSBOOST_SYSTEM_TESTS") != "1":
    sys.exit("This script changes Windows settings and only runs on the CI machine.")


def state(system, action) -> dict:
    return {step.key: step.read(system) for step in action.steps(system)}


def main() -> int:
    system = WindowsSystem(allow_writes=True)
    system.reg_set("HKCU", startup.RUN, "FearlessBoostTest", "REG_SZ", r"C:\Windows\notepad.exe")
    engine = core.Engine(Catalog(), History(Path(tempfile.mkdtemp())))
    actions = [*engine.catalog.actions,
               startup.action({"source": "user", "name": "FearlessBoostTest", "enable": False})]
    failures = 0
    for action in actions:
        plan = engine.plan(system, [action])
        item = plan.items[0]
        if item.status != core.READY:
            print(f"SKIP  {action.id}: {item.status} {item.reason}")
            continue
        before = state(system, action)
        entry = engine.apply(system, plan, plan.fingerprint)["entries"][0]
        undone = engine.undo(system, engine.history.all()[0]["id"], 0) if engine.can_undo(entry) else entry
        good = entry["status"] == core.COMPLETED or undone["status"] == core.REVERTED
        after = state(system, action)
        for key in before:
            if after.get(key) != before[key]:
                good = False
                print(f"      {key}\n        before {before[key]}\n        after  {after.get(key)}")
        failures += not good
        print(f"{'PASS' if good else 'FAIL'}  {action.id}: {undone['status']} {undone.get('detail', '')}")
        for step in undone["steps"]:
            if step.get("detail"):
                print(f"      {step['label']}: {step['detail']}")
    system.reg_delete_value("HKCU", startup.RUN, "FearlessBoostTest")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
