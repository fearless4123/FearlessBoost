"""Collect every interface string, so a missing translation fails a test."""

import ast
from pathlib import Path

from fearlessboost import cleanup, guides
from fearlessboost.catalog import Catalog
from fearlessboost.ui import optimize, pages, tools

PACKAGE = Path(pages.__file__).resolve().parents[1]
# Shown through t() from data, not from a literal argument.
DATA = [
    "Processor", "Logical processors", "Graphics", "Memory", "Storage", "Mainboard", "Firmware", "Windows",
    "Windows build", "Enabled", "Disabled", "Startup", "not set", "Enable startup entry", "Disable startup entry",
    "Changes whether this app opens when you sign in. The app itself is not changed.",
    "Shorter sign-in and less background activity.", "The app opens at sign-in.",
    "Features that rely on the app running in the background may not work until you open it.",
    "Startup Manager", "Processes", "Cleanup Studio", "Storage Explorer", "Network Check",
    "Can be changed", "Already set", "Not available on this system", "Administrator permission required",
    "Profile available", "Not configured", "Added manually", "Run", "Test conditions",
    "Changed since the preview.", "A value changed since the preview.", "Windows did not keep the new value.",
    "The target is no longer available.", "Changed by something else since; left as it is.",
    "The previous value could not be verified.", "Some items were skipped. Review the details.",
    "There is nothing to apply.", "The plan is not the one that was approved.",
    "This action is no longer in the reviewed catalogue.", "Choose an .exe file.",
    "Installed", "Not installed", "Reviewed settings", "Guides", "Separate consent", "Select recommended",
    "Select all", "Clear", "Two of the selected settings contradict each other.",
    "This change needs its own consent.", "No restore point could be created, so nothing was changed.",
    "Process Lasso is open. Exit it from its tray icon and try again.",
    "No frame time column was found. Use a PresentMon CSV capture.",
    "The capture is too short. At least 100 frames are needed.",
]


def collect() -> set[str]:
    found = set(DATA)
    for path in PACKAGE.rglob("*.py"):
        for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
            if isinstance(node, ast.Call) and getattr(node.func, "id", "") == "t" and node.args:
                found |= {n.value for n in ast.walk(node.args[0])
                          if isinstance(n, ast.Constant) and isinstance(n.value, str)}
    found -= {"detail", "status", "title", "name", "value"}
    for action in Catalog().actions:
        found |= {action.title.partition(": ")[0], action.summary, action.benefit, action.risk, action.category}
    for guide in guides.build(2**34):
        found |= {guide.title, guide.about, guide.caution, guide.link_label, *guide.steps}
    for title, about, *_ in cleanup.CATEGORIES.values():
        found |= {title, about}
    found |= {label for label, _ in pages.RISK.values()} | set(pages.RESTART.values())
    for module in (optimize, pages, tools):
        for item in vars(module).values():
            if isinstance(item, type):
                found |= {getattr(item, key, "") for key in ("title", "subtitle", "note")
                          if isinstance(getattr(item, key, ""), str)}
    found |= {name for name, _ in pages.PerformanceLab.METRICS.values()}
    found |= set(pages.Activity.STATES.values()) | set(pages.Activity.FILTERS)
    from fearlessboost.ui.app import NAV
    found |= {name for name, _ in NAV}
    return {text for text in found if text}


if __name__ == "__main__":
    from fearlessboost.i18n_tr import TURKISH
    for text in sorted(collect() - set(TURKISH)):
        print(repr(text))
