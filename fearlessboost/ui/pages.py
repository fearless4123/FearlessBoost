"""Main screens. Titles and wording follow docs/UI_COPY.md."""

from __future__ import annotations

import os
import time
import tkinter as tk
from datetime import datetime
from tkinter import filedialog, messagebox, ttk

from .. import __version__, games as library, monitor, perflab, startup
from ..core import engine as core
from ..i18n import number, size, t
from . import theme
from .theme import BAD, BG, BOLD, CARD, GOOD, HEAD, MUTED, SMALL, SOFT, TITLE, VALUE, WARN, Card, text

RISK = {"low": ("Low risk", GOOD), "medium": ("Medium risk", WARN), "high": ("High risk", BAD)}
RESTART = {"restart": "Takes effect after a restart.", "sign-in": "Takes effect after the next sign-in."}


def translate_title(title: str) -> str:
    """Titles may carry a name after a colon ("Disable startup entry: Steam"). Keep the name."""
    head, colon, name = title.partition(": ")
    return f"{t(head)}: {name}" if colon else t(title)


def facts(parent, action, reversible: bool) -> None:
    """Expected effect, risk and recovery of an action."""
    text(parent, f"{t('Expected effect')}: {t(action.benefit)}", SMALL, SOFT, wrap=True, pady=(8, 0))
    label, color = RISK[action.risk_level]
    text(parent, f"{t(label)}: {t(action.risk)}", SMALL, color, wrap=True)
    notes = [t("Can be restored from History.") if reversible
             else t("Cannot be restored automatically by FearlessBoost.")]
    if action.restart:
        notes.append(t(RESTART[action.restart]))
    text(parent, " ".join(notes), SMALL, SOFT, wrap=True)


class Page(tk.Frame):
    title = subtitle = ""

    def __init__(self, parent, app):
        super().__init__(parent, bg=BG)
        self.app = app
        text(self, t(self.title), TITLE)
        text(self, t(self.subtitle), color=SOFT, pady=(2, 16))
        self.build()

    def build(self) -> None:
        raise NotImplementedError


class Overview(Page):
    title, subtitle = "Overview", "A clear view of your system."

    def build(self):
        self.cpu = monitor.CpuLoad()
        self.cpu.read()
        grid = tk.Frame(self, bg=BG)
        grid.pack(fill="x")
        self.cards = {}
        for column, name in enumerate(("Processor", "Graphics", "Memory", "Storage")):
            grid.columnconfigure(column, weight=1, uniform="card")
            card = Card(grid)
            card.grid(row=0, column=column, sticky="nsew", padx=(0 if column == 0 else 12, 0))
            text(card, t(name), SMALL, MUTED)
            self.cards[name] = (text(card, "", BOLD, wrap=True, pady=(8, 4)), text(card, "–", VALUE),
                                text(card, t("Checking system…"), SMALL, MUTED, wrap=True))
        row = tk.Frame(self, bg=BG)
        row.pack(fill="x", pady=16)
        row.columnconfigure((0, 1), weight=1, uniform="half")
        health = Card(row, t("System health"))
        health.grid(row=0, column=0, sticky="nsew", padx=(0, 12))
        text(health, t("Temperature readings"), SMALL, MUTED)
        text(health, f"{t('Processor')}   {t('Not available on this system')}", color=SOFT, pady=(6, 0))
        self.temperature = text(health, f"{t('Graphics')}   –", color=SOFT)
        self.updated = text(health, "", SMALL, MUTED, pady=(8, 0))
        session = Card(row, t("Current session"))
        session.grid(row=0, column=1, sticky="nsew")
        self.game = text(session, t("No active game detected."), color=SOFT)
        text(session, t("Live readings depend on available sensors."), SMALL, MUTED, pady=(8, 0))
        actions = Card(self, t("Recommended actions"))
        actions.pack(fill="x")
        self.advice = text(actions, t("Checking system…"), color=SOFT)
        theme.buttons(actions, (t("Review details"), lambda: self.app.show("Optimize")))
        self.app.run(lambda: monitor.inventory(self.app.system), self._names)
        self.app.run(self._advice, self._show_advice)
        if not self.app.games_found:
            self.app.run(lambda: self.app.library.scan(self.app.system),
                         lambda found: setattr(self.app, "games_found", found))
        self.sample()

    def _names(self, info):
        self.cards["Processor"][0]["text"] = info["Processor"] or t("Unknown")
        self.cards["Graphics"][0]["text"] = info["Graphics"].split("\n")[0].split(" (driver")[0] or t("Unknown")
        self.cards["Memory"][0]["text"] = t("{size} installed", size=size(monitor.memory()[1]))
        self.cards["Storage"][0]["text"] = os.environ.get("SystemDrive", "C:")

    def _advice(self):
        plan = self.app.engine.plan(self.app.system, self.app.engine.catalog.actions)
        return [i for i in plan.items if i.status in (core.READY, core.NEEDS_ADMIN)]

    def _show_advice(self, items):
        self.advice["text"] = t("{count} reviewed settings differ from the suggested value.",
                                count=len(items)) if items else t("No actions need your attention.")

    def sample(self):
        if not self.app.settings["monitoring"]:
            for _, _, note in self.cards.values():
                note["text"] = t("Monitoring is paused in Settings.")
            return
        self.app.run(self._read, self._show, lambda error: None)
        self.after(self.app.settings["refresh_seconds"] * 1000, self.sample)

    def _read(self):
        running = library.running(self.app.games_found, [p.path for p in monitor.processes()])
        return self.cpu.read(), monitor.gpu(), monitor.memory(), monitor.storage(), running

    def _set(self, name, value, note):
        self.cards[name][1]["text"], self.cards[name][2]["text"] = value, note

    def _show(self, reading):
        cpu, gpu, memory, disk, game = reading
        if cpu is not None:
            self._set("Processor", f"{number(cpu)}%", t("Current load"))
        if gpu:
            self._set("Graphics", f"{number(gpu['load'])}%", t("Current load"))
            self.temperature["text"] = f"{t('Graphics')}   {number(gpu['temperature'])} °C"
        else:
            self._set("Graphics", "–", t("Load is not available for this graphics card."))
            self.temperature["text"] = f"{t('Graphics')}   {t('Not available on this system')}"
        self._set("Memory", size(memory[0]), t("In use"))
        self._set("Storage", size(disk[0]), t("Used of {size}", size=size(disk[1])))
        self.updated["text"] = t("Last updated {time}", time=time.strftime("%H:%M:%S"))
        self.game["text"] = game.name if game else t("No active game detected.")


class MyPc(Page):
    title, subtitle = "My PC", "Hardware and Windows details."

    def build(self):
        self.card = Card(self)
        self.card.pack(fill="x")
        self.wait = text(self.card, t("Checking system…"), color=SOFT)
        text(self, t("Serial numbers and account names are not collected."), SMALL, MUTED, pady=10)
        self.app.run(lambda: monitor.inventory(self.app.system), self._show)

    def _show(self, info):
        self.wait.destroy()
        for name, value in info.items():
            row = tk.Frame(self.card, bg=CARD)
            row.pack(fill="x", pady=5)
            tk.Label(row, text=t(name), width=22, anchor="nw", bg=CARD, fg=MUTED).pack(side="left", anchor="n")
            tk.Label(row, text=value or t("Unknown"), anchor="w", justify="left", bg=CARD,
                     fg=theme.TEXT).pack(side="left", fill="x")


class Optimize(Page):
    title, subtitle = "Optimize", "Reviewed settings. Nothing changes until you approve it."

    def build(self):
        self.chosen: dict[str, tk.BooleanVar] = {}
        bar = tk.Frame(self, bg=BG)
        bar.pack(side="bottom", fill="x", pady=(12, 0))
        self.go = ttk.Button(bar, text=t("Review change"), style="Primary.TButton", command=self.review)
        self.go.pack(side="right")
        self.go.state(["disabled"])
        self.count = tk.Label(bar, bg=BG, fg=SOFT, text="")
        self.count.pack(side="right", padx=14)
        self.scroll = theme.Scroll(self)
        self.scroll.pack(fill="both", expand=True)
        self.wait = text(self.scroll.body, t("Checking system…"), color=SOFT)
        self.app.run(lambda: self.app.engine.plan(self.app.system, self.app.engine.catalog.actions), self._show)

    def _show(self, plan):
        self.wait.destroy()
        category = None
        for item in plan.items:
            if item.action.category != category:
                category = item.action.category
                text(self.scroll.body, t(category), HEAD, pady=(6, 8))
            self._row(item)
        self._update()

    def _row(self, item):
        action = item.action
        card = Card(self.scroll.body, padding=16)
        card.pack(fill="x", pady=(0, 10))
        value = tk.BooleanVar(self)
        box = ttk.Checkbutton(card, text=translate_title(action.title), variable=value, command=self._update)
        box.pack(anchor="w")
        state = {core.READY: ("Can be changed", SOFT), core.ALREADY: ("Already set", GOOD),
                 core.UNAVAILABLE: ("Not available on this system", MUTED),
                 core.NEEDS_ADMIN: ("Administrator permission required", WARN)}[item.status]
        text(card, t(state[0]), SMALL, state[1])
        text(card, t(action.summary), color=SOFT, wrap=True, pady=(4, 0))
        if item.status in (core.READY, core.NEEDS_ADMIN):
            self.chosen[action.id] = value
            facts(card, action, all(c.step.reversible for c in item.changes))
        else:
            box.state(["disabled"])

    def selected(self):
        return [a for a in self.app.engine.catalog.actions if a.id in self.chosen and self.chosen[a.id].get()]

    def _update(self):
        picked = len(self.selected())
        self.count["text"] = t("{count} selected", count=picked)
        self.go.state(["!disabled" if picked else "disabled"])

    def review(self):
        self.app.review(self.selected())


class Games(Page):
    title, subtitle = "Game Library", "Your installed games and saved profiles."

    def build(self):
        theme.buttons(self, (t("Scan library"), self.scan), (t("Add game"), self.add), pady=(0, 12))
        self.tree = theme.table(self, [(t("Game"), 320, "w"), (t("Source"), 150, "w"), (t("Profile"), 170, "w")])
        self.tree.bind("<<TreeviewSelect>>", lambda event: self._select())
        self.note = text(self, "", SMALL, MUTED, pady=(8, 0))
        self.row = theme.buttons(self, (t("Launch"), self.launch), (t("Open folder"), self.open),
                                 (t("Edit profile"), self.edit), (t("Review profile"), self.review))
        if self.app.games_found:
            self._fill(self.app.games_found)
        else:
            self.scan()

    def scan(self):
        self.note["text"] = t("Checking system…")
        self.app.run(lambda: self.app.library.scan(self.app.system), self._fill)

    def _fill(self, found):
        self.app.games_found = found
        self.tree.delete(*self.tree.get_children())
        for index, game in enumerate(found):
            state = "Profile available" if game.id in self.app.library.profiles else "Not configured"
            self.tree.insert("", "end", iid=str(index), values=(game.name, t(game.platform), t(state)))
        self.note["text"] = "" if found else t("No games found. Scan your library or add a game manually.")
        self._select()

    def game(self):
        picked = self.tree.selection()
        return self.app.games_found[int(picked[0])] if picked else None

    def _select(self):
        game = self.game()
        usable = [game and game.launch, game, game, game and game.id in self.app.library.profiles]
        for button, on in zip(self.row, usable):
            button.state(["!disabled" if on else "disabled"])

    def add(self):
        path = filedialog.askopenfilename(parent=self, filetypes=[(t("Programs"), "*.exe")])
        if path:
            try:
                self.app.library.add(os.path.normpath(path))
            except ValueError as error:
                self.app.error(error)
                return
            self.scan()

    def launch(self):
        # A launcher address built from a numeric or word-only id, or an .exe the user picked.
        os.startfile(self.game().launch)

    def open(self):
        if os.path.isdir(self.game().path):
            os.startfile(self.game().path)

    def review(self):
        wanted = self.app.library.profiles[self.game().id]
        actions = [a for a in map(self.app.engine.catalog.get, wanted) if a]
        self.app.review(actions, after=lambda: self.app.show("Games"))

    def edit(self):
        game = self.game()
        window = tk.Toplevel(self, bg=CARD, padx=24, pady=20)
        window.title(t("Edit profile"))
        window.transient(self.app)
        text(window, game.name, HEAD)
        text(window, t("Settings to review before you play. Saving a profile changes nothing in Windows."),
             SMALL, SOFT, pady=(2, 10))
        saved = self.app.library.profiles.get(game.id, [])
        values = {}

        def save():
            self.app.library.set_profile(game.id, [k for k, v in values.items() if v.get()])
            window.destroy()
            self._fill(self.app.games_found)

        theme.buttons(window, (t("Save profile"), save, "Primary.TButton"), (t("Cancel"), window.destroy),
                      side="bottom")
        actions = self.app.engine.catalog.actions
        area = theme.Scroll(window)
        area.canvas.configure(height=min(420, 40 * len(actions) + 20), width=560)
        area.pack(fill="both", expand=True)
        for action in actions:
            values[action.id] = tk.BooleanVar(window, action.id in saved)
            ttk.Checkbutton(area.body, text=translate_title(action.title),
                            variable=values[action.id]).pack(anchor="w", pady=3)
        window.bind("<Escape>", lambda event: window.destroy())
        window.grab_set()


class PerformanceLab(Page):
    title, subtitle = "Performance Lab", "Measure first. Compare with confidence."
    METRICS = {"average_fps": ("Average FPS", 1), "low_1_fps": ("1% Low", 1),
               "frametime_ms": ("Frametime", 2), "frametime_p99_ms": ("Frametime, 99th percentile", 2)}

    def build(self):
        text(self, t("FearlessBoost does not capture frames yet. Import a CSV file recorded with PresentMon."),
             SMALL, MUTED, pady=(0, 10))
        theme.buttons(self, (t("Import capture"), self.load, "Primary.TButton"), pady=(0, 10))
        self.tree = theme.table(self, [
            (t("Run"), 200, "w"), (t("Test conditions"), 220, "w"), (t("Run date"), 150, "w"),
            (t("Average FPS"), 110, "e"), (t("1% Low"), 100, "e"), (t("Frametime"), 110, "e")], 6)
        self.tree.configure(selectmode="extended")
        self.tree.bind("<<TreeviewSelect>>", lambda event: self._compare())
        panel = Card(self, t("Comparison"))
        panel.pack(fill="x", pady=(14, 0))
        self.result = text(panel, "", wrap=True, color=SOFT)
        self.export, = theme.buttons(panel, (t("Export report"), self.save))
        self._fill()

    def _fill(self):
        self.tree.delete(*self.tree.get_children())
        for index, run in enumerate(self.app.runs.items):
            self.tree.insert("", "end", iid=str(index), values=(
                run["name"], run["conditions"] or "–", run["date"].replace("T", " "),
                number(run["average_fps"], 1), number(run["low_1_fps"], 1),
                f"{number(run['frametime_ms'], 2)} ms"))
        self._compare()

    def _pair(self):
        picked = sorted(int(i) for i in self.tree.selection())
        return [self.app.runs.items[i] for i in picked] if len(picked) == 2 else None

    def _compare(self):
        pair = self._pair()
        self.export.state(["!disabled" if pair else "disabled"])
        if not pair:
            self.result["text"] = t("Select two runs to compare them.") if self.app.runs.items \
                else t("No benchmark runs yet.")
            return
        lines = []
        for key, before, after, change in perflab.compare(*pair):
            name, digits = self.METRICS[key]
            sign = "+" if change > 0 else ""
            lines.append(f"{t(name)}:  {number(before, digits)}  →  {number(after, digits)}"
                         f"   ({sign}{number(change, 1)}%)")
        self.result["text"] = "\n".join([*lines, "", t("Results vary by scene and system conditions.")])

    def load(self):
        path = filedialog.askopenfilename(parent=self, filetypes=[("PresentMon CSV", "*.csv")])
        if not path:
            return
        window = tk.Toplevel(self, bg=CARD, padx=24, pady=20)
        window.title(t("Import capture"))
        window.transient(self.app)
        fields = []
        for label, value in (("Run", os.path.splitext(os.path.basename(path))[0]), ("Test conditions", "")):
            text(window, t(label), SMALL, SOFT)
            entry = ttk.Entry(window, width=56)
            entry.insert(0, value)
            entry.pack(fill="x", pady=(2, 10))
            fields.append(entry)
        text(window, t("For example: resolution, graphics preset, scene, driver version."), SMALL, MUTED)

        def save():
            name, conditions = (f.get().strip() for f in fields)
            window.destroy()
            self.app.run(lambda: self.app.runs.add(name or t("Run"), conditions, path), lambda run: self._fill())

        theme.buttons(window, (t("Save run"), save, "Primary.TButton"), (t("Cancel"), window.destroy))
        window.bind("<Escape>", lambda event: window.destroy())
        window.grab_set()
        fields[0].focus_set()

    def save(self):
        pair = self._pair()
        path = filedialog.asksaveasfilename(parent=self, defaultextension=".md", filetypes=[("Markdown", "*.md")])
        if path:
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(perflab.report(*pair))


class Assistant(Page):
    title, subtitle = "AI Assistant", "Technical insight, without the noise."

    def build(self):
        card = Card(self, t("Not part of this edition"))
        card.pack(fill="x")
        text(card, t("The assistant is planned for the AI Edition and is not available yet. No model is installed "
                     "and nothing is sent anywhere."), color=SOFT, wrap=True)


class Activity(Page):
    title, subtitle = "Activity History", "A precise record of approved actions."
    STATES = {core.COMPLETED: "Completed", core.SKIPPED: "Skipped", core.FAILED: "Failed",
              core.REVERTED: "Reverted", core.PENDING: "Interrupted"}
    FILTERS = {"All activity": tuple(STATES), "Successful": (core.COMPLETED,),
               "Needs attention": (core.FAILED, core.SKIPPED, core.PENDING)}

    def build(self):
        self.filter = ttk.Combobox(self, values=[t(name) for name in self.FILTERS], state="readonly", width=22)
        self.filter.current(0)
        self.filter.pack(anchor="w", pady=(0, 10))
        self.filter.bind("<<ComboboxSelected>>", lambda event: self._fill())
        self.tree = theme.table(self, [(t("Action"), 430, "w"), (t("Result"), 130, "w"), (t("Time"), 160, "w")], 9)
        self.tree.bind("<<TreeviewSelect>>", lambda event: self._select())
        self.detail = Card(self)
        self.detail.pack(fill="x", pady=(12, 0))
        self.lines = text(self.detail, "", SMALL, SOFT, wrap=True)
        self.button, = theme.buttons(self.detail, (t("Restore previous setting"), self.undo))
        self._fill()

    def _fill(self):
        wanted = list(self.FILTERS.values())[self.filter.current()]
        self.rows = [(session, index, entry) for session in self.app.engine.history.all()
                     for index, entry in enumerate(session["entries"]) if entry["status"] in wanted]
        self.tree.delete(*self.tree.get_children())
        for position, (session, _, entry) in enumerate(self.rows):
            when = datetime.fromisoformat(session["time"]).strftime("%Y-%m-%d %H:%M")
            self.tree.insert("", "end", iid=str(position), values=(
                translate_title(entry["title"]), t(self.STATES[entry["status"]]), when))
        self._select()

    def _select(self):
        picked = self.tree.selection()
        self.row = self.rows[int(picked[0])] if picked else None
        self.button.state(["disabled"])
        if not self.row:
            self.lines["text"] = t("Select an entry to see the previous and new values.") if self.rows \
                else t("No recorded activity yet.")
            return
        entry = self.row[2]
        if entry["action"] == "cleanup":
            self.lines["text"] = t("Deleted: {size} in {count} files. {skipped} skipped.", size=size(entry["freed"]),
                                   count=number(entry["deleted"]), skipped=number(entry["skipped"]))
            return
        action = self.app.engine.catalog.get(entry["action"], entry.get("params", {}))
        lines = [t(entry["detail"])] if entry.get("detail") else []
        for step in entry["steps"][:10]:
            line = f"{step['label']}\n    {self._value(step['before'])}  →  {self._value(step['after'])}"
            line += f"   [{t(self.STATES[step['status']])}]"
            lines.append(line + (f"  {t(step['detail'])}" if step.get("detail") else ""))
        if len(entry["steps"]) > 10:
            lines.append(t("and {count} more", count=len(entry["steps"]) - 10))
        if action and self.app.engine.can_undo(entry):
            if action.requires_admin and not self.app.admin:
                lines.append(t("Administrator permission required"))
            else:
                self.button.state(["!disabled"])
        self.lines["text"] = "\n".join(lines)

    @staticmethod
    def _value(state):
        if state.get("exists") is False:
            return t("not set")
        value = state.get("name", state.get("value", state))
        return '""' if value == "" else str(value)

    def undo(self):
        session, index, entry = self.row
        if messagebox.askokcancel("FearlessBoost", t("Restore the previous values of this action?") + "\n\n"
                                  + translate_title(entry["title"]), parent=self):
            self.app.undo(session["id"], index, self._undone)

    def _undone(self, entry):
        self._fill()
        messagebox.showinfo("FearlessBoost", t("The previous setting was restored.")
                            if entry["status"] == core.REVERTED
                            else t("Some items were skipped. Review the details."), parent=self)


class Preferences(Page):
    title, subtitle = "Settings", "App preferences and privacy."

    def build(self):
        look = Card(self, t("Language"))
        look.pack(fill="x", pady=(0, 12))
        codes, names = ["", "en", "tr"], [t("Same as Windows"), "English", "Türkçe"]
        box = ttk.Combobox(look, values=names, state="readonly", width=24)
        saved = self.app.settings["language"]
        box.current(codes.index(saved) if saved in codes else 0)
        box.pack(anchor="w")

        def change(event):
            self.app.settings.set("language", codes[box.current()])
            self.app.after_idle(lambda: self.app.build("Settings"))

        box.bind("<<ComboboxSelected>>", change)
        live = Card(self, t("Monitoring"))
        live.pack(fill="x", pady=(0, 12))
        self.on = tk.BooleanVar(self, self.app.settings["monitoring"])
        ttk.Checkbutton(live, text=t("Show live readings on the Overview page"), variable=self.on,
                        command=lambda: self.app.settings.set("monitoring", self.on.get())).pack(anchor="w")
        row = tk.Frame(live, bg=CARD)
        row.pack(anchor="w", pady=(8, 0))
        tk.Label(row, text=t("Refresh every"), bg=CARD, fg=SOFT).pack(side="left")
        rates = [1, 2, 5, 10, 30]
        rate = ttk.Combobox(row, values=[f"{r} s" for r in rates], state="readonly", width=6)
        rate.set(f"{self.app.settings['refresh_seconds']} s")
        rate.pack(side="left", padx=8)
        rate.bind("<<ComboboxSelected>>",
                  lambda event: self.app.settings.set("refresh_seconds", rates[rate.current()]))
        privacy = Card(self, t("Privacy"))
        privacy.pack(fill="x")
        text(privacy, t("Settings, profiles and history stay on this computer. FearlessBoost has no telemetry. "
                        "Network Check contacts only the destination you enter."), color=SOFT, wrap=True)
        theme.buttons(privacy, (t("Open data folder"), self.open))
        permission = t("Administrator") if self.app.admin else t("Standard user")
        text(self, f"FearlessBoost Lite {__version__}, {permission}", SMALL, MUTED, pady=14)
        if not self.app.admin:
            theme.buttons(self, (t("Restart as administrator"), self.app.restart_as_admin), pady=0)

    def open(self):
        self.app.folder.mkdir(parents=True, exist_ok=True)
        os.startfile(self.app.folder)
