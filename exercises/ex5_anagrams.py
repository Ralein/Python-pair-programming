"""
Exercise 5: Anagram Definition and Detection

What is an anagram and find if the two given strings are anagrams of each other.
"""

from collections import Counter
import re
from typing import Dict


def explain_anagram() -> str:
    """
    Returns a comprehensive conceptual and technical explanation of anagrams.
    """
    return (
        "ANAGRAM DEFINITION:\n"
        "An anagram is a word or phrase formed by rearranging the letters of a different\n"
        "word or phrase, typically using all the original letters exactly once.\n\n"
        "Key Properties:\n"
        "1. Character Counts: Both strings must contain the identical frequency of each character.\n"
        "2. Normalization: Typically, anagram checks are case-insensitive and ignore spaces/punctuation.\n"
        "3. Algorithmic Approaches:\n"
        "   - Frequency Map / Hash Table (Optimal: O(N) time, O(K) space where K is alphabet size).\n"
        "   - Character Sorting (O(N log N) time, O(N) space).\n"
        "   - Prime Product Hash (O(N) time, but subject to integer overflow in strict fixed-width types).\n"
    )


def clean_string(text: str, ignore_spaces_and_punct: bool = True) -> str:
    """
    Normalizes a string for anagram comparison (lowercase, stripping punctuation if requested).
    """
    cleaned = text.lower()
    if ignore_spaces_and_punct:
        cleaned = re.sub(r"[^a-z0-9]", "", cleaned)
    return cleaned


def is_anagram(str1: str, str2: str, strict: bool = False) -> bool:
    """
    Determines if two strings are anagrams using an optimal O(N) frequency map.

    Args:
        str1: The first string.
        str2: The second string.
        strict: If True, whitespace and special characters are considered.
                If False (standard), only alphanumeric characters are compared (case-insensitive).

    Returns:
        bool: True if the strings are anagrams, False otherwise.

    Examples:
        >>> is_anagram("listen", "silent")
        True
        >>> is_anagram("Astronomer", "Moon starer")
        True
        >>> is_anagram("apple", "pale")
        False
    """
    s1 = clean_string(str1, ignore_spaces_and_punct=not strict)
    s2 = clean_string(str2, ignore_spaces_and_punct=not strict)

    if len(s1) != len(s2):
        return False

    return Counter(s1) == Counter(s2)
