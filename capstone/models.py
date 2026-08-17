"""
Capstone: Data Cleaning Assistant Data Models & Schemas
"""

from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Dict, List, Optional


class DataType(str, Enum):
    INTEGER = "integer"
    FLOAT = "float"
    BOOLEAN = "boolean"
    DATETIME = "datetime"
    STRING = "string"
    UNKNOWN = "unknown"


class ImputationStrategy(str, Enum):
    MEAN = "mean"
    MEDIAN = "median"
    MODE = "mode"
    CONSTANT = "constant"
    FORWARD_FILL = "forward_fill"
    DROP = "drop"


class OutlierStrategy(str, Enum):
    IQR = "iqr"
    Z_SCORE = "z_score"


@dataclass
class ColumnProfile:
    name: str
    inferred_type: DataType
    total_count: int = 0
    missing_count: int = 0
    missing_percentage: float = 0.0
    unique_count: int = 0
    min_val: Optional[Any] = None
    max_val: Optional[Any] = None
    mean_val: Optional[float] = None
    median_val: Optional[float] = None
    mode_val: Optional[Any] = None
    outliers_detected: int = 0


@dataclass
class CleaningReport:
    initial_rows: int = 0
    final_rows: int = 0
    duplicates_removed: int = 0
    missing_values_imputed: Dict[str, int] = field(default_factory=dict)
    outliers_clipped: Dict[str, int] = field(default_factory=dict)
    type_conversions: Dict[str, str] = field(default_factory=dict)
    initial_profiles: Dict[str, ColumnProfile] = field(default_factory=dict)
    final_profiles: Dict[str, ColumnProfile] = field(default_factory=dict)
    processing_time_seconds: float = 0.0
