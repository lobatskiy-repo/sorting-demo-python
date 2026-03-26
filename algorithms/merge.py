"""Сортування злиттям (Merge Sort)."""

from algorithms.base import SortState


def merge_sort(arr):
    a = arr.copy()
    n = len(a)
    ctx = {"comps": 0, "swaps": 0}
    sorted_set = set()

    def ms(lo, hi):
        if lo >= hi:
            sorted_set.add(lo)
            return

        mid = (lo + hi) // 2
        yield from ms(lo, mid)
        yield from ms(mid + 1, hi)

        left = a[lo:mid + 1]
        right = a[mid + 1:hi + 1]
        i = j = 0
        k = lo
        rng = list(range(lo, hi + 1))

        yield SortState(
            array=a.copy(), merging=rng,
            sorted_indices=list(sorted_set),
            comparisons=ctx["comps"], swaps=ctx["swaps"],
            active_line=5,
            message=f"Зливаємо [{lo}..{mid}] + [{mid+1}..{hi}]"
        )

        while i < len(left) and j < len(right):
            ctx["comps"] += 1
            if left[i] <= right[j]:
                a[k] = left[i]
                i += 1
            else:
                a[k] = right[j]
                j += 1
                ctx["swaps"] += 1
            k += 1
            yield SortState(
                array=a.copy(), merging=rng,
                sorted_indices=list(sorted_set),
                comparisons=ctx["comps"], swaps=ctx["swaps"],
                active_line=5,
                message=f"Злиття елементів [{lo}..{hi}]"
            )

        while i < len(left):
            a[k] = left[i]
            i += 1
            k += 1

        while j < len(right):
            a[k] = right[j]
            j += 1
            k += 1

        for x in range(lo, hi + 1):
            sorted_set.add(x)

    yield from ms(0, n - 1)

    yield SortState(
        array=a.copy(), sorted_indices=list(range(n)),
        comparisons=ctx["comps"], swaps=ctx["swaps"],
        active_line=-1,
        message="✓ Сортування завершено!", done=True
    )
