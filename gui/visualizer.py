"""Canvas-візуалізатор масиву стовпчиковою діаграмою."""

import tkinter as tk
from config import COLORS


class ArrayVisualizer(tk.Canvas):
    """Візуалізує масив як стовпчикову діаграму з кольоровим кодуванням."""

    def __init__(self, parent, **kwargs):
        kwargs.setdefault("bg", COLORS["bg_dark"])
        kwargs.setdefault("highlightthickness", 0)
        kwargs.setdefault("bd", 0)
        super().__init__(parent, **kwargs)
        self._current_state = None

    def draw_initial(self, arr):
        """Малює початковий масив без стану."""
        from algorithms.base import SortState
        state = SortState(array=arr)
        self.draw_state(state)

    def draw_state(self, state):
        """Перемальовує масив за поточним SortState."""
        self._current_state = state
        self.delete("all")

        arr = state.array
        if not arr:
            return

        n = len(arr)
        max_val = max(arr)
        w = self.winfo_width()
        h = self.winfo_height()

        if w < 10 or h < 10:
            self.after(50, lambda: self.draw_state(state))
            return

        pad_x = 8
        pad_top = 20
        pad_bottom = 8
        usable_w = w - 2 * pad_x
        usable_h = h - pad_top - pad_bottom

        bar_w = usable_w / n
        gap = max(1, int(bar_w * 0.1)) if n <= 50 else 0

        for i, val in enumerate(arr):
            x0 = pad_x + i * bar_w + gap
            x1 = pad_x + (i + 1) * bar_w - gap
            bar_h = (val / max_val) * usable_h if max_val > 0 else 0
            y0 = h - pad_bottom - bar_h
            y1 = h - pad_bottom

            color = self._get_color(i, state)
            self.create_rectangle(x0, y0, x1, y1, fill=color, outline="", width=0)

            # Значення зверху для малих масивів
            if n <= 20 and bar_w > 15:
                self.create_text(
                    (x0 + x1) / 2, y0 - 8,
                    text=str(val), fill=COLORS["text_dim"],
                    font=("Consolas", 8), anchor="s"
                )

    def _get_color(self, idx, state):
        """Визначає колір стовпчика за станом."""
        if state.done:
            return COLORS["sorted"]
        if idx in state.swapping:
            return COLORS["swap"]
        if idx in state.comparing:
            return COLORS["compare"]
        if idx == state.pivot:
            return COLORS["pivot"]
        if idx in state.merging:
            return COLORS["merge"]
        if idx in state.sorted_indices:
            return COLORS["sorted"]
        return COLORS["bar_default"]
