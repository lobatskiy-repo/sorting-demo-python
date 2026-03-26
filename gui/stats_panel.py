"""Панель статистики: лічильники порівнянь та обмінів."""

import tkinter as tk
from config import COLORS, FONTS


class StatsPanel(tk.Frame):
    """Показує кількість порівнянь, обмінів та статус."""

    def __init__(self, parent, **kwargs):
        super().__init__(parent, bg=COLORS["bg_panel"], **kwargs)

        # Порівняння
        comp_frame = tk.Frame(self, bg=COLORS["bg_panel"])
        comp_frame.pack(side="left", expand=True, fill="both", padx=8, pady=6)

        tk.Label(
            comp_frame, text="ПОРІВНЯННЯ", font=FONTS["stats_lbl"],
            bg=COLORS["bg_panel"], fg=COLORS["text_muted"]
        ).pack()
        self.comp_label = tk.Label(
            comp_frame, text="0", font=FONTS["stats_num"],
            bg=COLORS["bg_panel"], fg=COLORS["compare"]
        )
        self.comp_label.pack()

        # Роздільник
        sep = tk.Frame(self, width=1, bg=COLORS["border"])
        sep.pack(side="left", fill="y", pady=8)

        # Обміни
        swap_frame = tk.Frame(self, bg=COLORS["bg_panel"])
        swap_frame.pack(side="left", expand=True, fill="both", padx=8, pady=6)

        tk.Label(
            swap_frame, text="ОБМІНИ", font=FONTS["stats_lbl"],
            bg=COLORS["bg_panel"], fg=COLORS["text_muted"]
        ).pack()
        self.swap_label = tk.Label(
            swap_frame, text="0", font=FONTS["stats_num"],
            bg=COLORS["bg_panel"], fg=COLORS["swap"]
        )
        self.swap_label.pack()

        # Роздільник
        sep2 = tk.Frame(self, width=1, bg=COLORS["border"])
        sep2.pack(side="left", fill="y", pady=8)

        # Статус
        status_frame = tk.Frame(self, bg=COLORS["bg_panel"])
        status_frame.pack(side="left", expand=True, fill="both", padx=8, pady=6)

        tk.Label(
            status_frame, text="СТАТУС", font=FONTS["stats_lbl"],
            bg=COLORS["bg_panel"], fg=COLORS["text_muted"]
        ).pack()
        self.status_label = tk.Label(
            status_frame, text="○ Очікує", font=FONTS["body"],
            bg=COLORS["bg_panel"], fg=COLORS["text_dim"]
        )
        self.status_label.pack()

    def update_stats(self, state):
        """Оновлює лічильники та статус."""
        self.comp_label.config(text=str(state.comparisons))
        self.swap_label.config(text=str(state.swaps))

        if state.done:
            self.status_label.config(text="✓ Готово", fg=COLORS["sorted"])
        else:
            self.status_label.config(text="● Працює...", fg=COLORS["accent"])

    def set_running(self):
        self.status_label.config(text="● Працює...", fg=COLORS["accent"])

    def set_paused(self):
        self.status_label.config(text="⏸ Пауза", fg=COLORS["btn_pause"])

    def reset(self):
        """Скидає всі лічильники."""
        self.comp_label.config(text="0")
        self.swap_label.config(text="0")
        self.status_label.config(text="○ Очікує", fg=COLORS["text_dim"])
