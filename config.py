"""Конфігурація додатку: кольори, шрифти, константи."""

import sys
import os


def get_base_path():
    """Повертає базовий шлях проєкту (працює і з PyInstaller)."""
    if getattr(sys, '_MEIPASS', None):
        return sys._MEIPASS
    return os.path.dirname(os.path.abspath(__file__))

COLORS = {
    "bg_main":     "#0f172a",
    "bg_panel":    "#1e293b",
    "bg_dark":     "#0f172a",
    "bg_input":    "#334155",
    "text":        "#e2e8f0",
    "text_dim":    "#94a3b8",
    "text_muted":  "#8494a7",
    "accent":      "#38bdf8",
    "accent_bright": "#7dd3fc",
    "active_fg":   "#011627",
    "bar_default": "#475569",
    "compare":     "#f59e0b",
    "swap":        "#ef4444",
    "pivot":       "#c084fc",
    "merge":       "#60a5fa",
    "sorted":      "#22c55e",
    "btn_play":    "#22c55e",
    "btn_pause":   "#f59e0b",
    "btn_reset":   "#64748b",
    "border":      "#334155",
}

FONTS = {
    "title":     ("Segoe UI", 16, "bold"),
    "heading":   ("Segoe UI", 12, "bold"),
    "body":      ("Segoe UI", 10),
    "mono":      ("Consolas", 10),
    "mono_sm":   ("Consolas", 9),
    "mono_xs":   ("Consolas", 8),
    "stats_num": ("Consolas", 22, "bold"),
    "stats_lbl": ("Segoe UI", 8),
    "small":     ("Segoe UI", 8),
    "btn":       ("Segoe UI", 10, "bold"),
}

SPEED_PRESETS = [
    ("0.5x", 500),
    ("1x",   200),
    ("2x",   100),
    ("5x",   40),
    ("10x",  15),
    ("Max",  1),
]

DEFAULT_SIZE = 30
MIN_SIZE = 8
MAX_SIZE = 60
DEFAULT_SPEED_IDX = 2

APP_TITLE = "Електронний асистент вивчення алгоритмів сортування"
APP_WIDTH = 1100
APP_HEIGHT = 750
