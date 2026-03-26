"""Сортування вибором (Selection Sort)."""

from algorithms.base import SortState


def selection_sort(arr):
    a = arr.copy()
    n = len(a)
    comps = swaps = 0

    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            comps += 1
            yield SortState(
                array=a.copy(), comparing=[min_idx, j],
                sorted_indices=list(range(i)),
                comparisons=comps, swaps=swaps, active_line=3,
                message=f"Шукаємо мінімум: a[{min_idx}]={a[min_idx]} vs a[{j}]={a[j]}"
            )
            if a[j] < a[min_idx]:
                min_idx = j

        if min_idx != i:
            a[i], a[min_idx] = a[min_idx], a[i]
            swaps += 1
            yield SortState(
                array=a.copy(), swapping=[i, min_idx],
                sorted_indices=list(range(i)),
                comparisons=comps, swaps=swaps, active_line=5,
                message=f"Мінімум {a[i]} → позиція {i}"
            )

    yield SortState(
        array=a.copy(), sorted_indices=list(range(n)),
        comparisons=comps, swaps=swaps, active_line=-1,
        message="✓ Сортування завершено!", done=True
    )
