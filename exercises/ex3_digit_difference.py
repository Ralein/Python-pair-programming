"""
Exercise 3: Digit Extremum Difference

Write a function that accepts a number as a parameter. The function should return
a number that's the difference between the largest and smallest numbers that the
digits can form in the number.

Example:
    Input: "213" (or 213)
    Largest: 321, Smallest: 123
    Output: 321 - 123 = 198
"""

from typing import Union


def digit_difference(value: Union[int, str]) -> int:
    """
    Computes the difference between the maximum and minimum numbers that can be
    formed by rearranging the digits of the input number.

    Args:
        value: An integer or string representation of a number.

    Returns:
        int: Difference (Largest permutation - Smallest permutation).

    Raises:
        ValueError: If the input does not contain valid decimal digits.

    Examples:
        >>> digit_difference("213")
        198
        >>> digit_difference(213)
        198
        >>> digit_difference(5)
        0
        >>> digit_difference("9001")
        9099  # 9100 - 0019 (19) = 9081 or 9100 - 19 = 9081 (standard math evaluation)
    """
    # Extract only digit characters from string/int representation
    str_val = str(value).strip()
    digits = [ch for ch in str_val if ch.isdigit()]

    if not digits:
        raise ValueError(f"Input '{value}' does not contain any valid decimal digits.")

    # Largest permutation: digits sorted in descending order
    descending_digits = sorted(digits, reverse=True)
    largest_num = int("".join(descending_digits))

    # Smallest permutation: digits sorted in ascending order
    ascending_digits = sorted(digits)
    smallest_num = int("".join(ascending_digits))

    return largest_num - smallest_num
