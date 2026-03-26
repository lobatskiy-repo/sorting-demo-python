"""Швидке сортування (Quick Sort)."""

from algorithms.base import SortState


def quick_sort(arr):
    a = arr.copy()
    n = len(a)
    ctx = {"comps": 0, "swaps": 0}
    sorted_set = set()

    def qs(lo, hi):
        if lo >= hi:
            if 0 <= lo < n:
                sorted_set.add(lo)
            return

        pivot_val = a[hi]
        i = lo
        yield SortState(
            array=a.copy(), pivot=hi, comparing=[],
            sorted_indices=list(sorted_set),
            comparisons=ctx["comps"], swaps=ctx["swaps"],
            active_line=2,
            message=f"Pivot: a[{hi}] = {pivot_val}"
        )

        for j in range(lo, hi):
            ctx["comps"] += 1
            yield SortState(
                array=a.copy(), pivot=hi, comparing=[j, i],
                sorted_indices=list(sorted_set),
                comparisons=ctx["comps"], swaps=ctx["swaps"],
                active_line=4,
                message=f"a[{j}]={a[j]} {'<' if a[j] < pivot_val else '≥'} pivot={pivot_val}"
            )
            if a[j] < pivot_val:
                if i != j:
                    a[i], a[j] = a[j], a[i]
                    ctx["swaps"] += 1
                    yield SortState(
                        array=a.copy(), pivot=hi, swapping=[i, j],
                        sorted_indices=list(sorted_set),
                        comparisons=ctx["comps"], swaps=ctx["swaps"],
                        active_line=5,
                        message=f"Обмін a[{i}] ↔ a[{j}]"
                    )
                i += 1

        a[i], a[hi] = a[hi], a[i]
        ctx["swaps"] += 1
        sorted_set.add(i)
        yield SortState(
            array=a.copy(), pivot=i, swapping=[i, hi],
            sorted_indices=list(sorted_set),
            comparisons=ctx["comps"], swaps=ctx["swaps"],
            active_line=6,
            message=f"Pivot {pivot_val} → позиція {i}"
        )

        yield from qs(lo, i - 1)
        yield from qs(i + 1, hi)

    yield from qs(0, n - 1)

    yield SortState(
        array=a.copy(), sorted_indices=list(range(n)),
        comparisons=ctx["comps"], swaps=ctx["swaps"],
        active_line=-1,
        message="✓ Сортування завершено!", done=True
    )
