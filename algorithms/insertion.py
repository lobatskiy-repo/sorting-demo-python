"""Сортування вставками (Insertion Sort)."""

from algorithms.base import SortState


def insertion_sort(arr):
    a = arr.copy()
    n = len(a)
    comps = swaps = 0

    for i in range(1, n):
        key = a[i]
        j = i - 1
        yield SortState(
            array=a.copy(), comparing=[i],
            sorted_indices=list(range(i)),
            comparisons=comps, swaps=swaps, active_line=1,
            message=f"key = a[{i}] = {key}"
        )

        while j >= 0 and a[j] > key:
            comps += 1
            a[j + 1] = a[j]
            swaps += 1
            yield SortState(
                array=a.copy(), swapping=[j, j + 1],
                sorted_indices=list(range(i)),
                comparisons=comps, swaps=swaps, active_line=4,
                message=f"Зсув a[{j}]={a[j]} → a[{j+1}]"
            )
            j -= 1

        if j >= 0:
            comps += 1
        a[j + 1] = key
        yield SortState(
            array=a.copy(), comparing=[j + 1],
            sorted_indices=list(range(i + 1)),
            comparisons=comps, swaps=swaps, active_line=5,
            message=f"{key} → позиція {j+1}"
        )

    yield SortState(
        array=a.copy(), sorted_indices=list(range(n)),
        comparisons=comps, swaps=swaps, active_line=-1,
        message="✓ Сортування завершено!", done=True
    )
