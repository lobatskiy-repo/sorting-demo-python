"""Головний клас додатку — з'єднує всі компоненти."""

import tkinter as tk
from tkinter import ttk
import json
import os

from config import (
    COLORS, FONTS, SPEED_PRESETS,
    DEFAULT_SIZE, MIN_SIZE, MAX_SIZE, DEFAULT_SPEED_IDX,
    APP_TITLE, APP_WIDTH, APP_HEIGHT,
)
from algorithms import ALGORITHMS, ALGORITHM_ORDER
from algorithms.base import SortState
from utils.array_generator import generate_array, ARRAY_TYPES
from utils.sound import SoundEngine
from gui.visualizer import ArrayVisualizer
from gui.stats_panel import StatsPanel
from gui.pseudocode_panel import PseudocodePanel
from gui.theory_panel import TheoryPanel
from gui.quiz_dialog import QuizDialog


def _make_btn(parent, text, font, bg, fg, padx=8, pady=2, command=None):
    """Створює кнопку на основі Label (macOS Tk9 ігнорує bg/fg у tk.Button)."""
    lbl = tk.Label(
        parent, text=text, font=font, bg=bg, fg=fg,
        padx=padx, pady=pady, cursor="hand2",
    )
    if command:
        lbl.bind("<Button-1>", lambda e: command())
    return lbl


class SortingApp:
    """Головне вікно додатку."""

    def __init__(self, root):
        self.root = root
        self.root.title(APP_TITLE)
        self.root.configure(bg=COLORS["bg_main"])
        self.root.geometry(f"{APP_WIDTH}x{APP_HEIGHT}")
        self.root.minsize(900, 600)

        # Стан
        self.current_algo = "bubble"
        self.current_algo2 = "quick"
        self.array_type = "random"
        self.array_size = DEFAULT_SIZE
        self.speed_idx = DEFAULT_SPEED_IDX
        self.current_array = generate_array(DEFAULT_SIZE, "random")

        self.generator = None
        self.generator2 = None
        self.running = False
        self.done = False
        self.done2 = False
        self.compare_mode = False
        self.after_id = None

        self.results = []  # Для графіка результатів
        self.sound = SoundEngine()

        self._build_ui()
        self._reset_view()

    # ══════════════════════════════════════════
    #  UI CONSTRUCTION
    # ══════════════════════════════════════════

    def _build_ui(self):
        """Будує весь інтерфейс."""
        # ── Заголовок ──
        header = tk.Frame(self.root, bg=COLORS["bg_main"])
        header.pack(fill="x", padx=10, pady=(8, 2))

        tk.Label(
            header, text="⟨ Алгоритми Сортування ⟩",
            font=FONTS["title"], bg=COLORS["bg_main"], fg=COLORS["text"]
        ).pack(side="left")

        tk.Label(
            header, text="Інтерактивний асистент",
            font=FONTS["small"], bg=COLORS["bg_main"], fg=COLORS["text_muted"]
        ).pack(side="left", padx=(10, 0), pady=(4, 0))

        # Кнопки тест та звук у заголовку
        right_btns = tk.Frame(header, bg=COLORS["bg_main"])
        right_btns.pack(side="right")

        self.sound_btn = _make_btn(
            right_btns, text="🔇 Звук", font=FONTS["small"],
            bg=COLORS["bg_panel"], fg=COLORS["text_muted"],
            padx=8, pady=2, command=self._toggle_sound
        )
        self.sound_btn.pack(side="left", padx=2)

        _make_btn(
            right_btns, text="🧠 Тест", font=FONTS["small"],
            bg=COLORS["bg_panel"], fg=COLORS["text_muted"],
            padx=8, pady=2, command=self._open_quiz
        ).pack(side="left", padx=2)

        # ── Режим ──
        mode_frame = tk.Frame(self.root, bg=COLORS["bg_main"])
        mode_frame.pack(fill="x", padx=10, pady=(4, 2))

        self.mode_btns = {}
        for mode, label in [("single", "◉ Один алгоритм"), ("compare", "◎ Порівняння")]:
            btn = _make_btn(
                mode_frame, text=label, font=FONTS["small"],
                bg=COLORS["accent_bright"] if mode == "single" else COLORS["bg_panel"],
                fg=COLORS["active_fg"] if mode == "single" else COLORS["text_muted"],
                padx=12, pady=3, command=lambda m=mode: self._set_mode(m)
            )
            btn.pack(side="left", padx=2)
            self.mode_btns[mode] = btn

        # ── Вибір алгоритмів ──
        algo_frame = tk.Frame(self.root, bg=COLORS["bg_main"])
        algo_frame.pack(fill="x", padx=10, pady=2)

        self.algo1_label = tk.Label(
            algo_frame, text="①", font=FONTS["small"],
            bg=COLORS["bg_main"], fg=COLORS["accent"]
        )

        self.algo_btns = {}
        for key in ALGORITHM_ORDER:
            name = ALGORITHMS[key][0]
            btn = _make_btn(
                algo_frame, text=name, font=FONTS["small"],
                bg=COLORS["accent_bright"] if key == self.current_algo else COLORS["bg_panel"],
                fg=COLORS["active_fg"] if key == self.current_algo else COLORS["text_muted"],
                padx=8, pady=2, command=lambda k=key: self._set_algo(k)
            )
            btn.pack(side="left", padx=2)
            self.algo_btns[key] = btn

        # Другий рядок алгоритмів (для режиму порівняння)
        self.algo2_frame = tk.Frame(self.root, bg=COLORS["bg_main"])

        self.algo2_btns = {}
        tk.Label(
            self.algo2_frame, text="②", font=FONTS["small"],
            bg=COLORS["bg_main"], fg=COLORS["pivot"]
        ).pack(side="left", padx=(0, 4))

        for key in ALGORITHM_ORDER:
            name = ALGORITHMS[key][0]
            btn = _make_btn(
                self.algo2_frame, text=name, font=FONTS["small"],
                bg=COLORS["pivot"] if key == self.current_algo2 else COLORS["bg_panel"],
                fg=COLORS["active_fg"] if key == self.current_algo2 else COLORS["text_muted"],
                padx=8, pady=2, command=lambda k=key: self._set_algo2(k)
            )
            btn.pack(side="left", padx=2)
            self.algo2_btns[key] = btn

        # ── Панель керування ──
        ctrl_frame = tk.Frame(self.root, bg=COLORS["bg_main"])
        ctrl_frame.pack(fill="x", padx=10, pady=4)

        # Тип масиву
        tk.Label(ctrl_frame, text="Масив:", font=FONTS["small"],
                 bg=COLORS["bg_main"], fg=COLORS["text_muted"]).pack(side="left", padx=(0, 4))
        self.array_type_var = tk.StringVar(value="random")
        type_menu = ttk.Combobox(
            ctrl_frame, textvariable=self.array_type_var,
            values=list(ARRAY_TYPES.values()),
            state="readonly", width=16, font=FONTS["small"]
        )
        type_menu.set(ARRAY_TYPES["random"])
        type_menu.pack(side="left", padx=4)
        type_menu.bind("<<ComboboxSelected>>", self._on_type_change)

        # Розмір
        tk.Label(ctrl_frame, text="  n =", font=FONTS["small"],
                 bg=COLORS["bg_main"], fg=COLORS["text_muted"]).pack(side="left")
        self.size_var = tk.IntVar(value=DEFAULT_SIZE)
        self.size_label = tk.Label(ctrl_frame, text=str(DEFAULT_SIZE),
                                    font=FONTS["mono"], bg=COLORS["bg_main"], fg=COLORS["accent"])
        self.size_label.pack(side="left", padx=(2, 4))
        size_scale = tk.Scale(
            ctrl_frame, from_=MIN_SIZE, to=MAX_SIZE,
            orient="horizontal", variable=self.size_var,
            showvalue=False, length=100,
            bg=COLORS["bg_main"], fg=COLORS["text"],
            troughcolor=COLORS["bg_panel"], highlightthickness=0,
            command=self._on_size_change
        )
        size_scale.pack(side="left", padx=4)

        # Швидкість
        tk.Label(ctrl_frame, text="  Швидкість:", font=FONTS["small"],
                 bg=COLORS["bg_main"], fg=COLORS["text_muted"]).pack(side="left")
        self.speed_btns = []
        for i, (label, _) in enumerate(SPEED_PRESETS):
            btn = _make_btn(
                ctrl_frame, text=label, font=("Consolas", 8),
                bg=COLORS["accent_bright"] if i == DEFAULT_SPEED_IDX else COLORS["bg_panel"],
                fg=COLORS["active_fg"] if i == DEFAULT_SPEED_IDX else COLORS["text_muted"],
                padx=4, pady=1, command=lambda idx=i: self._set_speed(idx)
            )
            btn.pack(side="left", padx=1)
            self.speed_btns.append(btn)

        # ── Кнопки дій ──
        action_frame = tk.Frame(self.root, bg=COLORS["bg_main"])
        action_frame.pack(fill="x", padx=10, pady=4)

        self.play_btn = _make_btn(
            action_frame, text="▶ ЗАПУСК", font=FONTS["btn"],
            bg=COLORS["btn_play"], fg=COLORS["active_fg"],
            padx=20, pady=5, command=self._play
        )
        self.play_btn.pack(side="left", padx=4)

        self.step_btn = _make_btn(
            action_frame, text="⏭ Крок", font=FONTS["btn"],
            bg=COLORS["bg_panel"], fg=COLORS["text"],
            padx=14, pady=5, command=self._step
        )
        self.step_btn.pack(side="left", padx=4)

        self.reset_btn = _make_btn(
            action_frame, text="↺ Скинути", font=FONTS["btn"],
            bg=COLORS["bg_panel"], fg=COLORS["text"],
            padx=14, pady=5, command=self._reset
        )
        self.reset_btn.pack(side="left", padx=4)

        # ── Легенда ──
        legend_frame = tk.Frame(action_frame, bg=COLORS["bg_main"])
        legend_frame.pack(side="right")
        for color, label in [
            (COLORS["compare"], "Порівняння"),
            (COLORS["swap"], "Обмін"),
            (COLORS["pivot"], "Pivot"),
            (COLORS["merge"], "Злиття"),
            (COLORS["sorted"], "Відсортовано"),
        ]:
            dot = tk.Canvas(legend_frame, width=8, height=8, bg=COLORS["bg_main"], highlightthickness=0)
            dot.create_rectangle(0, 0, 8, 8, fill=color, outline="")
            dot.pack(side="left", padx=(6, 2))
            tk.Label(legend_frame, text=label, font=("Segoe UI", 7),
                     bg=COLORS["bg_main"], fg=COLORS["text_muted"]).pack(side="left")

        # ── Головна область (візуалізація + бічна панель) ──
        main_area = tk.Frame(self.root, bg=COLORS["bg_main"])
        main_area.pack(fill="both", expand=True, padx=10, pady=(2, 6))

        # Лівий стовпець — візуалізація
        left_col = tk.Frame(main_area, bg=COLORS["bg_main"])
        left_col.pack(side="left", fill="both", expand=True)

        # Контейнер для одного/двох візуалізаторів
        self.viz_container = tk.Frame(left_col, bg=COLORS["bg_main"])
        self.viz_container.pack(fill="both", expand=True)

        # Один візуалізатор
        self.viz_frame1 = tk.Frame(self.viz_container, bg=COLORS["bg_panel"], bd=1, relief="flat")
        self.viz_label1 = tk.Label(self.viz_frame1, text="", font=FONTS["small"],
                                    bg=COLORS["bg_panel"], fg=COLORS["accent"], anchor="w")

        self.visualizer = ArrayVisualizer(self.viz_frame1, height=220)

        # Другий візуалізатор (для порівняння)
        self.viz_frame2 = tk.Frame(self.viz_container, bg=COLORS["bg_panel"], bd=1, relief="flat")
        self.viz_label2 = tk.Label(self.viz_frame2, text="", font=FONTS["small"],
                                    bg=COLORS["bg_panel"], fg=COLORS["pivot"], anchor="w")
        self.visualizer2 = ArrayVisualizer(self.viz_frame2, height=180)

        self.stats2 = None

        # Повідомлення
        self.msg_label = tk.Label(
            left_col, text="Натисніть «Запуск» або «Крок» для початку",
            font=FONTS["mono_sm"], bg=COLORS["bg_dark"],
            fg=COLORS["text_dim"], anchor="center", pady=4
        )
        self.msg_label.pack(fill="x", pady=(4, 0))

        # Статистика
        self.stats = StatsPanel(left_col, height=60)
        self.stats.pack(fill="x", pady=(4, 0))

        # Графік результатів
        self.results_frame = tk.Frame(left_col, bg=COLORS["bg_main"])
        self.results_frame.pack(fill="x", pady=(4, 0))

        # Правий стовпець — псевдокод + теорія
        right_col = tk.Frame(main_area, bg=COLORS["bg_main"], width=280)
        right_col.pack(side="right", fill="y", padx=(8, 0))
        right_col.pack_propagate(False)

        self.pseudocode = PseudocodePanel(right_col)
        self.pseudocode.pack(fill="x", pady=(0, 4))

        self.theory = TheoryPanel(right_col)
        self.theory.pack(fill="both", expand=True)

    # ══════════════════════════════════════════
    #  LAYOUT MANAGEMENT
    # ══════════════════════════════════════════

    def _layout_single(self):
        """Розкладка для одного алгоритму."""
        self.viz_frame2.pack_forget()
        self.viz_label1.pack_forget()

        self.viz_frame1.pack(fill="both", expand=True)
        self.visualizer.pack(fill="both", expand=True)

    def _layout_compare(self):
        """Розкладка для порівняння двох алгоритмів."""
        self.viz_frame1.pack(fill="both", expand=True, pady=(0, 2))
        self.viz_label1.pack(fill="x", padx=6, pady=(4, 0))
        self.viz_label1.config(text=f"① {ALGORITHMS[self.current_algo][0]}")
        self.visualizer.pack(fill="both", expand=True)

        self.viz_frame2.pack(fill="both", expand=True, pady=(2, 0))
        self.viz_label2.pack(fill="x", padx=6, pady=(4, 0))
        self.viz_label2.config(text=f"② {ALGORITHMS[self.current_algo2][0]}")
        self.visualizer2.pack(fill="both", expand=True)

    # ══════════════════════════════════════════
    #  EVENT HANDLERS
    # ══════════════════════════════════════════

    def _set_mode(self, mode):
        """Переключає режим (один / порівняння)."""
        self.compare_mode = (mode == "compare")
        for m, btn in self.mode_btns.items():
            btn.config(
                bg=COLORS["accent_bright"] if m == mode else COLORS["bg_panel"],
                fg=COLORS["active_fg"] if m == mode else COLORS["text_muted"]
            )
        if self.compare_mode:
            self.algo2_frame.pack(fill="x", padx=10, pady=2,
                                   after=self.algo_btns[ALGORITHM_ORDER[-1]].master)
            self.algo1_label.pack(side="left", padx=(0, 4),
                                   before=self.algo_btns[ALGORITHM_ORDER[0]])
        else:
            self.algo2_frame.pack_forget()
            self.algo1_label.pack_forget()

        self._reset()

    def _set_algo(self, key):
        """Вибирає перший алгоритм."""
        self.current_algo = key
        for k, btn in self.algo_btns.items():
            btn.config(
                bg=COLORS["accent_bright"] if k == key else COLORS["bg_panel"],
                fg=COLORS["active_fg"] if k == key else COLORS["text_muted"]
            )
        self.pseudocode.set_algorithm(key)
        self.theory.set_algorithm(key)
        self._reset()

    def _set_algo2(self, key):
        """Вибирає другий алгоритм (для порівняння)."""
        if key == self.current_algo:
            return
        self.current_algo2 = key
        for k, btn in self.algo2_btns.items():
            btn.config(
                bg=COLORS["pivot"] if k == key else COLORS["bg_panel"],
                fg=COLORS["active_fg"] if k == key else COLORS["text_muted"]
            )
        self._reset()

    def _set_speed(self, idx):
        """Встановлює швидкість анімації."""
        self.speed_idx = idx
        for i, btn in enumerate(self.speed_btns):
            btn.config(
                bg=COLORS["accent_bright"] if i == idx else COLORS["bg_panel"],
                fg=COLORS["active_fg"] if i == idx else COLORS["text_muted"]
            )

    def _on_type_change(self, event=None):
        """Обробка зміни типу масиву."""
        selected_name = self.array_type_var.get()
        for key, name in ARRAY_TYPES.items():
            if name == selected_name:
                self.array_type = key
                break
        self._reset()

    def _on_size_change(self, val=None):
        """Обробка зміни розміру масиву."""
        self.array_size = self.size_var.get()
        self.size_label.config(text=str(self.array_size))
        self._reset()

    def _toggle_sound(self):
        """Вмикає/вимикає звук."""
        enabled = self.sound.toggle()
        self.sound_btn.config(
            text="🔊 Звук" if enabled else "🔇 Звук",
            bg=COLORS["accent_bright"] if enabled else COLORS["bg_panel"],
            fg=COLORS["active_fg"] if enabled else COLORS["text_muted"]
        )

    def _open_quiz(self):
        """Відкриває діалог тесту."""
        QuizDialog(self.root)

    # ══════════════════════════════════════════
    #  SORTING CONTROL
    # ══════════════════════════════════════════

    def _get_speed_ms(self):
        return SPEED_PRESETS[self.speed_idx][1]

    def _play(self):
        """Запускає/продовжує анімацію."""
        if self.done and (not self.compare_mode or self.done2):
            return

        if self.generator is None:
            _, sort_fn = ALGORITHMS[self.current_algo]
            self.generator = sort_fn(self.current_array)
        if self.compare_mode and self.generator2 is None:
            _, sort_fn2 = ALGORITHMS[self.current_algo2]
            self.generator2 = sort_fn2(self.current_array)

        self.running = True
        self.play_btn.config(text="⏸ ПАУЗА", bg=COLORS["btn_pause"], fg=COLORS["active_fg"])
        self.play_btn.bind("<Button-1>", lambda e: self._pause())
        self.step_btn.config(fg=COLORS["text_muted"])
        self.step_btn.unbind("<Button-1>")
        self.stats.set_running()
        self._animate()

    def _pause(self):
        """Ставить на паузу."""
        self.running = False
        if self.after_id:
            self.root.after_cancel(self.after_id)
            self.after_id = None
        self.play_btn.config(text="▶ ЗАПУСК", bg=COLORS["btn_play"], fg=COLORS["active_fg"])
        self.play_btn.bind("<Button-1>", lambda e: self._play())
        self.step_btn.config(fg=COLORS["text"])
        self.step_btn.bind("<Button-1>", lambda e: self._step())
        self.stats.set_paused()

    def _step(self):
        """Один крок вперед."""
        if self.done and (not self.compare_mode or self.done2):
            return

        if self.generator is None:
            _, sort_fn = ALGORITHMS[self.current_algo]
            self.generator = sort_fn(self.current_array)
        if self.compare_mode and self.generator2 is None:
            _, sort_fn2 = ALGORITHMS[self.current_algo2]
            self.generator2 = sort_fn2(self.current_array)

        self._do_step()

    def _reset(self):
        """Повне скидання."""
        self.running = False
        if self.after_id:
            self.root.after_cancel(self.after_id)
            self.after_id = None

        self.generator = None
        self.generator2 = None
        self.done = False
        self.done2 = False
        self.results.clear()

        self.current_array = generate_array(self.array_size, self.array_type)

        self.play_btn.config(text="▶ ЗАПУСК", bg=COLORS["btn_play"], fg=COLORS["active_fg"])
        self.play_btn.bind("<Button-1>", lambda e: self._play())
        self.step_btn.config(fg=COLORS["text"])
        self.step_btn.bind("<Button-1>", lambda e: self._step())

        self.stats.reset()
        self.pseudocode.set_algorithm(self.current_algo)
        self.pseudocode.reset()
        self.theory.set_algorithm(self.current_algo)

        self.msg_label.config(
            text="Натисніть «Запуск» або «Крок» для початку",
            fg=COLORS["text_dim"]
        )

        self._reset_view()

    def _reset_view(self):
        """Перебудовує візуальну розкладку."""
        if self.compare_mode:
            self._layout_compare()
        else:
            self._layout_single()

        # Треба дочекатися layout
        self.root.update_idletasks()
        self.visualizer.draw_initial(self.current_array)
        if self.compare_mode:
            self.visualizer2.draw_initial(self.current_array)

        # Очищуємо результати
        for w in self.results_frame.winfo_children():
            w.destroy()

    def _animate(self):
        """Цикл анімації."""
        if not self.running:
            return

        self._do_step()

        all_done = self.done and (not self.compare_mode or self.done2)
        if all_done:
            self.running = False
            self.play_btn.config(text="▶ ЗАПУСК", bg=COLORS["bg_panel"],
                                  fg=COLORS["text_muted"])
            self.play_btn.unbind("<Button-1>")
            self.step_btn.config(fg=COLORS["text_muted"])
            self.step_btn.unbind("<Button-1>")
            return

        self.after_id = self.root.after(self._get_speed_ms(), self._animate)

    def _do_step(self):
        """Виконує один крок для всіх активних генераторів."""
        # Перший алгоритм
        if not self.done and self.generator:
            try:
                state = next(self.generator)
                self.visualizer.draw_state(state)
                self.stats.update_stats(state)
                self.pseudocode.highlight_line(state.active_line)
                self.sound.play_for_state(state)
                self.msg_label.config(
                    text=state.message,
                    fg=COLORS["sorted"] if state.done else COLORS["text_dim"]
                )
                if state.done:
                    self.done = True
                    self.results.append({
                        "algo": self.current_algo,
                        "name": ALGORITHMS[self.current_algo][0],
                        "comps": state.comparisons,
                        "swaps": state.swaps
                    })
            except StopIteration:
                self.done = True

        # Другий алгоритм (режим порівняння)
        if self.compare_mode and not self.done2 and self.generator2:
            try:
                state2 = next(self.generator2)
                self.visualizer2.draw_state(state2)
                if state2.done:
                    self.done2 = True
                    self.results.append({
                        "algo": self.current_algo2,
                        "name": ALGORITHMS[self.current_algo2][0],
                        "comps": state2.comparisons,
                        "swaps": state2.swaps
                    })
            except StopIteration:
                self.done2 = True

        # Показуємо графік результатів коли все завершено
        all_done = self.done and (not self.compare_mode or self.done2)
        if all_done and self.results:
            self._show_results()

    def _show_results(self):
        """Показує графік результатів після завершення."""
        for w in self.results_frame.winfo_children():
            w.destroy()

        if not self.results:
            return

        frame = tk.Frame(self.results_frame, bg=COLORS["bg_panel"], padx=10, pady=8)
        frame.pack(fill="x", pady=4)

        tk.Label(
            frame, text="📊 Результати", font=FONTS["heading"],
            bg=COLORS["bg_panel"], fg=COLORS["text"]
        ).pack(anchor="w")

        max_comps = max(r["comps"] for r in self.results) or 1

        for r in self.results:
            row = tk.Frame(frame, bg=COLORS["bg_panel"])
            row.pack(fill="x", pady=3)

            tk.Label(
                row, text=r["name"], font=FONTS["mono_sm"],
                bg=COLORS["bg_panel"], fg=COLORS["text_dim"],
                width=14, anchor="e"
            ).pack(side="left")

            bar_frame = tk.Frame(row, bg=COLORS["bg_dark"], height=16)
            bar_frame.pack(side="left", fill="x", expand=True, padx=6)
            bar_frame.pack_propagate(False)

            pct = r["comps"] / max_comps
            bar = tk.Frame(bar_frame, bg=COLORS["compare"], height=16)
            bar.place(relwidth=pct, relheight=1.0)

            tk.Label(
                row, text=f"⇄{r['comps']}  ⇅{r['swaps']}",
                font=("Consolas", 8), bg=COLORS["bg_panel"],
                fg=COLORS["text_muted"], width=18, anchor="w"
            ).pack(side="left")
