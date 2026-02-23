"""
Simple test script for data_mapping.map_data.

This script checks that:
- Matching works correctly
- Duplicates are removed
- Output row count equals the expected number
"""

import os
import tempfile

import pandas as pd

from data_mapping import map_data


def _create_test_files(raw_rows, reference_rows):
    """
    Helper to create temporary raw CSV and reference Excel files.

    Returns:
        raw_path, reference_path, output_path, temp_dir
    """
    temp_dir = tempfile.TemporaryDirectory()

    raw_path = os.path.join(temp_dir.name, "raw_data.csv")
    reference_path = os.path.join(temp_dir.name, "reference_data.xlsx")
    output_path = os.path.join(temp_dir.name, "mapped_output.csv")

    raw_df = pd.DataFrame(raw_rows)
    reference_df = pd.DataFrame(reference_rows)

    raw_df.to_csv(raw_path, index=False)
    reference_df.to_excel(reference_path, index=False)

    return raw_path, reference_path, output_path, temp_dir


def test_matching_works_correctly():
    """
    Ensure only lookup keys present in raw data are included in the output.
    """
    raw_rows = {
        "lookup_key": ["KEY1", "KEY2", "MISSING"],
        "other_col": ["a", "b", "c"],
    }

    reference_rows = {
        "lookup_key": ["KEY1", "KEY2", "EXTRA"],
        "value": [10, 20, 30],
    }

    raw_path, reference_path, output_path, temp_dir = _create_test_files(
        raw_rows, reference_rows
    )

    try:
        result_df = map_data(raw_path, reference_path, output_path)

        result_keys = set(result_df["lookup_key"].tolist())

        # Only matching keys from raw data should be included
        assert result_keys == {"KEY1", "KEY2"}, (
            f"Expected matching keys {{'KEY1', 'KEY2'}}, got {result_keys}"
        )
    finally:
        temp_dir.cleanup()


def test_duplicates_are_removed():
    """
    Ensure duplicate lookup keys in the reference data are de-duplicated in output.
    """
    raw_rows = {
        "lookup_key": ["DUP"],
    }

    reference_rows = {
        "lookup_key": ["DUP", "DUP"],
        "value": ["first", "second"],
    }

    raw_path, reference_path, output_path, temp_dir = _create_test_files(
        raw_rows, reference_rows
    )

    try:
        result_df = map_data(raw_path, reference_path, output_path)

        # Only one row should remain for the duplicated key
        assert len(result_df) == 1, f"Expected 1 row, got {len(result_df)}"

        # The first occurrence should be kept, matching the script's behavior
        value = result_df.iloc[0]["value"]
        assert value == "first", f"Expected value 'first', got '{value}'"
    finally:
        temp_dir.cleanup()


def test_output_row_count_equals_expected():
    """
    Ensure the number of rows in the output equals the number of unique matching keys.
    """
    raw_rows = {
        "lookup_key": ["K1", "K2", "K2", "K3"],  # K2 appears twice
    }

    reference_rows = {
        "lookup_key": ["K1", "K2", "K3", "EXTRA"],
        "value": [1, 2, 3, 4],
    }

    raw_path, reference_path, output_path, temp_dir = _create_test_files(
        raw_rows, reference_rows
    )

    try:
        result_df = map_data(raw_path, reference_path, output_path)

        # Unique matching keys are K1, K2, K3 -> expect 3 rows
        expected_count = 3
        actual_count = len(result_df)

        assert actual_count == expected_count, (
            f"Expected {expected_count} rows, got {actual_count}"
        )
    finally:
        temp_dir.cleanup()


def run_all_tests():
    """
    Run all tests in this module.
    """
    print("Running tests for data_mapping.map_data...\n")

    test_matching_works_correctly()
    print("✓ test_matching_works_correctly passed")

    test_duplicates_are_removed()
    print("✓ test_duplicates_are_removed passed")

    test_output_row_count_equals_expected()
    print("✓ test_output_row_count_equals_expected passed")

    print("\nAll tests passed!")


if __name__ == "__main__":
    run_all_tests()

