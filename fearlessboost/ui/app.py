"""Application shell: navigation, background work, plan review and approval."""

from __future__ import annotations

import ctypes
import queue
import sys
import threading
import tkinter as tk
from pathlib import Path
from tkinter import messagebox, ttk

from .. import i18n
from ..catalog import Catalog
from ..core import engine as core
from ..core.audit import History, data_dir
from ..core.system import WindowsSystem
from ..games import Library
from ..i18n import t
from ..perflab import Runs
from ..settings import Settings
from . import optimize, pages, theme, tools
from .theme import BG, HEAD, LINE, MUTED, RAIL, SMALL, SOFT, TITLE, WARN, text

NAV = [
    ("Overview", pages.Overview), ("My PC", pages.MyPc), ("Optimize", optimize.Optimize),
    ("Games", pages.Games), ("Tools", tools.Tools), ("Performance Lab", pages.PerformanceLab),
    ("AI Assistant", pages.Assistant), ("History", pages.Activity), ("Settings", pages.Preferences),
]


class App(tk.Tk):
    def __init__(self, system=None, folder: Path | None = None, writer=None, catalog: Catalog | None = None):
        super().__init__()
        self.system = system or WindowsSystem()
        # Only used after an approval, for exactly one plan.
        self._writer = writer or (lambda: WindowsSystem(allow_writes=True))
        self.settings = Settings(folder)
        self.library = Library(folder)
        self.runs = Runs(folder)
        self.engine = core.Engine(catalog or Catalog(), History(folder / "history" if folder else None))
        self.folder = folder or data_dir()
        self.admin = self.system.is_admin()
        self.games_found: list = []
        self._jobs: queue.Queue = queue.Queue()
        self.title("FearlessBoost")
        theme.apply(self)
        self.minsize(1020, 680)
        width = min(1360, self.winfo_screenwidth() - 80)
        height = min(860, self.winfo_screenheight() - 120)
        self.geometry(f"{width}x{height}")
        self._icon()
        self.page = None
        self.build()
        self._drain()

    def _icon(self) -> None:
        image = tk.PhotoImage(width=32, height=32)
        image.put("#123746", to=(0, 0, 32, 32))
        for row in range(6, 26):
            left = 20 - (row - 6) // 2 if row > 11 else 8
            image.put("#68c6e3", to=(left, row, left + (6 if row > 11 else 17), row + 1))
        self.iconphoto(True, image)

    # -- shell --------------------------------------------------------------------

    def build(self, current: str = "Overview") -> None:
        i18n.set_language(self.settings.language)
        for child in self.winfo_children():
            child.destroy()
        rail = tk.Frame(self, bg=RAIL, width=220)
        rail.pack(side="left", fill="y")
        rail.pack_propagate(False)
        text(rail, "FearlessBoost", HEAD, padx=18, pady=(26, 22))
        self._nav = {}
        for name, _ in NAV:
            button = ttk.Button(rail, text=t(name), style="Nav.TButton", command=lambda n=name: self.show(n))
            if name == "Settings":
                button.pack(side="bottom", fill="x", padx=12, pady=(0, 18))
            else:
                button.pack(fill="x", padx=12, pady=2)
            self._nav[name] = button
        tk.Frame(self, bg=LINE, width=1).pack(side="left", fill="y")
        self._area = tk.Frame(self, bg=BG, padx=34, pady=24)
        self._area.pack(side="left", fill="both", expand=True)
        self.show(current)

    def show(self, name: str) -> None:
        if self.page:
            self.page.destroy()
        self.current = name
        for key, button in self._nav.items():
            button.configure(style="Current.Nav.TButton" if key == name else "Nav.TButton")
        self.page = dict(NAV)[name](self._area, self)
        self.page.pack(fill="both", expand=True)

    # -- background work ----------------------------------------------------------

    def run(self, work, done, failed=None) -> None:
        """Run ``work`` off the interface thread and hand its result to ``done``."""

        def job():
            try:
                self._jobs.put((done, work()))
            except Exception as error:  # noqa: BLE001 - shown to the user below
                self._jobs.put((failed or self.error, error))

        threading.Thread(target=job, daemon=True).start()

    def _drain(self) -> None:
        while True:
            try:
                callback, value = self._jobs.get_nowait()
            except queue.Empty:
                break
            try:
                callback(value)
            except tk.TclError:
                pass  # The page was closed while its work was running.
        self.after(80, self._drain)

    def error(self, error: Exception) -> None:
        messagebox.showerror("FearlessBoost", t(str(error)), parent=self)

    # -- approval -----------------------------------------------------------------

    def review(self, actions: list, after=None) -> None:
        """Read the current values, show the exact change and ask for approval."""
        self.run(lambda: self.engine.plan(self.system, actions), lambda plan: Review(self, plan, after))

    def apply(self, plan: core.Plan, approved: str, after=None, **options) -> None:
        wait = tk.Toplevel(self, bg=BG, padx=36, pady=26)
        wait.title("FearlessBoost")
        wait.transient(self)
        wait.protocol("WM_DELETE_WINDOW", lambda: None)  # a running change cannot be cancelled halfway
        text(wait, t("Applying the approved changes…"), HEAD)
        text(wait, t("Do not turn off the computer."), color=SOFT, pady=(4, 0))
        wait.grab_set()

        def failed(error):
            wait.destroy()
            self.error(error)

        def finished(session):
            wait.destroy()
            states = {entry["status"] for entry in session["entries"]}
            if states == {core.COMPLETED}:
                message = t("Change applied and verified.")
            elif core.COMPLETED in states:
                message = t("Some items were skipped. Review the details.")
            else:
                message = t("The change could not be completed. No further action was taken.")
            reason = next((entry["detail"] for entry in session["entries"] if entry.get("detail")), "")
            if reason:
                message += "\n\n" + t(reason)
            restart = {entry["restart"] for entry in session["entries"] if entry["status"] == core.COMPLETED}
            if "restart" in restart:
                message += "\n\n" + t("Restart Windows to finish.")
            elif "sign-in" in restart:
                message += "\n\n" + t("Takes effect after the next sign-in.")
            messagebox.showinfo("FearlessBoost", message, parent=self)
            (after or (lambda: self.show("History")))()

        self.run(lambda: self.engine.apply(self._writer(), plan, approved, **options), finished, failed)

    def undo(self, session_id: str, index: int, after) -> None:
        self.run(lambda: self.engine.undo(self._writer(), session_id, index), lambda entry: after(entry))

    def restart_as_admin(self) -> None:
        if not messagebox.askokcancel("FearlessBoost", t("FearlessBoost will close and ask Windows for "
                                      "administrator permission. Nothing is changed by this step."), parent=self):
            return
        root = Path(__file__).resolve().parents[2]
        arguments = f"-m fearlessboost --session-user {self.system.user_sid()}"
        runner = Path(sys.executable).with_name("pythonw.exe")
        program = str(runner if runner.is_file() else sys.executable)
        if ctypes.windll.shell32.ShellExecuteW(None, "runas", program, arguments, str(root), 1) > 32:
            self.destroy()


class Review(tk.Toplevel):
    """The plan: current value, proposed value, benefit, risk and recovery, then approval."""

    def __init__(self, app: App, plan: core.Plan, after=None):
        super().__init__(app, bg=BG, padx=28, pady=22)
        self.app, self.plan, self.after_apply = app, plan, after
        self.approved = plan.fingerprint
        self.title(t("Review change"))
        self.geometry(f"860x{min(680, app.winfo_height())}")
        self.transient(app)
        text(self, t("Review change"), TITLE)
        text(self, t("Nothing has been changed yet. Check each item before you approve."), color=SOFT, pady=(2, 14))
        bar = tk.Frame(self, bg=BG)
        bar.pack(side="bottom", fill="x", pady=(14, 0))
        self.confirm = ttk.Button(bar, text=t("Apply change"), style="Primary.TButton", command=self.accept)
        self.confirm.pack(side="right")
        ttk.Button(bar, text=t("Cancel"), command=self.destroy).pack(side="right", padx=8)
        if any(i.status == core.NEEDS_ADMIN for i in plan.items):
            ttk.Button(bar, text=t("Restart as administrator"), command=app.restart_as_admin).pack(side="left")
        scroll = theme.Scroll(self)
        scroll.pack(fill="both", expand=True)
        for item in plan.items:
            self._item(scroll.body, item)
        self.risky = next((i.action.id for i in plan.ready if i.action.tier == "risky"), "")
        self.agreed, self.point = tk.BooleanVar(self), tk.BooleanVar(self)
        if plan.ready and app.admin:
            self.point.set(any(i.action.risk_level != "low" for i in plan.ready))
            ttk.Checkbutton(bar, text=t("Create a restore point first"), variable=self.point,
                            style="Bar.TCheckbutton").pack(side="left")
        if self.risky:
            consent = ttk.Checkbutton(self, text=t("I have read the risk above and want this change anyway."),
                                      variable=self.agreed, command=self._allow, style="Bar.TCheckbutton")
            consent.pack(side="bottom", anchor="w", pady=(12, 0), before=scroll)
        self._allow()
        self.bind("<Escape>", lambda event: self.destroy())
        self.grab_set()
        self.confirm.focus_set()

    def _item(self, parent, item: core.PlanItem) -> None:
        action = item.action
        card = theme.Card(parent, padding=16)
        card.pack(fill="x", pady=(0, 10))
        text(card, pages.translate_title(action.title), HEAD)
        state = {
            core.READY: "", core.ALREADY: t("Already set. Nothing will change."),
            core.UNAVAILABLE: t("Not available on this system"),
            core.NEEDS_ADMIN: t("Administrator permission required"),
        }[item.status]
        if state:
            text(card, state, color=WARN if item.status == core.NEEDS_ADMIN else MUTED)
        if item.status in (core.ALREADY, core.UNAVAILABLE):
            return
        for change in item.changes[:40]:
            step = change.step
            text(card, step.label(), SMALL, MUTED, wrap=True, pady=(8, 0))
            text(card, f"{t(step.show(change.before))}  →  {t(step.show(step.desired))}", wrap=True)
        if len(item.changes) > 40:
            text(card, t("and {count} more", count=len(item.changes) - 40), SMALL, MUTED)
        pages.facts(card, action, reversible=all(c.step.reversible for c in item.changes))

    def _allow(self) -> None:
        allowed = self.plan.ready and (self.agreed.get() or not self.risky)
        self.confirm.state(["!disabled" if allowed else "disabled"])

    def accept(self) -> None:
        self.destroy()
        self.app.apply(self.plan, self.approved, self.after_apply, consent=self.risky,
                       restore_point=self.point.get())


def main(session_user: str = "") -> int:
    try:
        ctypes.windll.shcore.SetProcessDpiAwareness(1)
    except (AttributeError, OSError):
        pass
    system = WindowsSystem()
    # Elevating with another account would silently change that account's settings instead.
    if session_user and system.user_sid() != session_user:
        root = tk.Tk()
        root.withdraw()
        i18n.set_language(Settings().language)
        messagebox.showerror("FearlessBoost", t("Windows started the app as a different user. Sign in with an "
                             "administrator account and try again. Nothing was changed."))
        return 1
    App(system).mainloop()
    return 0
