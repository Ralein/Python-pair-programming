"""
Exercise 4: Fibonacci Series (Recursive and Non-Recursive)

Display the Fibonacci series with recursion and without recursion.
Standard sequence: 0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, ...
"""

from functools import lru_cache
from typing import Generator, List


@lru_cache(maxsize=None)
def fibonacci_recursive(n: int) -> int:
    """
    Computes the n-th Fibonacci number (0-indexed) using memoized recursion.

    Time Complexity: O(n) due to memoization (O(2^n) if unmemoized)
    Space Complexity: O(n) call stack and cache

    Args:
        n: Non-negative integer index.

    Returns:
        int: The n-th Fibonacci number.
    """
    if n < 0:
        raise ValueError(f"Fibonacci index must be non-negative, got {n}")
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)


def fibonacci_iterative(n: int) -> int:
    """
    Computes the n-th Fibonacci number using an iterative accumulator.

    Time Complexity: O(n)
    Space Complexity: O(1)

    Args:
        n: Non-negative integer index.

    Returns:
        int: The n-th Fibonacci number.
    """
    if n < 0:
        raise ValueError(f"Fibonacci index must be non-negative, got {n}")
    if n == 0:
        return 0
    if n == 1:
        return 1

    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


def fibonacci_generator(count: int) -> Generator[int, None, None]:
    """
    Yields the first `count` Fibonacci numbers iteratively with O(1) space.
    """
    if count <= 0:
        return

    a, b = 0, 1
    for _ in range(count):
        yield a
        a, b = b, a + b


def fibonacci_series(count: int, recursive: bool = False) -> List[int]:
    """
    Returns the first `count` terms of the Fibonacci sequence.

    Args:
        count: Number of terms to generate.
        recursive: If True, uses the recursive implementation; otherwise iterative.

    Returns:
        List[int]: List containing the Fibonacci series.
    """
    if count <= 0:
        return []

    if recursive:
        return [fibonacci_recursive(i) for i in range(count)]
    else:
        return list(fibonacci_generator(count))
