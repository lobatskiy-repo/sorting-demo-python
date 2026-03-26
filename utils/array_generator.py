"""Генерація масивів різних типів."""

import random

ARRAY_TYPES = {
    "random":     "Випадковий",
    "nearly":     "Майже відсортований",
    "reversed":   "Зворотний",
    "few_unique": "Мало унікальних",
}


def generate_array(size, array_type="random"):
    """Генерує масив заданого типу та розміру."""
    if array_type == "random":
        return [random.randint(5, 99) for _ in range(size)]

    elif array_type == "nearly":
        arr = list(range(5, 5 + size))
        swaps = max(1, size // 8)
        for _ in range(swaps):
            i = random.randint(0, size - 1)
            j = random.randint(0, size - 1)
            arr[i], arr[j] = arr[j], arr[i]
        return arr

    elif array_type == "reversed":
        return list(range(size + 4, 4, -1))

    elif array_type == "few_unique":
        values = [10, 25, 50, 75, 95]
        return [random.choice(values) for _ in range(size)]

    return [random.randint(5, 99) for _ in range(size)]
