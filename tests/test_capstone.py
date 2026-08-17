"""
Unit Tests for Capstone: AI-Powered Data Cleaning Assistant.
"""

import io
import unittest

from capstone.cleaners.duplicate_handler import remove_duplicates
from capstone.cleaners.missing_values import impute_column
from capstone.cleaners.outlier_detector import clip_outliers, detect_outliers_iqr, detect_outliers_zscore
from capstone.cleaners.type_inference import coerce_value, infer_column_type
from capstone.models import DataType, ImputationStrategy, OutlierStrategy
from capstone.pipeline import DataCleaningPipeline


class TestDataCleaningAssistant(unittest.TestCase):

    # --- Type Inference Tests ---
    def test_infer_column_type_integer(self):
        values = ["1", "2", "100", "-5", ""]
        self.assertEqual(infer_column_type(values), DataType.INTEGER)

    def test_infer_column_type_float(self):
        values = ["12.5", "100.0", "3.1415", "NA"]
        self.assertEqual(infer_column_type(values), DataType.FLOAT)

    def test_infer_column_type_boolean(self):
        values = ["true", "false", "yes", "no", "TRUE"]
        self.assertEqual(infer_column_type(values), DataType.BOOLEAN)

    def test_infer_column_type_datetime(self):
        values = ["2023-01-15", "2023-05-20", "2023-12-31"]
        self.assertEqual(infer_column_type(values), DataType.DATETIME)

    def test_coerce_value(self):
        val, ok = coerce_value("42", DataType.INTEGER)
        self.assertTrue(ok)
        self.assertEqual(val, 42)

        val, ok = coerce_value("true", DataType.BOOLEAN)
        self.assertTrue(ok)
        self.assertIs(val, True)

        val, ok = coerce_value("NA", DataType.FLOAT)
        self.assertTrue(ok)
        self.assertIsNone(val)

    # --- Missing Value Imputation Tests ---
    def test_impute_column_mean(self):
        values = [10, 20, None, 30]
        imputed, count = impute_column(values, ImputationStrategy.MEAN, DataType.INTEGER)
        self.assertEqual(count, 1)
        self.assertEqual(imputed[2], 20)  # Mean of [10, 20, 30] = 20

    def test_impute_column_median(self):
        values = [10, 20, None, 1000]
        imputed, count = impute_column(values, ImputationStrategy.MEDIAN, DataType.INTEGER)
        self.assertEqual(count, 1)
        self.assertEqual(imputed[2], 20)  # Median of [10, 20, 1000] = 20

    def test_impute_column_mode(self):
        values = ["Downtown", "North Hills", "Downtown", None]
        imputed, count = impute_column(values, ImputationStrategy.MODE, DataType.STRING)
        self.assertEqual(count, 1)
        self.assertEqual(imputed[3], "Downtown")

    # --- Outlier Detection Tests ---
    def test_detect_outliers_iqr(self):
        # Clean cluster around 10-20, with extreme outlier 1000
        values = [10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 1000]
        outlier_indices, lower, upper = detect_outliers_iqr(values)
        self.assertIn(10, outlier_indices)

    def test_clip_outliers(self):
        values = [10, 12, 14, 15, 16, 18, 1000]
        clipped, count, bounds = clip_outliers(values, strategy=OutlierStrategy.IQR, is_integer=True)
        self.assertEqual(count, 1)
        self.assertLess(clipped[-1], 1000)

    # --- Duplicate Removal Tests ---
    def test_remove_duplicates(self):
        rows = [
            {"id": "1", "name": "Alice"},
            {"id": "2", "name": "Bob"},
            {"id": "1", "name": "Alice"},
        ]
        cleaned, removed = remove_duplicates(rows)
        self.assertEqual(removed, 1)
        self.assertEqual(len(cleaned), 2)

    # --- End-to-End Pipeline Execution ---
    def test_pipeline_end_to_end(self):
        csv_sample = """id,city,sqft,price
1,Austin,1200,300000
2,Austin,,320000
3,Dallas,1500,390000
1,Austin,1200,300000
4,Houston,1800,50000000
"""
        pipeline = DataCleaningPipeline()
        headers, rows = pipeline.load_csv(io.StringIO(csv_sample))
        self.assertEqual(len(rows), 5)

        cleaned_rows, report = pipeline.clean(headers, rows)

        # 1 duplicate removed
        self.assertEqual(report.duplicates_removed, 1)
        self.assertEqual(len(cleaned_rows), 4)

        # Missing sqft in row 2 should be imputed
        self.assertIsNotNone(cleaned_rows[1]["sqft"])

        # Extreme outlier price (50,000,000) should be bounded
        self.assertLess(cleaned_rows[3]["price"], 50000000)

        # Markdown report generation
        md = pipeline.generate_markdown_report(report)
        self.assertIn("Data Cleaning & Quality Audit Report", md)


if __name__ == "__main__":
    unittest.main()
