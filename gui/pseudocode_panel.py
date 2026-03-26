"""Панель псевдокоду з підсвіткою поточного рядка."""

import tkinter as tk
import json
import os
from config import COLORS, FONTS


class PseudocodePanel(tk.Frame):
    """Показує псевдокод алгоритму з підсвіткою активного рядка."""

    def __init__(self, parent, **kwargs):
        super().__init__(parent, bg=COLORS["bg_panel"], **kwargs)

        # Заголовок
        self.title_label = tk.Label(
            self, text="Псевдокод", font=FONTS["small"],
            bg=COLORS["bg_panel"], fg=COLORS["text_muted"],
            anchor="w"
        )
        self.title_label.pack(fill="x", padx=8, pady=(6, 2))

        # Рядки псевдокоду
        self.lines_frame = tk.Frame(self, bg=COLORS["bg_dark"])
        self.lines_frame.pack(fill="both", expand=True, padx=4, pady=4)

        self.line_labels = []
        self._current_algo = None

        # Завантаження даних
        data_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "pseudocode.json")
        with open(data_path, "r", encoding="utf-8") as f:
            self.pseudocode_data = json.load(f)

    def set_algorithm(self, algo_key):
        """Встановлює алгоритм та показує його псевдокод."""
        if algo_key == self._current_algo:
            return
        self._current_algo = algo_key

        # Видаляємо старі рядки
        for lbl in self.line_labels:
            lbl.destroy()
        self.line_labels.clear()

        lines = self.pseudocode_data.get(algo_key, [])
        for i, line in enumerate(lines):
            lbl = tk.Label(
                self.lines_frame, text=f"  {line}",
                font=FONTS["mono_xs"], anchor="w",
                bg=COLORS["bg_dark"], fg=COLORS["text_muted"],
                padx=6, pady=1
            )
            lbl.pack(fill="x")
            self.line_labels.append(lbl)

    def highlight_line(self, line_idx):
        """Підсвічує рядок із заданим індексом."""
        for i, lbl in enumerate(self.line_labels):
            if i == line_idx:
                lbl.configure(
                    bg=COLORS["accent"] + "15" if len(COLORS["accent"]) <= 7 else COLORS["bg_panel"],
                    fg=COLORS["accent"],
                    font=(FONTS["mono_xs"][0], FONTS["mono_xs"][1], "bold")
                )
            else:
                lbl.configure(
                    bg=COLORS["bg_dark"],
                    fg=COLORS["text_muted"],
                    font=FONTS["mono_xs"]
                )

    def reset(self):
        """Скидає підсвітку."""
        for lbl in self.line_labels:
            lbl.configure(
                bg=COLORS["bg_dark"],
                fg=COLORS["text_muted"],
                font=FONTS["mono_xs"]
            )
