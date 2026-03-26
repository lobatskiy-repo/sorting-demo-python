"""Панель теорії: опис алгоритму, складність, стабільність."""

import tkinter as tk
import json
import os
from config import COLORS, FONTS


class TheoryPanel(tk.Frame):
    """Показує теоретичну інформацію про обраний алгоритм."""

    def __init__(self, parent, **kwargs):
        super().__init__(parent, bg=COLORS["bg_panel"], **kwargs)

        # Завантажуємо дані
        data_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "theory.json")
        with open(data_path, "r", encoding="utf-8") as f:
            self.theory_data = json.load(f)

        # Заголовок
        self.title_label = tk.Label(
            self, text="", font=FONTS["heading"],
            bg=COLORS["bg_panel"], fg=COLORS["text"],
            anchor="w", wraplength=350
        )
        self.title_label.pack(fill="x", padx=10, pady=(8, 4))

        # Опис ідеї
        self.idea_label = tk.Label(
            self, text="", font=FONTS["body"],
            bg=COLORS["bg_panel"], fg=COLORS["text_dim"],
            anchor="nw", justify="left", wraplength=350
        )
        self.idea_label.pack(fill="x", padx=10, pady=(0, 8))

        # Фрейм зі складністю
        self.complexity_frame = tk.Frame(self, bg=COLORS["bg_panel"])
        self.complexity_frame.pack(fill="x", padx=6, pady=(0, 4))

        self._complexity_widgets = []
        self._current_algo = None

    def set_algorithm(self, algo_key):
        """Оновлює теоретичну інформацію."""
        if algo_key == self._current_algo:
            return
        self._current_algo = algo_key

        info = self.theory_data.get(algo_key, {})
        self.title_label.config(text=info.get("name", ""))
        self.idea_label.config(text=info.get("idea", ""))

        # Видаляємо старі картки
        for w in self._complexity_widgets:
            w.destroy()
        self._complexity_widgets.clear()

        # Створюємо картки складності
        cards_data = [
            ("Найкращий", info.get("best", "—"), COLORS["sorted"]),
            ("Середній", info.get("avg", "—"), COLORS["compare"]),
            ("Найгірший", info.get("worst", "—"), COLORS["swap"]),
            ("Пам'ять", info.get("memory", "—"), COLORS["accent"]),
            ("Стабільний", "Так" if info.get("stable") else "Ні", COLORS["pivot"]),
        ]

        for label, value, color in cards_data:
            card = tk.Frame(self.complexity_frame, bg=COLORS["bg_dark"], padx=8, pady=4)
            card.pack(side="left", padx=3, pady=2, fill="x", expand=True)

            tk.Label(
                card, text=label.upper(), font=("Segoe UI", 7),
                bg=COLORS["bg_dark"], fg=COLORS["text_muted"]
            ).pack()
            tk.Label(
                card, text=value, font=("Consolas", 11, "bold"),
                bg=COLORS["bg_dark"], fg=color
            ).pack()
            self._complexity_widgets.append(card)

        # Коли використовувати
        when = info.get("when_to_use", "")
        if when:
            when_lbl = tk.Label(
                self, text=f"💡 {when}",
                font=FONTS["small"], bg=COLORS["bg_panel"],
                fg=COLORS["text_muted"], anchor="nw",
                justify="left", wraplength=350
            )
            when_lbl.pack(fill="x", padx=10, pady=(4, 8))
            self._complexity_widgets.append(when_lbl)
