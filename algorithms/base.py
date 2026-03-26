"""Базовий стан алгоритму сортування."""

from dataclasses import dataclass, field


@dataclass
class SortState:
    """Стан алгоритму на одному кроці візуалізації."""
    array: list
    comparing: list = field(default_factory=list)
    swapping: list = field(default_factory=list)
    sorted_indices: list = field(default_factory=list)
    pivot: int = -1
    merging: list = field(default_factory=list)
    comparisons: int = 0
    swaps: int = 0
    active_line: int = -1
    message: str = ""
    done: bool = False
