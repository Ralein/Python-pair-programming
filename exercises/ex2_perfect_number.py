"""
Exercise 2: Perfect Number Checker

Write a Python function to check whether a number is perfect or not.
A perfect number is a positive integer that is equal to the sum of its
proper positive divisors (excluding the number itself).
Example: 6 -> 1 + 2 + 3 = 6 (Perfect)
         28 -> 1 + 2 + 4 + 7 + 14 = 28 (Perfect)
"""

import math
from typing import List, Set


def get_divisors(n: int) -> List[int]:
    """
    Returns a sorted list of all proper positive divisors of n.

    Time Complexity: O(sqrt(n))
    Space Complexity: O(sqrt(n))
    """
    if n <= 1:
        return []

    divisors: Set[int] = {1}
    limit = int(math.isqrt(n))

    for i in range(2, limit + 1):
        if n % i == 0:
            divisors.add(i)
            divisors.add(n // i)

    return sorted(divisors)


def is_perfect_number(n: int) -> bool:
    """
    Determines whether a given integer is a perfect number in O(sqrt(n)) time.

    Args:
        n: The integer to check.

    Returns:
        bool: True if n is a perfect number, False otherwise.

    Examples:
        >>> is_perfect_number(6)
        True
        >>> is_perfect_number(28)
        True
        >>> is_perfect_number(496)
        True
        >>> is_perfect_number(12)
        False
        >>> is_perfect_number(-6)
        False
    """
    if not isinstance(n, int) or n <= 1:
        return False

    return sum(get_divisors(n)) == n
