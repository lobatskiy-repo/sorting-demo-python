"""Тести коректності алгоритмів сортування."""

import sys
import os
import random

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from algorithms.bubble import bubble_sort
from algorithms.selection import selection_sort
from algorithms.insertion import insertion_sort
from algorithms.quick import quick_sort
from algorithms.merge import merge_sort
from algorithms.counting import counting_sort


def run_sort_to_completion(sort_fn, arr):
    """Запускає генератор до кінця, повертає фінальний стан."""
    state = None
    for state in sort_fn(arr):
        pass
    return state


def test_sort_function(name, sort_fn):
    """Тестує алгоритм на різних вхідних даних."""
    test_cases = [
        ("Порожній (1 елемент)", [42]),
        ("Вже відсортований", [1, 2, 3, 4, 5]),
        ("Зворотний", [5, 4, 3, 2, 1]),
        ("Однакові", [7, 7, 7, 7]),
        ("Два елементи", [2, 1]),
        ("Випадковий (10)", [random.randint(1, 100) for _ in range(10)]),
        ("Випадковий (30)", [random.randint(1, 100) for _ in range(30)]),
        ("Мало унікальних", [3, 1, 4, 1, 5, 9, 2, 6, 5, 3]),
        ("Великий (50)", [random.randint(5, 99) for _ in range(50)]),
    ]

    passed = 0
    failed = 0

    for case_name, arr in test_cases:
        expected = sorted(arr)
        state = run_sort_to_completion(sort_fn, arr)

        if state is None:
            print(f"  ✗ {case_name}: генератор не повернув жодного стану")
            failed += 1
            continue

        if state.array == expected and state.done:
            passed += 1
        else:
            print(f"  ✗ {case_name}:")
            print(f"    Вхід:     {arr}")
            print(f"    Очікувано: {expected}")
            print(f"    Отримано:  {state.array}")
            print(f"    done={state.done}")
            failed += 1

    status = "✓" if failed == 0 else "✗"
    print(f"{status} {name}: {passed}/{passed + failed} тестів пройдено")
    if failed == 0:
        # Додаткова інформація
        arr = [random.randint(5, 99) for _ in range(30)]
        state = run_sort_to_completion(sort_fn, arr)
        print(f"    (n=30: {state.comparisons} порівнянь, {state.swaps} обмінів)")

    return failed == 0


def main():
    print("=" * 55)
    print("  ТЕСТИ АЛГОРИТМІВ СОРТУВАННЯ")
    print("=" * 55)
    print()

    algorithms = [
        ("Bubble Sort    ", bubble_sort),
        ("Selection Sort ", selection_sort),
        ("Insertion Sort ", insertion_sort),
        ("Quick Sort     ", quick_sort),
        ("Merge Sort     ", merge_sort),
        ("Counting Sort  ", counting_sort),
    ]

    all_passed = True
    for name, fn in algorithms:
        if not test_sort_function(name, fn):
            all_passed = False

    print()
    if all_passed:
        print("═" * 55)
        print("  ✓ ВСІ ТЕСТИ ПРОЙДЕНО УСПІШНО!")
        print("═" * 55)
    else:
        print("═" * 55)
        print("  ✗ ДЕЯКІ ТЕСТИ НЕ ПРОЙДЕНО")
        print("═" * 55)
        sys.exit(1)


if __name__ == "__main__":
    main()
