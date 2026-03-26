"""Реєстр алгоритмів сортування."""

from algorithms.bubble import bubble_sort
from algorithms.selection import selection_sort
from algorithms.insertion import insertion_sort
from algorithms.quick import quick_sort
from algorithms.merge import merge_sort
from algorithms.counting import counting_sort

ALGORITHMS = {
    "bubble":    ("Бульбашкове",    bubble_sort),
    "selection": ("Вибором",        selection_sort),
    "insertion": ("Вставками",      insertion_sort),
    "quick":     ("Швидке",         quick_sort),
    "merge":     ("Злиттям",        merge_sort),
    "counting":  ("Підрахунком",    counting_sort),
}

ALGORITHM_ORDER = ["bubble", "selection", "insertion", "quick", "merge", "counting"]
