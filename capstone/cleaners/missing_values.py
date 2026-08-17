"""
Missing Value Detection and Statistical Imputation Module.
"""

from collections import Counter
import statistics
from typing import Any, List, Optional, Tuple

from ..models import DataType, ImputationStrategy
from .type_inference import is_missing_value


def detect_missing(values: List[Any]) -> List[int]:
    """
    Returns the list of 0-based indices where values are missing.
    """
    return [i for i, v in enumerate(values) if is_missing_value(v)]


def _get_numeric_mean(values: List[Any], data_type: DataType) -> Any:
    numeric_vals = [float(v) for v in values if isinstance(v, (int, float))]
    if not numeric_vals:
        return 0
    avg = statistics.mean(numeric_vals)
    return int(round(avg)) if data_type == DataType.INTEGER else avg


def _get_numeric_median(values: List[Any], data_type: DataType) -> Any:
    numeric_vals = [float(v) for v in values if isinstance(v, (int, float))]
    if not numeric_vals:
        return 0
    med = statistics.median(numeric_vals)
    return int(round(med)) if data_type == DataType.INTEGER else med


def _get_mode(values: List[Any]) -> Any:
    counts = Counter(values)
    most_common = counts.most_common(1)
    return most_common[0][0] if most_common else None


def _get_default_fallback(data_type: DataType, constant_value: Any) -> Any:
    if constant_value is not None:
        return constant_value
    if data_type in (DataType.INTEGER, DataType.FLOAT):
        return 0
    return ""


def calculate_imputation_fill_value(
    values: List[Any],
    strategy: ImputationStrategy,
    data_type: DataType,
    constant_value: Any = None,
) -> Any:
    """
    Computes the replacement value for missing items based on the selected strategy.
    """
    valid_values = [v for v in values if not is_missing_value(v)]

    if not valid_values:
        return _get_default_fallback(data_type, constant_value)

    if strategy == ImputationStrategy.CONSTANT:
        if constant_value is not None:
            return constant_value
        return "Unknown" if data_type == DataType.STRING else 0

    if strategy == ImputationStrategy.MEAN:
        return _get_numeric_mean(valid_values, data_type)

    if strategy == ImputationStrategy.MEDIAN:
        return _get_numeric_median(valid_values, data_type)

    if strategy == ImputationStrategy.MODE:
        return _get_mode(valid_values)

    return None


def impute_column(
    values: List[Any],
    strategy: ImputationStrategy,
    data_type: DataType,
    constant_value: Any = None,
) -> Tuple[List[Any], int]:
    """
    Imputes missing values in a column according to the chosen strategy.

    Returns:
        Tuple[List[Any], int]: (new_column_values, count_of_imputed_items)
    """
    imputed_count = 0
    result = list(values)

    if strategy == ImputationStrategy.FORWARD_FILL:
        last_valid = None
        for i, val in enumerate(result):
            if is_missing_value(val):
                if last_valid is not None:
                    result[i] = last_valid
                    imputed_count += 1
            else:
                last_valid = val
        return result, imputed_count

    fill_val = calculate_imputation_fill_value(values, strategy, data_type, constant_value)

    for i, val in enumerate(result):
        if is_missing_value(val):
            result[i] = fill_val
            imputed_count += 1

    return result, imputed_count
