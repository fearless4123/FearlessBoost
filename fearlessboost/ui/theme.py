"""Colours, type and shared widgets from docs/UI_REDESIGN.md and assets/ui-*.svg."""

from __future__ import annotations

import tkinter as tk
from tkinter import ttk

BG, RAIL, CARD, LINE = "#0d1218", "#111922", "#19232c", "#2b3945"
TEXT, SOFT, MUTED = "#edf3f6", "#9aa9b4", "#8595a1"
ACCENT, ACTIVE, FIELD = "#68c6e3", "#203744", "#10161d"
WARN, BAD, GOOD = "#e0b45c", "#e58a83", "#8fcfa8"

FONT = "Segoe UI"
TITLE, HEAD, VALUE = (FONT, 21, "bold"), (FONT, 13, "bold"), (FONT, 21, "bold")
BODY, BOLD, SMALL = (FONT, 11), (FONT, 11, "bold"), (FONT, 10)


def apply(root: tk.Tk) -> None:
    root.configure(bg=BG)
    root.option_add("*Font", BODY)
    style = ttk.Style(root)
    style.theme_use("clam")
    style.configure(".", background=BG, foreground=TEXT, font=BODY, bordercolor=LINE,
                    lightcolor=LINE, darkcolor=LINE, troughcolor=FIELD, focuscolor=ACCENT)
    style.configure("TButton", background=CARD, foreground=TEXT, padding=(14, 7), borderwidth=1)
    style.map("TButton", background=[("disabled", BG), ("active", ACTIVE)],
              foreground=[("disabled", MUTED)])
    style.configure("Primary.TButton", background=ACCENT, foreground="#0b1a21", font=BOLD)
    style.map("Primary.TButton", background=[("disabled", LINE), ("active", "#86d4ec")],
              foreground=[("disabled", SOFT)])
    style.configure("Nav.TButton", background=RAIL, foreground="#9eacb7", anchor="w",
                    padding=(18, 10), borderwidth=0, relief="flat")
    style.map("Nav.TButton", background=[("active", CARD)])
    style.configure("Current.Nav.TButton", background=ACTIVE, foreground="#eff7fa", font=BOLD)
    style.map("Current.Nav.TButton", background=[("active", ACTIVE)])
    style.configure("TCheckbutton", background=CARD, foreground=TEXT, indicatorbackground=FIELD,
                    indicatorforeground=ACCENT, indicatorsize=16, indicatormargin=(0, 0, 8, 0))
    style.map("TCheckbutton", background=[("active", CARD)], foreground=[("disabled", MUTED)],
              indicatorbackground=[("disabled", BG)])
    style.configure("Bar.TCheckbutton", background=BG)
    style.map("Bar.TCheckbutton", background=[("active", BG)])
    style.configure("TEntry", fieldbackground=FIELD, foreground=TEXT, insertcolor=TEXT, padding=6)
    style.configure("TCombobox", fieldbackground=FIELD, background=CARD, foreground=TEXT,
                    arrowcolor=SOFT, padding=5)
    style.map("TCombobox", fieldbackground=[("readonly", FIELD)], foreground=[("readonly", TEXT)])
    root.option_add("*TCombobox*Listbox.background", FIELD)
    root.option_add("*TCombobox*Listbox.foreground", TEXT)
    row = int(root.tk.call("font", "metrics", BODY, "-linespace")) + 14
    style.configure("Treeview", background=CARD, fieldbackground=CARD, foreground=TEXT,
                    rowheight=row, borderwidth=0)
    style.map("Treeview", background=[("selected", ACTIVE)], foreground=[("selected", TEXT)])
    style.configure("Treeview.Heading", background=RAIL, foreground=SOFT, font=SMALL, padding=(8, 7),
                    relief="flat")
    style.map("Treeview.Heading", background=[("active", ACTIVE)])
    style.configure("Vertical.TScrollbar", background=LINE, arrowcolor=SOFT, bordercolor=BG)
    style.map("Vertical.TScrollbar", background=[("disabled", BG), ("active", "#3a4b59")],
              arrowcolor=[("disabled", BG)])
    style.configure("TNotebook", background=BG, borderwidth=0, tabmargins=0)
    style.configure("TNotebook.Tab", background=BG, foreground=SOFT, padding=(16, 8), borderwidth=0)
    style.map("TNotebook.Tab", background=[("selected", ACTIVE)], foreground=[("selected", TEXT)],
              padding=[("selected", (16, 8))], expand=[("selected", (0, 0, 0, 0))],
              lightcolor=[("selected", ACCENT)])


def text(parent, value="", font=BODY, color=TEXT, wrap=0, **pack) -> tk.Label:
    """A left-aligned label. ``wrap=True`` keeps the text inside the available width."""
    label = tk.Label(parent, text=value, font=font, fg=color, bg=parent["bg"], justify="left", anchor="w")
    label.pack(**{"anchor": "w", **({"fill": "x"} if wrap else {}), **pack})
    if wrap:
        label.bind("<Configure>", lambda event: label.configure(wraplength=max(120, event.width)))
    return label


class Card(tk.Frame):
    def __init__(self, parent, title: str = "", padding: int = 20):
        super().__init__(parent, bg=CARD, highlightbackground=LINE, highlightthickness=1,
                         padx=padding, pady=padding - 4)
        if title:
            text(self, title, HEAD, pady=(0, 8))


def buttons(parent, *specs, **pack) -> list[ttk.Button]:
    """A row of buttons from (label, command, style) tuples."""
    row = tk.Frame(parent, bg=parent["bg"])
    row.pack(**{"anchor": "w", "pady": (12, 0), **pack})
    made = []
    for label, command, *style in specs:
        button = ttk.Button(row, text=label, command=command, style=style[0] if style else "TButton")
        button.pack(side="left", padx=(0, 8))
        made.append(button)
    return made


def scrolled(parent, area) -> None:
    """Pack ``area`` with a scrollbar that is shown only when there is something to scroll."""
    bar = ttk.Scrollbar(parent, command=area.yview)

    def moved(first, last):
        bar.set(first, last)
        if float(first) <= 0 and float(last) >= 1:
            bar.pack_forget()
        elif not bar.winfo_ismapped():
            bar.pack(side="right", fill="y", before=area)

    area.configure(yscrollcommand=moved)
    area.pack(side="left", fill="both", expand=True)


def table(parent, columns: list[tuple[str, int, str]]) -> ttk.Treeview:
    """A table from (heading, width, anchor). It fills the space left by the widgets around it."""
    frame = tk.Frame(parent, bg=CARD, highlightbackground=LINE, highlightthickness=1)
    frame.pack(fill="both", expand=True)
    names = [f"c{i}" for i in range(len(columns))]
    tree = ttk.Treeview(frame, columns=names, show="headings", height=3, selectmode="browse")
    for index, (name, (heading, width, anchor)) in enumerate(zip(names, columns)):
        tree.heading(name, text=heading, anchor=anchor)
        tree.column(name, width=width, minwidth=60, anchor=anchor, stretch=index == 0)
    rest = sum(width for _, width, _ in columns[1:])
    tree.bind("<Configure>", lambda event: tree.column(names[0], width=max(120, event.width - rest)))
    scrolled(frame, tree)
    return tree


class Scroll(tk.Frame):
    """A vertically scrolling area. Put content in ``body``."""

    def __init__(self, parent):
        super().__init__(parent, bg=parent["bg"])
        self.canvas = tk.Canvas(self, bg=parent["bg"], highlightthickness=0)
        self.body = tk.Frame(self.canvas, bg=parent["bg"])
        window = self.canvas.create_window(0, 0, window=self.body, anchor="nw")

        self.body.bind("<Configure>", lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))
        self.canvas.bind("<Configure>", lambda e: self.canvas.itemconfigure(window, width=e.width))
        scrolled(self, self.canvas)
        self.canvas.pack_configure(padx=(0, 8))
        self.canvas.bind("<Enter>", lambda e: self.canvas.bind_all("<MouseWheel>", self._wheel))
        self.canvas.bind("<Leave>", lambda e: self.canvas.unbind_all("<MouseWheel>"))
        self.canvas.bind("<Destroy>", lambda e: self.canvas.unbind_all("<MouseWheel>"))
        # Keyboard users: bring a focused control into view.
        self.body.bind_all("<FocusIn>", self._reveal, add="+")

    def _wheel(self, event):
        if self.canvas.bbox("all") and self.canvas.bbox("all")[3] > self.canvas.winfo_height():
            self.canvas.yview_scroll(-event.delta // 120, "units")

    def _reveal(self, event):
        try:
            if not str(event.widget).startswith(str(self.body) + "."):
                return
            top = event.widget.winfo_rooty() - self.body.winfo_rooty()
            total, view = self.body.winfo_height(), self.canvas.winfo_height()
            start = self.canvas.canvasy(0)
            if total > view and not start <= top <= start + view - event.widget.winfo_height():
                self.canvas.yview_moveto(max(0, top - 40) / total)
        except tk.TclError:
            pass
