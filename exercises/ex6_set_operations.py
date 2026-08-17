"""
Exercise 6: Set Operations (Unique elements from both sets)

Python program to return a new set with unique items from both sets
by removing duplicates.
"""

from typing import Any, Set, Tuple


def combine_sets_unique(set_a: Set[Any], set_b: Set[Any]) -> Set[Any]:
    """
    Returns the set union (A ∪ B) containing all unique items present in either set,
    guaranteeing no duplicate entries.

    Time Complexity: O(len(A) + len(B))
    Space Complexity: O(len(A) + len(B))

    Args:
        set_a: First set.
        set_b: Second set.

    Returns:
        Set[Any]: A new set with distinct items from both sets.

    Examples:
        >>> combine_sets_unique({1, 2, 3}, {3, 4, 5})
        {1, 2, 3, 4, 5}
    """
    return set_a.union(set_b)


def symmetric_difference_unique(set_a: Set[Any], set_b: Set[Any]) -> Set[Any]:
    """
    Returns the symmetric difference (A △ B), which consists of items that are in
    either set_a or set_b, but NOT in both (i.e. elements unique to each set).

    Time Complexity: O(len(A) + len(B))
    Space Complexity: O(len(A) + len(B))

    Examples:
        >>> symmetric_difference_unique({1, 2, 3}, {3, 4, 5})
        {1, 2, 4, 5}
    """
    return set_a.symmetric_difference(set_b)


def analyze_set_relationship(set_a: Set[Any], set_b: Set[Any]) -> dict:
    """
    Returns a comprehensive summary of set operations between two sets.
    """
    return {
        "union": combine_sets_unique(set_a, set_b),
        "intersection": set_a.intersection(set_b),
        "symmetric_difference": symmetric_difference_unique(set_a, set_b),
        "difference_a_minus_b": set_a.difference(set_b),
        "difference_b_minus_a": set_b.difference(set_a),
    }
