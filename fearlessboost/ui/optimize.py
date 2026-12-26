"""The Optimize screen: reviewed settings, guides, and changes that need their own consent."""

from __future__ import annotations

import os
import tkinter as tk
import webbrowser
from tkinter import ttk

from .. import guides, monitor
from ..core import engine as core
from ..i18n import t
from . import theme
from .pages import Page, facts, translate_title
from .theme import BG, GOOD, HEAD, MUTED, SMALL, SOFT, WARN, Card, text

STATES = {core.READY: ("Can be changed", SOFT), core.ALREADY: ("Already set", GOOD),
          core.UNAVAILABLE: ("Not available on this system", MUTED),
          core.NEEDS_ADMIN: ("Administrator permission required", WARN)}
CHANGEABLE = (core.READY, core.NEEDS_ADMIN)


class Optimize(Page):
    title, subtitle = "Optimize", "Reviewed settings. Nothing changes until you approve it."

    def build(self):
        self.book = ttk.Notebook(self)
        self.book.pack(fill="both", expand=True)
        for name, tab in (("Reviewed settings", SettingsTab), ("Guides", GuidesTab),
                          ("Separate consent", RiskyTab)):
            self.book.add(tab(self.book, self.app), text=t(name))


class ListTab(tk.Frame):
    """Shared loading of a plan into a scrolling list of cards."""

    tiers: tuple[str, ...] = ()

    def __init__(self, parent, app):
        super().__init__(parent, bg=BG, padx=16, pady=14)
        self.app = app
        self.head()
        self.scroll = theme.Scroll(self)
        self.scroll.pack(fill="both", expand=True)
        self.load()

    def head(self):
        pass

    def load(self):
        self.wait = text(self.scroll.body, t("Checking system…"), color=SOFT)
        self.app.run(lambda: self.app.engine.plan(self.app.system, self.app.engine.catalog.tier(*self.tiers)),
                     self._show)

    def _show(self, plan):
        self.wait.destroy()
        groups: dict[str, list] = {}
        for item in plan.items:
            groups.setdefault(item.action.category, []).append(item)
        for category, items in groups.items():
            text(self.scroll.body, t(category), HEAD, pady=(6, 8))
            # What can be changed comes first; settled items follow.
            for item in sorted(items, key=lambda i: i.status not in CHANGEABLE):
                card = Card(self.scroll.body, padding=16)
                card.pack(fill="x", pady=(0, 10))
                self.row(card, item)
        self.shown()

    def row(self, card, item):
        raise NotImplementedError

    def shown(self):
        pass


class SettingsTab(ListTab):
    tiers = ("recommended", "optional")

    def head(self):
        self.chosen: dict[str, tk.BooleanVar] = {}
        self.actions = {a.id: a for a in self.app.engine.catalog.tier(*self.tiers)}
        bar = tk.Frame(self, bg=BG)
        bar.pack(side="bottom", fill="x", pady=(12, 0))
        self.go = ttk.Button(bar, text=t("Review change"), style="Primary.TButton", command=self.review)
        self.go.pack(side="right")
        self.count = tk.Label(bar, bg=BG, fg=SOFT)
        self.count.pack(side="right", padx=14)
        for label, tiers in (("Select recommended", ("recommended",)), ("Select all", self.tiers), ("Clear", ())):
            ttk.Button(bar, text=t(label), command=lambda tiers=tiers: self.select(tiers)).pack(side="left", padx=(0, 8))
        self.update_count()

    def row(self, card, item):
        action = item.action
        value = tk.BooleanVar(self)
        box = ttk.Checkbutton(card, text=translate_title(action.title), variable=value,
                              command=lambda: self.picked(action))
        box.pack(anchor="w")
        state, color = STATES[item.status]
        tier = t("Recommended") if action.tier == "recommended" else t("Optional")
        text(card, f"{tier}. {t(state)}", SMALL, color)
        text(card, t(action.summary), color=SOFT, wrap=True, pady=(4, 0))
        if item.status in CHANGEABLE:
            self.chosen[action.id] = value
            facts(card, action, all(c.step.reversible for c in item.changes))
        else:
            box.state(["disabled"])

    def select(self, tiers):
        taken: set[str] = set()
        for name, value in self.chosen.items():
            action = self.actions[name]
            wanted = action.tier in tiers and not taken & set(action.conflicts)
            value.set(wanted)
            if wanted:
                taken.add(name)
        self.update_count()

    def picked(self, action):
        for other in action.conflicts:
            if other in self.chosen and self.chosen[action.id].get():
                self.chosen[other].set(False)
        self.update_count()

    def selected(self):
        return [self.actions[name] for name, value in self.chosen.items() if value.get()]

    def update_count(self):
        picked = len(self.selected())
        self.count["text"] = t("{count} selected", count=picked)
        self.go.state(["!disabled" if picked else "disabled"])

    def review(self):
        self.app.review(self.selected())


class RiskyTab(ListTab):
    tiers = ("risky",)

    def head(self):
        text(self, t("These changes lower protection or remove a lot. FearlessBoost does not recommend them. "
                     "Each one is reviewed and approved on its own."), color=WARN, wrap=True, pady=(0, 12))

    def row(self, card, item):
        action = item.action
        text(card, t(action.title), theme.BOLD)
        state, color = STATES[item.status]
        text(card, t(state), SMALL, color)
        text(card, t(action.summary), color=SOFT, wrap=True, pady=(4, 0))
        if item.status in CHANGEABLE:
            facts(card, action, all(c.step.reversible for c in item.changes))
            theme.buttons(card, (t("Review change"), lambda: self.app.review([action])))


class GuidesTab(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent, bg=BG, padx=16, pady=14)
        text(self, t("Steps for other programs and for settings that Windows does not let an app change safely. "
                     "FearlessBoost does not install or control these programs."), color=SOFT, wrap=True, pady=(0, 12))
        scroll = theme.Scroll(self)
        scroll.pack(fill="both", expand=True)
        for guide in guides.build(monitor.memory()[1]):
            card = Card(scroll.body, t(guide.title), padding=16)
            card.pack(fill="x", pady=(0, 10))
            text(card, t(guide.about), color=SOFT, wrap=True, pady=(0, 6))
            for number, step in enumerate(guide.steps, 1):
                text(card, f"{number}. {t(step, **guide.values)}", wrap=True, pady=(0, 3))
            if guide.caution:
                text(card, t(guide.caution), SMALL, WARN, wrap=True, pady=(6, 0))
            if guide.link:
                theme.buttons(card, (t(guide.link_label), lambda link=guide.link: self.open(link)))

    @staticmethod
    def open(link):
        # Fixed addresses from guides.py only.
        if link.startswith(("ms-settings:", "windowsdefender:")):
            os.startfile(link)
        else:
            webbrowser.open(link)
