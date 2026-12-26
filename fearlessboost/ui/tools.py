"""The Tools screen: startup, processes, cleanup, storage and network."""

from __future__ import annotations

import os
import time
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

from .. import cleanup, monitor, network, startup, storage
from ..core import engine as core
from ..i18n import number, size, t
from . import theme
from .pages import Page
from .theme import BG, MUTED, SMALL, SOFT, WARN, Card, text


class Tools(Page):
    title, subtitle = "Tools", "Startup, processes, cleanup, storage and network."

    def build(self):
        self.book = ttk.Notebook(self)
        self.book.pack(fill="both", expand=True)
        for name, tab in (("Startup Manager", StartupTab), ("Processes", ProcessTab),
                          ("Cleanup Studio", CleanupTab), ("Storage Explorer", StorageTab),
                          ("Network Check", NetworkTab)):
            self.book.add(tab(self.book, self.app), text=t(name))


class Tab(tk.Frame):
    note = ""

    def __init__(self, parent, app):
        super().__init__(parent, bg=BG, padx=16, pady=14)
        self.app = app
        text(self, t(self.note), color=SOFT, wrap=True, pady=(0, 10))
        self.build()


class StartupTab(Tab):
    note = "Review what opens with Windows."

    def build(self):
        self.tree = theme.table(self, [(t("Application"), 260, "w"), (t("Publisher"), 240, "w"),
                                       (t("Startup state"), 150, "w")], 9)
        self.tree.bind("<<TreeviewSelect>>", lambda event: self._select())
        self.command = text(self, "", SMALL, MUTED, wrap=True, pady=(8, 0))
        self.button, = theme.buttons(self, (t("Review change"), self.review, "Primary.TButton"))
        self.load()

    def load(self):
        self.app.run(lambda: startup.items(self.app.system, monitor.publisher), self._fill)

    def _fill(self, found):
        self.found = found
        self.tree.delete(*self.tree.get_children())
        for index, item in enumerate(found):
            self.tree.insert("", "end", iid=str(index),
                             values=(item.name, item.publisher or t("Unknown"), t(item.state)))
        self._select()

    def _select(self):
        picked = self.tree.selection()
        self.item = self.found[int(picked[0])] if picked else None
        self.command["text"] = self.item.command if self.item else ""
        self.button.state(["!disabled" if self.item else "disabled"])

    def review(self):
        action = startup.action({"source": self.item.source, "name": self.item.name,
                                 "enable": self.item.state == "Disabled"})
        self.app.review([action], after=self.load)


class ProcessTab(Tab):
    note = "Memory and processor use of running programs. FearlessBoost does not end processes."

    def build(self):
        self.tree = theme.table(self, [(t("Process"), 220, "w"), (t("Publisher"), 220, "w"),
                                       (t("Memory"), 110, "e"), (t("Processor time"), 130, "e")], 11)
        theme.buttons(self, (t("Refresh"), self.load))
        self.load()

    def load(self):
        def work():
            top = sorted(monitor.processes(), key=lambda p: p.memory or 0, reverse=True)[:80]
            return [(p, monitor.publisher(p.path) if p.path else "") for p in top]

        self.app.run(work, self._fill)

    def _fill(self, rows):
        self.tree.delete(*self.tree.get_children())
        for process, company in rows:
            self.tree.insert("", "end", values=(
                process.name, company or t("Unknown"),
                size(process.memory) if process.memory is not None else "–",
                f"{number(process.cpu_seconds, 1)} s" if process.cpu_seconds is not None else "–"))


class CleanupTab(Tab):
    note = ("Only the folders below are checked. Files changed in the last 48 hours, files in use and links "
            "are skipped. Deleted files cannot be restored.")

    def build(self):
        self.values, self.labels, self.scans = {}, {}, {}
        row = tk.Frame(self, bg=BG)
        row.pack(side="bottom", fill="x")
        self.check, self.remove = theme.buttons(row, (t("Preview"), self.preview),
                                                (t("Delete files"), self.delete, "Primary.TButton"))
        area = theme.Scroll(self)
        area.pack(fill="both", expand=True)
        for category, (title, about, _, _, admin) in cleanup.CATEGORIES.items():
            card = Card(area.body, padding=14)
            card.pack(fill="x", pady=(0, 8))
            self.values[category] = tk.BooleanVar(self)
            box = ttk.Checkbutton(card, text=t(title), variable=self.values[category], command=self._update)
            box.pack(anchor="w")
            text(card, t(about), SMALL, SOFT, wrap=True)
            blocked = admin and not self.app.admin
            self.labels[category] = text(card, t("Administrator permission required") if blocked else
                                         t("Not checked yet"), SMALL, WARN if blocked else MUTED)
            if blocked:
                box.state(["disabled"])
        self._update()

    def picked(self):
        return [c for c, v in self.values.items() if v.get()]

    def _update(self):
        picked = self.picked()
        self.check.state(["!disabled" if picked else "disabled"])
        ready = picked and all(c in self.scans for c in picked) and any(self.scans[c].files for c in picked)
        self.remove.state(["!disabled" if ready else "disabled"])

    def preview(self):
        picked = self.picked()
        for category in picked:
            self.labels[category]["text"] = t("Checking system…")
        self.app.run(lambda: [cleanup.scan(c) for c in picked], self._scanned)

    def _scanned(self, scans):
        for scan in scans:
            self.scans[scan.category] = scan
            self.labels[scan.category]["text"] = t(
                "Estimated: {size} in {count} files. {skipped} skipped.", size=size(scan.size),
                count=number(len(scan.files)), skipped=number(scan.skipped))
        self._update()

    def delete(self):
        scans = [self.scans[c] for c in self.picked()]
        question = t("{count} files ({size}) will be deleted permanently from:",
                     count=number(sum(len(s.files) for s in scans)), size=size(sum(s.size for s in scans)))
        names = "\n".join(f"- {t(cleanup.CATEGORIES[s.category][0])}" for s in scans)
        if not messagebox.askokcancel(t("Delete files"), f"{question}\n\n{names}", icon="warning", parent=self):
            return
        self.remove.state(["disabled"])

        def work():
            results = [cleanup.delete(s) for s in scans]
            self.app.engine.history.create("cleanup", [
                {"action": "cleanup", "title": cleanup.CATEGORIES[r.category][0], "status": core.COMPLETED,
                 "deleted": r.deleted, "freed": r.freed, "skipped": r.skipped} for r in results])
            return results

        self.app.run(work, self._deleted)

    def _deleted(self, results):
        for result in results:
            self.scans.pop(result.category, None)
            self.labels[result.category]["text"] = t(
                "Deleted: {size} in {count} files. {skipped} skipped.", size=size(result.freed),
                count=number(result.deleted), skipped=number(result.skipped))
        self._update()


class StorageTab(Tab):
    note = "Choose a folder to see what uses space. Nothing is deleted or moved."

    def build(self):
        self.stop = False
        self.pick, self.cancel = theme.buttons(self, (t("Choose folder"), self.choose, "Primary.TButton"),
                                               (t("Cancel"), self._stop), pady=(0, 10))
        self.cancel.state(["disabled"])
        self.state = text(self, "", SMALL, MUTED)
        self.tree = theme.table(self, [(t("Folder or file"), 460, "w"), (t("Type"), 130, "w"), (t("Size"), 110, "e")])
        self.bind("<Destroy>", lambda event: self._stop())

    def _stop(self):
        self.stop = True

    def choose(self):
        root = filedialog.askdirectory(parent=self, mustexist=True)
        if root:
            root = os.path.normpath(root)
            self.stop = False
            self.pick.state(["disabled"])
            self.cancel.state(["!disabled"])
            self.state["text"] = t("Checking {path}…", path=root)
            self.app.run(lambda: storage.explore(root, cancelled=lambda: self.stop), self._fill)

    def _fill(self, report):
        self.pick.state(["!disabled"])
        self.cancel.state(["disabled"])
        summary = t("{path}: {count} items could not be read.", path=report.root, count=report.unreadable)
        self.state["text"] = (t("Cancelled. Sizes are incomplete.") + " " if self.stop else "") + summary
        self.tree.delete(*self.tree.get_children())
        for name, value in report.folders:
            label = t("Files directly in this folder") if name == "." else name
            self.tree.insert("", "end", values=(label, t("Folder"), size(value)))
        for path, value in report.largest:
            self.tree.insert("", "end", values=(os.path.relpath(path, report.root), t("Large file"), size(value)))


class NetworkTab(Tab):
    note = ("Sends 20 small test packets to the destination below. The result describes this connection right "
            "now. It cannot predict the ping of a specific game server.")

    def build(self):
        row = tk.Frame(self, bg=BG)
        row.pack(anchor="w")
        tk.Label(row, text=t("Destination"), bg=BG, fg=SOFT).pack(side="left", padx=(0, 10))
        self.target = ttk.Entry(row, width=32)
        self.target.insert(0, self.app.settings["network_target"])
        self.target.pack(side="left")
        self.button = ttk.Button(row, text=t("Start test"), style="Primary.TButton", command=self.start)
        self.button.pack(side="left", padx=10)
        self.target.bind("<Return>", lambda event: self.start())
        self.state = text(self, "", SMALL, MUTED, pady=8)
        self.tree = theme.table(self, [
            (t("Time"), 120, "w"), (t("Destination"), 180, "w"), (t("Average"), 110, "e"),
            (t("Highest"), 110, "e"), (t("Jitter"), 110, "e"), (t("Loss"), 90, "e")], 8)

    def start(self):
        target = self.target.get().strip()
        if not target or self.button.instate(["disabled"]):
            return
        self.button.state(["disabled"])
        self.state["text"] = t("Testing {target}…", target=target)
        self.app.run(lambda: network.check(target), self._done, self._failed)

    def _failed(self, error):
        self.button.state(["!disabled"])
        self.state["text"] = t("The test could not be completed: {reason}", reason=error)

    def _done(self, result):
        self.button.state(["!disabled"])
        self.state["text"] = "" if result.received else t("No reply. The destination may block test packets.")
        self.app.settings.set("network_target", result.target)

        def ms(value):
            return f"{number(value, 1)} ms" if value is not None else "–"

        self.tree.insert("", 0, values=(time.strftime("%H:%M:%S"), result.target, ms(result.average),
                                        ms(result.highest), ms(result.jitter), f"{number(result.loss)}%"))
