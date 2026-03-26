"""Діалогове вікно тесту на закріплення знань."""

import tkinter as tk
from tkinter import messagebox
import json
import os
import random
from config import COLORS, FONTS


class QuizDialog(tk.Toplevel):
    """Міні-тест із питаннями про алгоритми сортування."""

    def __init__(self, parent):
        super().__init__(parent)
        self.title("Тест: Алгоритми сортування")
        self.configure(bg=COLORS["bg_main"])
        self.geometry("550x420")
        self.resizable(False, False)
        self.transient(parent)
        self.grab_set()

        # Завантаження питань
        data_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "quiz.json")
        with open(data_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        self.questions = data["questions"]
        random.shuffle(self.questions)

        self.current_idx = 0
        self.score = 0
        self.total = len(self.questions)
        self.selected = tk.IntVar(value=-1)

        # ── Заголовок ──
        header = tk.Frame(self, bg=COLORS["bg_panel"], pady=10)
        header.pack(fill="x")
        tk.Label(
            header, text="🧠 Тест на закріплення знань",
            font=FONTS["heading"], bg=COLORS["bg_panel"], fg=COLORS["text"]
        ).pack()
        self.progress_label = tk.Label(
            header, text="", font=FONTS["small"],
            bg=COLORS["bg_panel"], fg=COLORS["text_muted"]
        )
        self.progress_label.pack()

        # ── Питання ──
        self.question_frame = tk.Frame(self, bg=COLORS["bg_main"], padx=20, pady=10)
        self.question_frame.pack(fill="both", expand=True)

        self.question_label = tk.Label(
            self.question_frame, text="", font=FONTS["body"],
            bg=COLORS["bg_main"], fg=COLORS["text"],
            wraplength=480, justify="left", anchor="w"
        )
        self.question_label.pack(fill="x", pady=(10, 15))

        self.option_buttons = []
        for i in range(4):
            rb = tk.Radiobutton(
                self.question_frame, text="", variable=self.selected, value=i,
                font=FONTS["body"], bg=COLORS["bg_main"], fg=COLORS["text_dim"],
                selectcolor=COLORS["bg_panel"], activebackground=COLORS["bg_main"],
                activeforeground=COLORS["accent"], anchor="w",
                padx=10, pady=3, indicatoron=True,
                highlightthickness=0, bd=0
            )
            rb.pack(fill="x", padx=10)
            self.option_buttons.append(rb)

        # ── Кнопки ──
        btn_frame = tk.Frame(self, bg=COLORS["bg_main"], pady=10)
        btn_frame.pack(fill="x")

        self.submit_btn = tk.Button(
            btn_frame, text="Відповісти", font=FONTS["btn"],
            bg=COLORS["accent"], fg=COLORS["bg_main"],
            activebackground=COLORS["sorted"],
            relief="flat", padx=20, pady=6,
            cursor="hand2", command=self._check_answer
        )
        self.submit_btn.pack()

        self._show_question()

    def _show_question(self):
        """Показує поточне питання."""
        if self.current_idx >= self.total:
            self._show_results()
            return

        q = self.questions[self.current_idx]
        self.progress_label.config(
            text=f"Питання {self.current_idx + 1} з {self.total}  ·  Бали: {self.score}"
        )
        self.question_label.config(text=q["question"])
        self.selected.set(-1)

        for i, btn in enumerate(self.option_buttons):
            btn.config(
                text=q["options"][i],
                fg=COLORS["text_dim"],
                state="normal"
            )

        self.submit_btn.config(text="Відповісти", state="normal", command=self._check_answer)

    def _check_answer(self):
        """Перевіряє відповідь."""
        sel = self.selected.get()
        if sel == -1:
            return

        q = self.questions[self.current_idx]
        correct = q["correct"]

        for i, btn in enumerate(self.option_buttons):
            btn.config(state="disabled")
            if i == correct:
                btn.config(fg=COLORS["sorted"])
            elif i == sel and sel != correct:
                btn.config(fg=COLORS["swap"])

        if sel == correct:
            self.score += 1

        self.submit_btn.config(text="Далі →", command=self._next_question)

    def _next_question(self):
        """Переходить до наступного питання."""
        self.current_idx += 1
        self._show_question()

    def _show_results(self):
        """Показує результат тесту."""
        for w in self.question_frame.winfo_children():
            w.destroy()

        pct = int(self.score / self.total * 100)
        if pct >= 80:
            emoji, msg = "🏆", "Відмінно! Ви чудово знаєте алгоритми!"
            color = COLORS["sorted"]
        elif pct >= 60:
            emoji, msg = "👍", "Добре! Ще трохи практики і буде ідеально."
            color = COLORS["compare"]
        else:
            emoji, msg = "📚", "Варто повторити теорію та спробувати ще раз."
            color = COLORS["swap"]

        tk.Label(
            self.question_frame, text=emoji, font=("Segoe UI", 48),
            bg=COLORS["bg_main"], fg=color
        ).pack(pady=(20, 10))

        tk.Label(
            self.question_frame,
            text=f"{self.score} / {self.total}  ({pct}%)",
            font=("Consolas", 28, "bold"),
            bg=COLORS["bg_main"], fg=color
        ).pack(pady=5)

        tk.Label(
            self.question_frame, text=msg, font=FONTS["body"],
            bg=COLORS["bg_main"], fg=COLORS["text_dim"],
            wraplength=400
        ).pack(pady=10)

        self.submit_btn.config(text="Закрити", command=self.destroy)
        self.progress_label.config(text=f"Результат: {self.score}/{self.total}")
