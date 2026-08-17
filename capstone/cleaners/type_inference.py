"""
Automated Data Type Inference and Type Coercion Module.
"""

from datetime import datetime
import re
from typing import Any, List, Optional, Tuple

from ..models import DataType

DATE_FORMATS = [
    "%Y-%m-%d",
    "%Y-%m-%dT%H:%M:%S",
    "%Y/%m/%d",
    "%d-%m-%Y",
    "%m/%d/%Y",
]

BOOLEAN_TRUE = {"true", "yes", "y", "t"}
BOOLEAN_FALSE = {"false", "no", "n", "f"}
MISSING_REPRESENTATIONS = {"", "na", "n/a", "null", "none", "nan", "nil", "?"}


def is_missing_value(val: Any) -> bool:
    """Checks if a value represents a null/missing cell."""
    if val is None:
        return True
    if isinstance(val, str) and val.strip().lower() in MISSING_REPRESENTATIONS:
        return True
    return False


def test_type(val_str: str) -> DataType:
    """Classifies a single non-empty string into its most specific DataType."""
    normalized = val_str.strip()

    # Boolean test
    if normalized.lower() in (BOOLEAN_TRUE | BOOLEAN_FALSE):
        return DataType.BOOLEAN

    # Integer test
    if re.fullmatch(r"[-+]?\d+", normalized):
        return DataType.INTEGER

    # Float test
    if re.fullmatch(r"[-+]?(\d+\.\d*|\.\d+|\d+)([eE][-+]?\d+)?", normalized):
        return DataType.FLOAT

    # Datetime test
    for fmt in DATE_FORMATS:
        try:
            datetime.strptime(normalized, fmt)
            return DataType.DATETIME
        except ValueError:
            continue

    return DataType.STRING


def infer_column_type(values: List[Any], threshold: float = 0.85) -> DataType:
    """
    Infers the predominant data type of a column using majority voting
    among non-missing values.
    """
    non_null_values = [str(v).strip() for v in values if not is_missing_value(v)]

    if not non_null_values:
        return DataType.STRING

    type_counts = {
        DataType.INTEGER: 0,
        DataType.FLOAT: 0,
        DataType.BOOLEAN: 0,
        DataType.DATETIME: 0,
        DataType.STRING: 0,
    }

    for val in non_null_values:
        t = test_type(val)
        type_counts[t] += 1

    total = len(non_null_values)

    # Hierarchical priority
    if (type_counts[DataType.INTEGER] / total) >= threshold:
        return DataType.INTEGER
    if ((type_counts[DataType.INTEGER] + type_counts[DataType.FLOAT]) / total) >= threshold:
        return DataType.FLOAT
    if (type_counts[DataType.BOOLEAN] / total) >= threshold:
        return DataType.BOOLEAN
    if (type_counts[DataType.DATETIME] / total) >= threshold:
        return DataType.DATETIME

    return DataType.STRING


def _coerce_int(str_val: str) -> Tuple[Optional[int], bool]:
    try:
        f_val = float(str_val)
        if f_val.is_integer():
            return int(f_val), True
        return int(str_val), True
    except (ValueError, TypeError):
        return None, False


def _coerce_float(str_val: str) -> Tuple[Optional[float], bool]:
    try:
        return float(str_val), True
    except (ValueError, TypeError):
        return None, False


def _coerce_bool(str_val: str) -> Tuple[Optional[bool], bool]:
    lower = str_val.lower()
    if lower in BOOLEAN_TRUE:
        return True, True
    if lower in BOOLEAN_FALSE:
        return False, True
    return None, False


def _coerce_datetime(str_val: str) -> Tuple[Optional[datetime], bool]:
    for fmt in DATE_FORMATS:
        try:
            return datetime.strptime(str_val, fmt), True
        except ValueError:
            pass
    return None, False


def coerce_value(val: Any, target_type: DataType) -> Tuple[Optional[Any], bool]:
    """
    Attempts to coerce a single value into the specified target DataType.

    Returns:
        Tuple[Optional[Any], bool]: (coerced_value, success_flag)
    """
    if is_missing_value(val):
        return None, True

    str_val = str(val).strip()

    if target_type == DataType.INTEGER:
        return _coerce_int(str_val)
    if target_type == DataType.FLOAT:
        return _coerce_float(str_val)
    if target_type == DataType.BOOLEAN:
        return _coerce_bool(str_val)
    if target_type == DataType.DATETIME:
        return _coerce_datetime(str_val)
    if target_type == DataType.STRING:
        return str_val, True

    return val, False
