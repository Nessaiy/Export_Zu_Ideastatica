"""Moderneres, flaches Erscheinungsbild (nur ttk-Bordmittel, keine Zusatzpakete)."""
from __future__ import annotations

import tkinter as tk
from tkinter import ttk

BG = "#f7f8fa"          # Fensterhintergrund
CARD = "#ffffff"        # Eingabefelder / Listen
LINE = "#e1e5eb"
TEXT = "#1f2933"
MUTED = "#6b7785"
ACCENT = "#2563eb"
ACCENT_HI = "#1d4ed8"
ACCENT_LO = "#e8efff"
BTN = "#eceff4"
BTN_HI = "#dce3ec"
FONT = ("Segoe UI", 10)


class _Safe:
    """Ein unbekannter Stil-Parameter darf nie das Programm verhindern."""
    def __init__(self, st):
        self._st = st

    def configure(self, *a, **k):
        try:
            self._st.configure(*a, **k)
        except Exception:
            pass

    def map(self, *a, **k):
        try:
            self._st.map(*a, **k)
        except Exception:
            pass


def apply(root: tk.Misc) -> None:
    try:
        _st = ttk.Style(root)
        _st.theme_use("clam")
        st = _Safe(_st)
    except Exception:
        return
    root.configure(background=BG)
    for opt, val in (("*Toplevel.background", BG), ("*Text.background", CARD), ("*Text.foreground", TEXT),
                     ("*Text.relief", "flat"), ("*Text.highlightThickness", 1), ("*Text.highlightBackground", LINE),
                     ("*Listbox.background", CARD), ("*Listbox.foreground", TEXT), ("*Listbox.relief", "flat"),
                     ("*Listbox.highlightThickness", 1), ("*Listbox.highlightBackground", LINE),
                     ("*Listbox.selectBackground", ACCENT), ("*Listbox.selectForeground", "#ffffff"),
                     ("*Listbox.activeStyle", "none"), ("*Font", FONT)):
        try:
            root.option_add(opt, val)
        except Exception:
            pass
    st.configure(".", background=BG, foreground=TEXT, font=FONT, bordercolor=LINE, lightcolor=BG, darkcolor=BG,
                 troughcolor=BG, focuscolor=ACCENT, selectbackground=ACCENT, selectforeground="#ffffff")
    st.configure("TFrame", background=BG)
    st.configure("TLabel", background=BG, foreground=TEXT)
    st.configure("TLabelframe", background=BG, bordercolor=LINE, relief="flat", borderwidth=1)
    st.configure("TLabelframe.Label", background=BG, foreground=ACCENT, font=("Segoe UI", 10, "bold"))
    st.configure("TButton", background=BTN, foreground=TEXT, bordercolor=BTN, lightcolor=BTN, darkcolor=BTN,
                 padding=(14, 7), relief="flat", focusthickness=0)
    st.map("TButton", background=[("pressed", LINE), ("active", BTN_HI), ("disabled", BG)],
           bordercolor=[("active", BTN_HI)], lightcolor=[("active", BTN_HI)], darkcolor=[("active", BTN_HI)],
           foreground=[("disabled", MUTED)])
    st.configure("Accent.TButton", background=ACCENT, foreground="#ffffff", bordercolor=ACCENT, lightcolor=ACCENT,
                 darkcolor=ACCENT, font=("Segoe UI", 10, "bold"), padding=(16, 7))
    st.map("Accent.TButton", background=[("pressed", ACCENT_HI), ("active", ACCENT_HI), ("disabled", LINE)],
           bordercolor=[("active", ACCENT_HI)], lightcolor=[("active", ACCENT_HI)], darkcolor=[("active", ACCENT_HI)],
           foreground=[("disabled", MUTED)])
    st.configure("TEntry", fieldbackground=CARD, bordercolor=LINE, lightcolor=CARD, darkcolor=CARD, padding=6)
    st.map("TEntry", bordercolor=[("focus", ACCENT)], lightcolor=[("focus", ACCENT)], darkcolor=[("focus", ACCENT)])
    st.configure("TCombobox", fieldbackground=CARD, background=BTN, bordercolor=LINE, lightcolor=CARD, darkcolor=CARD,
                 arrowcolor=MUTED, padding=6)
    st.map("TCombobox", fieldbackground=[("readonly", CARD)], bordercolor=[("focus", ACCENT)],
           selectbackground=[("readonly", CARD)], selectforeground=[("readonly", TEXT)])
    st.configure("TSpinbox", fieldbackground=CARD, bordercolor=LINE, arrowcolor=MUTED, padding=3)
    st.configure("TCheckbutton", background=BG, indicatorbackground=CARD, indicatorforeground=ACCENT)
    st.map("TCheckbutton", background=[("active", BG)], indicatorbackground=[("selected", ACCENT)],
           indicatorforeground=[("selected", "#ffffff")])
    st.configure("TRadiobutton", background=BG, indicatorbackground=CARD)
    st.map("TRadiobutton", background=[("active", BG)], indicatorbackground=[("selected", ACCENT)])
    st.configure("Treeview", background=CARD, fieldbackground=CARD, foreground=TEXT, rowheight=28, borderwidth=0)
    st.map("Treeview", background=[("selected", ACCENT)], foreground=[("selected", "#ffffff")])
    st.configure("Treeview.Heading", background="#e3e8ef", foreground=TEXT, font=("Segoe UI", 10, "bold"),
                 relief="flat", padding=(8, 7), bordercolor=LINE)
    st.map("Treeview.Heading", background=[("active", BTN_HI)])
    st.configure("Horizontal.TProgressbar", background=ACCENT, troughcolor=LINE, bordercolor=LINE, thickness=6)
    for o in ("Vertical", "Horizontal"):
        st.configure(f"{o}.TScrollbar", background="#c4ccd6", troughcolor=BG, bordercolor=BG, arrowcolor=MUTED,
                     lightcolor="#c4ccd6", darkcolor="#c4ccd6", relief="flat", gripcount=0)
        st.map(f"{o}.TScrollbar", background=[("active", "#a7b1be")])
    st.configure("TSeparator", background=LINE)
    st.configure("TPanedwindow", background=BG)
    st.configure("Sash", sashthickness=6, background=BG)
    st.configure("TNotebook", background=BG, bordercolor=LINE)
    st.configure("TNotebook.Tab", padding=(12, 5), background=BTN)
    st.map("TNotebook.Tab", background=[("selected", CARD)])
