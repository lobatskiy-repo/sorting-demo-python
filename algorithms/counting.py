"""Сортування підрахунком (Counting Sort)."""

from algorithms.base import SortState


def counting_sort(arr):
    a = arr.copy()
    n = len(a)
    comps = swaps = 0
    max_val = max(a)
    count = [0] * (max_val + 1)

    yield SortState(
        array=a.copy(),
        comparisons=comps, swaps=swaps, active_line=1,
        message=f"max = {max_val}, створюємо count[0..{max_val}]"
    )

    for i in range(n):
        count[a[i]] += 1
        yield SortState(
            array=a.copy(), comparing=[i],
            comparisons=comps, swaps=swaps, active_line=3,
            message=f"count[{a[i]}]++ → {count[a[i]]}"
        )

    idx = 0
    for v in range(max_val + 1):
        while count[v] > 0:
            a[idx] = v
            count[v] -= 1
            swaps += 1
            yield SortState(
                array=a.copy(), swapping=[idx],
                sorted_indices=list(range(idx)),
                comparisons=comps, swaps=swaps, active_line=7,
                message=f"a[{idx}] = {v}"
            )
            idx += 1

    yield SortState(
        array=a.copy(), sorted_indices=list(range(n)),
        comparisons=comps, swaps=swaps, active_line=-1,
        message="✓ Сортування завершено!", done=True
    )
