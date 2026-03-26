"""Бульбашкове сортування (Bubble Sort)."""

from algorithms.base import SortState


def bubble_sort(arr):
    a = arr.copy()
    n = len(a)
    comps = swaps = 0

    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            comps += 1
            yield SortState(
                array=a.copy(), comparing=[j, j + 1],
                sorted_indices=list(range(n - i, n)),
                comparisons=comps, swaps=swaps, active_line=2,
                message=f"Порівнюємо a[{j}]={a[j]} та a[{j+1}]={a[j+1]}"
            )
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swaps += 1
                swapped = True
                yield SortState(
                    array=a.copy(), swapping=[j, j + 1],
                    sorted_indices=list(range(n - i, n)),
                    comparisons=comps, swaps=swaps, active_line=3,
                    message=f"Обмін: {a[j+1]} ↔ {a[j]}"
                )
        if not swapped:
            break

    yield SortState(
        array=a.copy(), sorted_indices=list(range(n)),
        comparisons=comps, swaps=swaps, active_line=-1,
        message="✓ Сортування завершено!", done=True
    )
