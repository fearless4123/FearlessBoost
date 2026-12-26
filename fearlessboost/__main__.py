"""FearlessBoost Lite. Without a command, the desktop app opens."""

from __future__ import annotations

import argparse
import sys

from . import __version__
from .catalog import Catalog
from .core import engine as core
from .core.system import WindowsSystem


def show(plan: core.Plan) -> None:
    for item in plan.items:
        print(f"[{item.status:<11}] {item.action.id}: {item.action.title}")
        if item.status in (core.READY, core.NEEDS_ADMIN):
            for change in item.changes:
                step = change.step
                print(f"              {step.label()}: {step.show(change.before)} -> {step.show(step.desired)}")
        elif item.reason:
            print(f"              {item.reason}")


def command(options, engine: core.Engine) -> int:
    if options.command == "history":
        for session in engine.history.all():
            for index, entry in enumerate(session["entries"]):
                print(f"{session['id']} {index} [{entry['status']}] {entry['title']}")
        return 0
    if options.command == "undo":
        entry = engine.undo(WindowsSystem(allow_writes=True), options.session, options.index)
        print(f"[{entry['status']}] {entry['title']} {entry.get('detail', '')}")
        return 0 if entry["status"] == core.REVERTED else 1

    if options.actions == ["recommended"]:
        actions = engine.catalog.tier("recommended")
    else:
        actions = [engine.catalog.get(name) for name in options.actions] or engine.catalog.actions
    if None in actions:
        raise core.PolicyError(f"Unknown action: {options.actions[actions.index(None)]}")
    plan = engine.plan(WindowsSystem(), actions)
    show(plan)
    if options.command == "plan":
        return 0
    if not plan.ready:
        print("There is nothing to apply.")
        return 1
    risky = next((i.action for i in plan.ready if i.action.tier == "risky"), None)
    consent = ""
    if risky:
        print(f"Warning. {risky.risk}")
        consent = input(f"Type {risky.id} to accept this risk: ").strip()
    if input("Apply these changes? Type yes to continue: ").strip().lower() != "yes":
        print("Cancelled. Nothing was changed.")
        return 1
    session = engine.apply(WindowsSystem(allow_writes=True), plan, plan.fingerprint, consent, options.restore_point)
    for entry in session["entries"]:
        print(f"[{entry['status']}] {entry['title']} {entry.get('detail', '')}")
    return 0 if all(e["status"] == core.COMPLETED for e in session["entries"]) else 1


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="fearlessboost", description=__doc__)
    parser.add_argument("--version", action="version", version=__version__)
    parser.add_argument("--session-user", default="", help=argparse.SUPPRESS)
    commands = parser.add_subparsers(dest="command")
    commands.add_parser("plan", help="show what would change, read-only").add_argument("actions", nargs="*")
    apply = commands.add_parser("apply", help="show the plan, ask, then apply it")
    apply.add_argument("actions", nargs="+", help="action identifiers, or: recommended")
    apply.add_argument("--restore-point", action="store_true", help="create a Windows restore point first")
    commands.add_parser("history", help="list recorded changes")
    undo = commands.add_parser("undo", help="restore the previous values of one recorded action")
    undo.add_argument("session")
    undo.add_argument("index", type=int)
    options = parser.parse_args(argv)

    if sys.platform != "win32":
        print("FearlessBoost runs on Windows only.", file=sys.stderr)
        return 2
    if not options.command:
        from .ui.app import main as desktop
        return desktop(options.session_user)
    sys.stdout.reconfigure(errors="replace")
    try:
        return command(options, core.Engine(Catalog()))
    except (core.PolicyError, OSError, ValueError, IndexError, EOFError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
