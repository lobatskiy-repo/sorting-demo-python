#!/usr/bin/env python3
"""
Електронний асистент вивчення алгоритмів сортування.

Інтерактивний навчальний додаток для покрокової візуалізації
алгоритмів сортування з GUI-інтерфейсом на Tkinter.

Автор: Студент спеціальності 014.09 Середня освіта (Інформатика)
Дисципліна: Програмування на Python
"""

import tkinter as tk
import sys
import os

# Додаємо корінь проєкту до шляху
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from gui.app import SortingApp
from config import APP_TITLE


def main():
    root = tk.Tk()
    root.title(APP_TITLE)

    # Стиль для ttk-компонентів
    try:
        style = __import__("tkinter.ttk", fromlist=["Style"]).Style()
        style.theme_use("clam")
    except Exception:
        pass

    app = SortingApp(root)

    # Центруємо вікно
    root.update_idletasks()
    w = root.winfo_width()
    h = root.winfo_height()
    x = (root.winfo_screenwidth() - w) // 2
    y = (root.winfo_screenheight() - h) // 2
    root.geometry(f"+{x}+{y}")

    root.mainloop()


if __name__ == "__main__":
    main()
