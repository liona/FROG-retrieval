"""Light / dark theme for the FROG GUIs: Qt palette + one application style sheet.

Plots (matplotlib figures and pyqtgraph views) keep their white "paper" look in both
themes, the same as the figures written to disk.

Widgets opt into special looks through dynamic properties, set with ``set_prop``:
  QPushButton  kind = "primary" | "run" | "danger" | "tool"
  QLabel       role = "muted" | "error" | "warn" | "ok" | "brand" | "section"
"""
from __future__ import annotations

import os
import tempfile

from PySide6.QtCore import QSettings, Qt
from PySide6.QtGui import QColor, QPalette
from PySide6.QtWidgets import QApplication, QFrame, QLabel, QWidget

PALETTES = {
    "light": {
        "bg": "#eef0f4", "surface": "#ffffff", "alt": "#f6f7f9", "input": "#ffffff",
        "border": "#d5d9e0", "border_hi": "#b8bfca", "text": "#1d232b", "muted": "#6a7380",
        "disabled": "#a7aeb8", "disabled_bg": "#f1f2f4",
        "accent": "#2563eb", "accent_hi": "#1d4ed8", "accent_soft": "#dbe6fd", "on_accent": "#ffffff",
        "run": "#16a34a", "run_hi": "#15803d", "run_dis": "#b5dcc3",
        "danger": "#dc2626", "warn": "#c2410c", "ok": "#15803d",
    },
    "dark": {
        "bg": "#16191e", "surface": "#1f232a", "alt": "#272c34", "input": "#14171b",
        "border": "#343a44", "border_hi": "#4a525e", "text": "#e3e6ea", "muted": "#8f99a5",
        "disabled": "#5c646f", "disabled_bg": "#1b1e23",
        "accent": "#5b9bff", "accent_hi": "#78adff", "accent_soft": "#22344f", "on_accent": "#0d1117",
        "run": "#22a55a", "run_hi": "#2bbf69", "run_dis": "#1f3a2a",
        "danger": "#f26d6d", "warn": "#f0a35e", "ok": "#4ade80",
    },
}

_current = "light"
_SETTINGS = ("FROG-retrieval", "GUI")


def name() -> str:
    return _current


def color(key: str) -> str:
    return PALETTES[_current][key]


def saved_theme() -> str:
    v = QSettings(*_SETTINGS).value("theme", "")
    if v in PALETTES:
        return v
    try:
        return "dark" if QApplication.styleHints().colorScheme() == Qt.ColorScheme.Dark else "light"
    except AttributeError:
        return "light"


# --------------------------------------------------------------------------- icons for the QSS
def _svg(fname: str, body: str) -> str:
    d = os.path.join(tempfile.gettempdir(), "frog_gui_theme")
    os.makedirs(d, exist_ok=True)
    path = os.path.join(d, fname)
    with open(path, "w", encoding="utf-8") as f:
        f.write(body)
    return path.replace("\\", "/")


def _icons(p: dict, tag: str) -> dict:
    arrow = ('<svg xmlns="http://www.w3.org/2000/svg" width="10" height="6" viewBox="0 0 10 6">'
             '<path d="M1 1l4 4 4-4" fill="none" stroke="{c}" stroke-width="1.6" '
             'stroke-linecap="round" stroke-linejoin="round"/></svg>')
    up = ('<svg xmlns="http://www.w3.org/2000/svg" width="8" height="5" viewBox="0 0 8 5">'
          '<path d="M1 4l3-3 3 3" fill="none" stroke="{c}" stroke-width="1.4" '
          'stroke-linecap="round" stroke-linejoin="round"/></svg>')
    down = ('<svg xmlns="http://www.w3.org/2000/svg" width="8" height="5" viewBox="0 0 8 5">'
            '<path d="M1 1l3 3 3-3" fill="none" stroke="{c}" stroke-width="1.4" '
            'stroke-linecap="round" stroke-linejoin="round"/></svg>')
    check = ('<svg xmlns="http://www.w3.org/2000/svg" width="12" height="12" viewBox="0 0 12 12">'
             '<path d="M2.5 6.2l2.4 2.4 4.6-5" fill="none" stroke="{c}" stroke-width="1.8" '
             'stroke-linecap="round" stroke-linejoin="round"/></svg>')
    return {
        "arrow": _svg(f"arrow_{tag}.svg", arrow.format(c=p["muted"])),
        "arrow_dis": _svg(f"arrow_dis_{tag}.svg", arrow.format(c=p["disabled"])),
        "up": _svg(f"up_{tag}.svg", up.format(c=p["muted"])),
        "down": _svg(f"down_{tag}.svg", down.format(c=p["muted"])),
        "check": _svg(f"check_{tag}.svg", check.format(c=p["on_accent"])),
    }


# --------------------------------------------------------------------------- style sheet
def stylesheet(p: dict, ic: dict) -> str:
    return f"""
* {{ outline: 0; }}
QWidget {{ color: {p['text']}; }}
QMainWindow, QDialog {{ background: {p['bg']}; }}
QToolTip {{ background: {p['alt']}; color: {p['text']}; border: 1px solid {p['border_hi']};
           padding: 4px 6px; }}
QLabel:disabled, QCheckBox:disabled {{ color: {p['disabled']}; }}
QLabel[role="muted"] {{ color: {p['muted']}; }}
QLabel[role="error"] {{ color: {p['danger']}; }}
QLabel[role="warn"] {{ color: {p['warn']}; }}
QLabel[role="ok"] {{ color: {p['ok']}; }}
QLabel[role="section"] {{ color: {p['muted']}; font-weight: 600; }}
QLabel[role="brand"] {{ color: {p['text']}; font-weight: 700; font-size: 11pt; padding: 0 0 0 2px; }}
QLabel[role="brandSub"] {{ color: {p['accent']}; font-weight: 600; font-size: 11pt; padding: 0 10px 0 0; }}

/* ---------- header bar of the main window */
QFrame#headerBar {{ background: {p['surface']}; border: none; border-bottom: 1px solid {p['border']}; }}
QFrame#flowChip {{ background: {p['alt']}; border: 1px solid {p['border']}; border-radius: 6px; }}

/* ---------- cards */
QGroupBox {{ background: {p['surface']}; border: 1px solid {p['border']}; border-radius: 7px;
             margin-top: 9px; padding-top: 6px; }}
QGroupBox::title {{ subcontrol-origin: margin; subcontrol-position: top left; left: 9px;
                    padding: 0 4px; color: {p['accent']}; font-weight: 600; }}
QGroupBox::indicator {{ width: 13px; height: 13px; }}
QScrollArea {{ background: transparent; border: none; }}
QScrollArea > QWidget > QWidget {{ background: transparent; }}
QStackedWidget {{ background: transparent; }}

/* ---------- inputs */
QLineEdit, QAbstractSpinBox, QComboBox {{
    background: {p['input']}; border: 1px solid {p['border']}; border-radius: 4px;
    padding: 1px 4px; min-height: 18px;
    selection-background-color: {p['accent']}; selection-color: {p['on_accent']}; }}
QLineEdit:hover, QAbstractSpinBox:hover, QComboBox:hover {{ border-color: {p['border_hi']}; }}
QLineEdit:focus, QAbstractSpinBox:focus, QComboBox:focus {{ border-color: {p['accent']}; }}
QLineEdit:disabled, QAbstractSpinBox:disabled, QComboBox:disabled {{
    background: {p['disabled_bg']}; color: {p['disabled']}; border-color: {p['border']}; }}
QLineEdit:read-only {{ background: {p['alt']}; }}
QComboBox {{ padding-right: 16px; }}
QComboBox::drop-down {{ subcontrol-origin: padding; subcontrol-position: center right; width: 16px;
                        border: none; }}
QComboBox::down-arrow {{ image: url("{ic['arrow']}"); width: 9px; height: 6px; }}
QComboBox::down-arrow:disabled {{ image: url("{ic['arrow_dis']}"); }}
QComboBox QAbstractItemView {{ background: {p['surface']}; border: 1px solid {p['border_hi']};
    selection-background-color: {p['accent_soft']}; selection-color: {p['text']}; padding: 2px; }}
QAbstractSpinBox {{ padding-right: 14px; }}
QAbstractSpinBox::up-button, QAbstractSpinBox::down-button {{
    subcontrol-origin: border; width: 14px; border: none; background: transparent; }}
QAbstractSpinBox::up-button {{ subcontrol-position: top right; }}
QAbstractSpinBox::down-button {{ subcontrol-position: bottom right; }}
QAbstractSpinBox::up-arrow {{ image: url("{ic['up']}"); width: 8px; height: 5px; }}
QAbstractSpinBox::down-arrow {{ image: url("{ic['down']}"); width: 8px; height: 5px; }}

QCheckBox, QRadioButton {{ spacing: 6px; background: transparent; }}
QCheckBox::indicator {{ width: 13px; height: 13px; border: 1px solid {p['border_hi']};
                        border-radius: 3px; background: {p['input']}; }}
QCheckBox::indicator:hover {{ border-color: {p['accent']}; }}
QCheckBox::indicator:checked {{ background: {p['accent']}; border-color: {p['accent']};
                                image: url("{ic['check']}"); }}
QCheckBox::indicator:disabled {{ background: {p['disabled_bg']}; border-color: {p['border']}; }}
QCheckBox::indicator:checked:disabled {{ background: {p['disabled']}; }}

/* ---------- buttons */
QPushButton {{ background: {p['alt']}; border: 1px solid {p['border']}; border-radius: 5px;
               padding: 3px 10px; min-height: 18px; }}
QPushButton:hover {{ border-color: {p['border_hi']}; background: {p['surface']}; }}
QPushButton:pressed {{ background: {p['accent_soft']}; }}
QPushButton:disabled {{ color: {p['disabled']}; background: {p['disabled_bg']}; }}
QPushButton[kind="primary"] {{ background: {p['accent']}; color: {p['on_accent']};
                               border-color: {p['accent']}; font-weight: 600; }}
QPushButton[kind="primary"]:hover {{ background: {p['accent_hi']}; border-color: {p['accent_hi']}; }}
QPushButton[kind="primary"]:disabled {{ background: {p['accent_soft']}; border-color: {p['accent_soft']};
                                        color: {p['disabled']}; }}
QPushButton[kind="run"] {{ background: {p['run']}; color: white; border-color: {p['run']};
                           font-weight: 700; padding: 3px 14px; }}
QPushButton[kind="run"]:hover {{ background: {p['run_hi']}; border-color: {p['run_hi']}; }}
QPushButton[kind="run"]:disabled {{ background: {p['run_dis']}; border-color: {p['run_dis']};
                                    color: {p['disabled']}; }}
QPushButton[kind="danger"]:enabled {{ color: {p['danger']}; border-color: {p['danger']}; }}
QPushButton[kind="tool"] {{ background: transparent; border: 1px solid transparent;
    border-radius: 5px; padding: 2px 8px; color: {p['text']}; }}
QPushButton[kind="tool"]:hover {{ background: {p['surface']}; border-color: {p['border_hi']}; }}
QPushButton[kind="tool"]:pressed {{ background: {p['accent_soft']}; }}
QToolButton#themeToggle {{ background: {p['alt']}; border: 1px solid {p['border']}; border-radius: 11px;
    padding: 2px 10px; color: {p['text']}; }}
QToolButton#themeToggle:hover {{ border-color: {p['accent']}; }}

/* ---------- tabs */
QTabWidget::pane {{ border: 1px solid {p['border']}; border-radius: 6px; background: {p['surface']};
                    top: -1px; }}
QTabWidget#mainTabs::pane {{ border: none; background: {p['bg']}; }}
QTabBar {{ qproperty-drawBase: 0; background: transparent; }}
QTabBar::tab {{ background: transparent; color: {p['muted']}; padding: 4px 12px;
                border: none; border-bottom: 2px solid transparent; margin-right: 2px; }}
QTabBar::tab:hover {{ color: {p['text']}; }}
QTabBar::tab:selected {{ color: {p['accent']}; border-bottom: 2px solid {p['accent']}; font-weight: 600; }}
QTabWidget#mainTabs > QTabBar {{ background: {p['surface']}; border-bottom: 1px solid {p['border']}; }}
QTabWidget#mainTabs > QTabBar::tab {{ padding: 7px 18px; font-size: 10pt; margin-right: 0; }}

/* ---------- tables / text */
QTableWidget, QTableView, QListView, QTreeView {{ background: {p['surface']};
    alternate-background-color: {p['alt']}; gridline-color: {p['border']}; border: 1px solid {p['border']};
    selection-background-color: {p['accent_soft']}; selection-color: {p['text']}; }}
QHeaderView::section {{ background: {p['alt']}; color: {p['muted']}; border: none;
    border-right: 1px solid {p['border']}; border-bottom: 1px solid {p['border']};
    padding: 3px 6px; font-weight: 600; }}
QPlainTextEdit, QTextEdit {{ background: {p['input']}; border: 1px solid {p['border']}; border-radius: 4px;
                  selection-background-color: {p['accent']}; selection-color: {p['on_accent']}; }}

/* ---------- status bar / progress / splitter / scroll bars / toolbar / menus */
QStatusBar {{ background: {p['surface']}; border-top: 1px solid {p['border']}; color: {p['muted']}; }}
QStatusBar::item {{ border: none; }}
QStatusBar QLabel {{ color: {p['muted']}; }}
QStatusBar[state="error"] {{ color: {p['danger']}; }}
QProgressBar {{ background: {p['alt']}; border: none; border-radius: 3px; text-align: center; }}
QProgressBar::chunk {{ background: {p['accent']}; border-radius: 3px; }}
QSplitter::handle {{ background: transparent; }}
QSplitter::handle:hover {{ background: {p['accent_soft']}; }}
QScrollBar:vertical {{ background: transparent; width: 10px; margin: 0; }}
QScrollBar:horizontal {{ background: transparent; height: 10px; margin: 0; }}
QScrollBar::handle {{ background: {p['border_hi']}; border-radius: 4px; min-height: 24px; min-width: 24px;
                      margin: 2px; }}
QScrollBar::handle:hover {{ background: {p['muted']}; }}
QScrollBar::add-line, QScrollBar::sub-line {{ width: 0; height: 0; }}
QScrollBar::add-page, QScrollBar::sub-page {{ background: transparent; }}
QToolBar {{ background: transparent; border: none; spacing: 1px; padding: 0; }}
QToolBar QToolButton {{ border: 1px solid transparent; border-radius: 4px; padding: 2px; }}
QToolBar QToolButton:hover {{ background: {p['surface']}; border-color: {p['border']}; }}
QToolBar QToolButton:checked {{ background: {p['accent_soft']}; border-color: {p['accent']}; }}
QToolBar QLabel {{ color: {p['muted']}; }}
QFrame[role="vsep"] {{ background: {p['border']}; max-width: 1px; min-width: 1px; margin: 5px 4px; }}
QMenu {{ background: {p['surface']}; border: 1px solid {p['border_hi']}; padding: 3px; }}
QMenu::item {{ padding: 4px 18px; border-radius: 3px; }}
QMenu::item:selected {{ background: {p['accent_soft']}; }}
QMessageBox {{ background: {p['surface']}; }}
"""


def _palette(p: dict) -> QPalette:
    pal = QPalette()
    for role, key in ((QPalette.Window, "bg"), (QPalette.WindowText, "text"), (QPalette.Base, "input"),
                      (QPalette.AlternateBase, "alt"), (QPalette.Text, "text"),
                      (QPalette.Button, "alt"), (QPalette.ButtonText, "text"),
                      (QPalette.ToolTipBase, "alt"), (QPalette.ToolTipText, "text"),
                      (QPalette.Highlight, "accent"), (QPalette.HighlightedText, "on_accent"),
                      (QPalette.PlaceholderText, "disabled"), (QPalette.Link, "accent")):
        pal.setColor(role, QColor(p[key]))
    for role in (QPalette.WindowText, QPalette.Text, QPalette.ButtonText):
        pal.setColor(QPalette.Disabled, role, QColor(p["disabled"]))
    return pal


def apply(theme: str) -> None:
    """Apply the theme to the whole application (call once before building widgets)."""
    global _current
    _current = theme if theme in PALETTES else "light"
    p = PALETTES[_current]
    app = QApplication.instance()
    try:
        app.styleHints().setColorScheme(Qt.ColorScheme.Dark if _current == "dark" else Qt.ColorScheme.Light)
    except AttributeError:
        pass
    app.setStyle("Fusion")
    app.setPalette(_palette(p))
    app.setStyleSheet(stylesheet(p, _icons(p, _current)))
    QSettings(*_SETTINGS).setValue("theme", _current)
    for w in app.allWidgets():
        retheme = getattr(w, "retheme", None)
        if callable(retheme):
            retheme()


def set_prop(widget: QWidget, key: str, value) -> None:
    """Set a dynamic property used by the style sheet (role / state / kind) and re-polish."""
    if widget.property(key) == value:
        return
    widget.setProperty(key, value)
    st = widget.style()
    st.unpolish(widget)
    st.polish(widget)
    widget.update()


def set_kind(widget: QWidget, kind: str) -> None:
    set_prop(widget, "kind", kind or "")


def set_role(widget: QWidget, role: str) -> None:
    set_prop(widget, "role", role or "")


def label(text: str, role: str = "") -> QLabel:
    lab = QLabel(text)
    if role:
        lab.setProperty("role", role)
    return lab


def vsep() -> QFrame:
    f = QFrame()
    f.setFrameShape(QFrame.NoFrame)
    f.setProperty("role", "vsep")
    return f
