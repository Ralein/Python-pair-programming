"""
Outlier Detection and Remediation Module (IQR & Z-Score).
"""

import math
import statistics
from typing import Any, List, Optional, Tuple

from ..models import OutlierStrategy
from .type_inference import is_missing_value


def calculate_quantiles(sorted_nums: List[float]) -> Tuple[float, float, float]:
    """Computes Q1 (25th percentile), Q2 (Median), and Q3 (75th percentile)."""
    n = len(sorted_nums)
    if n == 0:
        return 0.0, 0.0, 0.0
    if n == 1:
        return sorted_nums[0], sorted_nums[0], sorted_nums[0]
    if n < 4:
        med = statistics.median(sorted_nums)
        return sorted_nums[0], med, sorted_nums[-1]

    try:
        # Use Python 3.8+ statistics.quantiles with inclusive method
        q1, q2, q3 = statistics.quantiles(sorted_nums, n=4, method="inclusive")
        return q1, q2, q3
    except Exception:
        med = statistics.median(sorted_nums)
        mid = n // 2
        lower_half = sorted_nums[:mid]
        upper_half = sorted_nums[mid:] if n % 2 == 0 else sorted_nums[mid + 1:]
        q1 = statistics.median(lower_half) if lower_half else sorted_nums[0]
        q3 = statistics.median(upper_half) if upper_half else sorted_nums[-1]
        return q1, med, q3


def detect_outliers_iqr(values: List[float], multiplier: float = 1.5) -> Tuple[List[int], float, float]:
    """
    Detects outliers using the Interquartile Range (IQR) rule.

    Returns:
        Tuple[List[int], float, float]: (outlier_indices, lower_bound, upper_bound)
    """
    valid_pairs = [(i, float(v)) for i, v in enumerate(values) if not is_missing_value(v) and isinstance(v, (int, float))]
    if len(valid_pairs) < 4:
        return [], float("-inf"), float("inf")

    sorted_vals = sorted(val for _, val in valid_pairs)
    q1, _, q3 = calculate_quantiles(sorted_vals)
    iqr = q3 - q1

    lower_bound = q1 - (multiplier * iqr)
    upper_bound = q3 + (multiplier * iqr)

    outlier_indices = [i for i, val in valid_pairs if val < lower_bound or val > upper_bound]
    return outlier_indices, lower_bound, upper_bound


def detect_outliers_zscore(values: List[float], threshold: float = 3.0) -> Tuple[List[int], float, float]:
    """
    Detects outliers using the standard Z-Score metric.

    Returns:
        Tuple[List[int], float, float]: (outlier_indices, lower_bound, upper_bound)
    """
    valid_pairs = [(i, float(v)) for i, v in enumerate(values) if not is_missing_value(v) and isinstance(v, (int, float))]
    if len(valid_pairs) < 3:
        return [], float("-inf"), float("inf")

    vals_only = [v for _, v in valid_pairs]
    mean_val = statistics.mean(vals_only)
    stdev_val = statistics.stdev(vals_only)

    if math.isclose(stdev_val, 0.0):
        return [], float("-inf"), float("inf")

    lower_bound = mean_val - (threshold * stdev_val)
    upper_bound = mean_val + (threshold * stdev_val)

    outlier_indices = [i for i, val in valid_pairs if abs((val - mean_val) / stdev_val) > threshold]
    return outlier_indices, lower_bound, upper_bound


def clip_outliers(
    values: List[Any],
    strategy: OutlierStrategy = OutlierStrategy.IQR,
    is_integer: bool = False,
) -> Tuple[List[Any], int, Tuple[float, float]]:
    """
    Clips outlier values (Winsorization) to the upper and lower threshold bounds.

    Returns:
        Tuple[List[Any], int, Tuple[float, float]]: (clipped_values, count_of_clipped, (lower_bound, upper_bound))
    """
    if strategy == OutlierStrategy.IQR:
        outlier_indices, lower_bound, upper_bound = detect_outliers_iqr(values)
    else:
        outlier_indices, lower_bound, upper_bound = detect_outliers_zscore(values)

    result = list(values)
    clipped_count = 0

    for idx in outlier_indices:
        val = result[idx]
        if val < lower_bound:
            result[idx] = int(round(lower_bound)) if is_integer else lower_bound
            clipped_count += 1
        elif val > upper_bound:
            result[idx] = int(round(upper_bound)) if is_integer else upper_bound
            clipped_count += 1

    return result, clipped_count, (lower_bound, upper_bound)
