"""
Duplicate Detection and Deduplication Module.
"""

from typing import Any, Dict, List, Optional, Set, Tuple


def remove_duplicates(
    rows: List[Dict[str, Any]],
    subset_keys: Optional[List[str]] = None,
    keep: str = "first",
) -> Tuple[List[Dict[str, Any]], int]:
    """
    Identifies and removes duplicate dictionary records.

    Args:
        rows: List of dictionary records.
        subset_keys: Optional subset of keys to consider for uniqueness.
        keep: 'first' to keep the first occurrence, 'last' for the last.

    Returns:
        Tuple[List[Dict[str, Any]], int]: (deduplicated_rows, count_of_removed_duplicates)
    """
    if not rows:
        return [], 0

    seen_fingerprints: Set[Tuple[Any, ...]] = set()
    cleaned_rows: List[Dict[str, Any]] = []

    target_rows = reversed(rows) if keep == "last" else rows

    for row in target_rows:
        if subset_keys:
            fingerprint = tuple((k, row.get(k)) for k in subset_keys)
        else:
            fingerprint = tuple(sorted((k, repr(v)) for k, v in row.items()))

        if fingerprint not in seen_fingerprints:
            seen_fingerprints.add(fingerprint)
            cleaned_rows.append(row)

    if keep == "last":
        cleaned_rows.reverse()

    removed_count = len(rows) - len(cleaned_rows)
    return cleaned_rows, removed_count
