"""
AI-Powered / Automated Data Cleaning Pipeline.
"""

import csv
import io
from pathlib import Path
import statistics
import time
from typing import Any, Dict, List, Optional, Tuple, Union

from .cleaners.duplicate_handler import remove_duplicates
from .cleaners.missing_values import impute_column, is_missing_value
from .cleaners.outlier_detector import clip_outliers, detect_outliers_iqr
from .cleaners.type_inference import coerce_value, infer_column_type
from .models import CleaningReport, ColumnProfile, DataType, ImputationStrategy, OutlierStrategy


class DataCleaningPipeline:
    """
    Automated Data Quality Audit and Cleaning Pipeline for Tabular Datasets.
    """

    def __init__(
        self,
        imputation_strategies: Optional[Dict[str, ImputationStrategy]] = None,
        outlier_columns: Optional[List[str]] = None,
        outlier_strategy: OutlierStrategy = OutlierStrategy.IQR,
        dedup_subset: Optional[List[str]] = None,
    ):
        self.imputation_strategies = imputation_strategies or {}
        self.outlier_columns = outlier_columns or []
        self.outlier_strategy = outlier_strategy
        self.dedup_subset = dedup_subset

    @staticmethod
    def load_csv(filepath_or_buffer: Union[str, Path, io.StringIO]) -> Tuple[List[str], List[Dict[str, Any]]]:
        """Reads CSV data and returns (headers, rows_as_dicts)."""
        if isinstance(filepath_or_buffer, (str, Path)):
            with open(filepath_or_buffer, mode="r", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                headers = reader.fieldnames or []
                rows = list(reader)
        else:
            reader = csv.DictReader(filepath_or_buffer)
            headers = reader.fieldnames or []
            rows = list(reader)
        return list(headers), rows

    @staticmethod
    def save_csv(headers: List[str], rows: List[Dict[str, Any]], filepath: Union[str, Path]) -> None:
        """Writes cleaned rows to CSV format."""
        with open(filepath, mode="w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=headers)
            writer.writeheader()
            writer.writerows(rows)

    @staticmethod
    def profile_dataset(headers: List[str], rows: List[Dict[str, Any]]) -> Dict[str, ColumnProfile]:
        """Generates statistical and quality profiles for every column."""
        profiles = {}
        total_rows = len(rows)

        for col in headers:
            raw_values = [r.get(col) for r in rows]
            inferred = infer_column_type(raw_values)
            missing_count = sum(1 for v in raw_values if is_missing_value(v))
            non_null = [v for v in raw_values if not is_missing_value(v)]

            profile = ColumnProfile(
                name=col,
                inferred_type=inferred,
                total_count=total_rows,
                missing_count=missing_count,
                missing_percentage=round((missing_count / total_rows * 100) if total_rows else 0.0, 2),
                unique_count=len({str(v) for v in non_null}),
            )

            # Compute numerical summaries if applicable
            if inferred in (DataType.INTEGER, DataType.FLOAT):
                nums = []
                for v in non_null:
                    try:
                        nums.append(float(v))
                    except (ValueError, TypeError):
                        pass
                if nums:
                    profile.min_val = min(nums)
                    profile.max_val = max(nums)
                    profile.mean_val = round(statistics.mean(nums), 2)
                    profile.median_val = round(statistics.median(nums), 2)
                    outlier_indices, _, _ = detect_outliers_iqr(nums)
                    profile.outliers_detected = len(outlier_indices)

            profiles[col] = profile

        return profiles

    def _determine_imputation_strategy(self, col: str, data_type: DataType) -> ImputationStrategy:
        strategy = self.imputation_strategies.get(col)
        if strategy is not None:
            return strategy
        if data_type in (DataType.INTEGER, DataType.FLOAT):
            return ImputationStrategy.MEDIAN
        if data_type == DataType.BOOLEAN:
            return ImputationStrategy.MODE
        return ImputationStrategy.CONSTANT

    def _impute_and_coerce_columns(
        self,
        headers: List[str],
        working_rows: List[Dict[str, Any]],
        type_map: Dict[str, DataType],
        report: CleaningReport,
    ) -> Dict[str, List[Any]]:
        column_data: Dict[str, List[Any]] = {col: [] for col in headers}
        for row in working_rows:
            for col in headers:
                coerced, _ = coerce_value(row.get(col), type_map[col])
                column_data[col].append(coerced)

        for col in headers:
            data_type = type_map[col]
            strategy = self._determine_imputation_strategy(col, data_type)
            constant_val = "Unknown" if data_type == DataType.STRING else None

            imputed_vals, count = impute_column(
                column_data[col],
                strategy=strategy,
                data_type=data_type,
                constant_value=constant_val,
            )
            column_data[col] = imputed_vals
            if count > 0:
                report.missing_values_imputed[col] = count

        return column_data

    def _remediate_outliers(
        self,
        column_data: Dict[str, List[Any]],
        type_map: Dict[str, DataType],
        report: CleaningReport,
    ) -> None:
        target_outlier_cols = self.outlier_columns or [
            col for col, dt in type_map.items() if dt in (DataType.INTEGER, DataType.FLOAT)
        ]

        for col in target_outlier_cols:
            if col in column_data and type_map[col] in (DataType.INTEGER, DataType.FLOAT):
                clipped_vals, count, _ = clip_outliers(
                    column_data[col],
                    strategy=self.outlier_strategy,
                    is_integer=(type_map[col] == DataType.INTEGER),
                )
                column_data[col] = clipped_vals
                if count > 0:
                    report.outliers_clipped[col] = count

    def clean(self, headers: List[str], rows: List[Dict[str, Any]]) -> Tuple[List[Dict[str, Any]], CleaningReport]:
        """
        Executes the end-to-end data cleaning workflow.
        """
        start_time = time.time()
        report = CleaningReport(
            initial_rows=len(rows),
            initial_profiles=self.profile_dataset(headers, rows),
        )

        # Step 1: Duplicate Detection & Removal
        working_rows, removed_dupes = remove_duplicates(rows, subset_keys=self.dedup_subset)
        report.duplicates_removed = removed_dupes

        # Step 2: Automated Type Inference
        type_map: Dict[str, DataType] = {}
        for col in headers:
            col_values = [r.get(col) for r in working_rows]
            inferred = infer_column_type(col_values)
            type_map[col] = inferred
            report.type_conversions[col] = inferred.value

        # Step 3: Imputation & Type Coercion
        column_data = self._impute_and_coerce_columns(headers, working_rows, type_map, report)

        # Step 4: Outlier Detection and Remediation
        self._remediate_outliers(column_data, type_map, report)

        # Step 5: Reconstruct rows
        cleaned_rows: List[Dict[str, Any]] = []
        num_records = len(working_rows)
        for i in range(num_records):
            row_dict = {col: column_data[col][i] for col in headers}
            cleaned_rows.append(row_dict)

        report.final_rows = len(cleaned_rows)
        report.final_profiles = self.profile_dataset(headers, cleaned_rows)
        report.processing_time_seconds = round(time.time() - start_time, 4)

        return cleaned_rows, report

    @staticmethod
    def _format_column_comparison_row(col: str, initial_p: ColumnProfile, final_p: Optional[ColumnProfile]) -> str:
        missing_before = f"{initial_p.missing_count} ({initial_p.missing_percentage}%)"
        missing_after = f"{final_p.missing_count} ({final_p.missing_percentage}%)" if final_p else "N/A"

        if final_p and final_p.mean_val is not None:
            stats_str = f"Mean: {final_p.mean_val}"
        elif final_p:
            stats_str = f"Unique: {final_p.unique_count}"
        else:
            stats_str = "Unique: 0"

        outliers_str = f"{initial_p.outliers_detected} ➔ 0" if initial_p.outliers_detected else "0"
        return f"| `{col}` | `{initial_p.inferred_type.value}` | `{missing_before}` | `{missing_after}` | `{stats_str}` | `{outliers_str}` |"

    @staticmethod
    def generate_markdown_report(report: CleaningReport) -> str:
        """Formats the CleaningReport into a detailed, presentation-ready markdown audit."""
        lines = [
            "# 📊 Data Cleaning & Quality Audit Report",
            "",
            "## Summary Metrics",
            f"- **Initial Rows:** `{report.initial_rows}`",
            f"- **Final Cleaned Rows:** `{report.final_rows}`",
            f"- **Duplicate Rows Removed:** `{report.duplicates_removed}`",
            f"- **Execution Time:** `{report.processing_time_seconds * 1000:.2f} ms`",
            "",
            "## 🛠 Actions Taken",
            "### Type Inference & Coercions",
        ]

        for col, dtype in report.type_conversions.items():
            lines.append(f"- Column **`{col}`** ➔ Inferred as `{dtype.upper()}`")

        lines.append("")
        lines.append("### Missing Values Imputed")
        if report.missing_values_imputed:
            for col, count in report.missing_values_imputed.items():
                lines.append(f"- Column **`{col}`**: `{count}` missing cells imputed")
        else:
            lines.append("- *No missing values detected.*")

        lines.append("")
        lines.append("### Outlier Remediation (Winsorized)")
        if report.outliers_clipped:
            for col, count in report.outliers_clipped.items():
                lines.append(f"- Column **`{col}`**: `{count}` anomalous values bounded")
        else:
            lines.append("- *No numerical outliers required bounding.*")

        lines.append("")
        lines.append("## 📈 Column Profile Comparison")
        lines.append("| Column | Inferred Type | Missing Before | Missing After | Mean / Summary | Outliers |")
        lines.append("|---|---|---|---|---|---|")

        for col, initial_p in report.initial_profiles.items():
            final_p = report.final_profiles.get(col)
            lines.append(DataCleaningPipeline._format_column_comparison_row(col, initial_p, final_p))

        return "\n".join(lines)
