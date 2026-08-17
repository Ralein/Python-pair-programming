"""
Exercise 1: Unique Elements Extractor

Write a Python function that takes a list and returns a new list
with unique elements of the first list.
"""

from typing import Any, Iterable, List, TypeVar

T = TypeVar("T")


def unique_elements(items: Iterable[T]) -> List[T]:
    """
    Returns a new list containing only the unique elements of the input iterable
    while strictly preserving the original insertion order.

    Time Complexity:
        - O(N) for hashable elements (using dict/set tracking)
        - O(N^2) fallback for unhashable items (e.g., dicts, nested lists)
    Space Complexity:
        - O(N) auxiliary memory

    Args:
        items: An iterable collection of elements (e.g., list, tuple).

    Returns:
        List[T]: A new list containing distinct elements in their first-encountered order.

    Examples:
        >>> unique_elements([1, 2, 2, 3, 4, 3, 1])
        [1, 2, 3, 4]
        >>> unique_elements(['apple', 'banana', 'apple', 'cherry'])
        ['apple', 'banana', 'cherry']
        >>> unique_elements([{'id': 1}, {'id': 2}, {'id': 1}])
        [{'id': 1}, {'id': 2}]
    """
    seen_hashable = set()
    seen_unhashable: List[Any] = []
    result: List[T] = []

    for item in items:
        try:
            # Fast-path for hashable types (integers, strings, tuples, etc.)
            if item not in seen_hashable:
                seen_hashable.add(item)
                result.append(item)
        except TypeError:
            # Fallback path for unhashable objects (e.g., mutable dicts/lists)
            if item not in seen_unhashable:
                seen_unhashable.append(item)
                result.append(item)

    return result
