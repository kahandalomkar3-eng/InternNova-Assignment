"""
InternNova Artificial Intelligence Internship - Week 2 Assignment
Task 3: Data Cleaning (20 Marks)

Student Name   : Omkar Kahandal
Student ID     : INST26AI095846
Application ID : INV3759
Internship     : Artificial Intelligence
Batch          : 09

Cleaning Workflow:
1. Load `Dataset/student_performance_raw.csv` (kept untouched).
2. Inspect missing values, duplicates, and inappropriate data types (before cleaning).
3. Fix `attendance_pct` string values ('92%' -> 92.0 float).
4. Remove exact duplicate rows.
5. Fill missing numeric values using column medians and recompute `total_marks`.
6. Save cleaned output to `Dataset/student_performance_cleaned.csv` and verify.
"""

import os
import sys
import pandas as pd

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_CSV = os.path.join(PROJECT_ROOT, "Dataset", "student_performance_raw.csv")
CLEANED_CSV = os.path.join(PROJECT_ROOT, "Dataset", "student_performance_cleaned.csv")


def analyze_quality(df: pd.DataFrame) -> dict:
    """Return row count, column count, missing values per column, and duplicate count."""
    missing_by_col = df.isnull().sum()
    return {
        "rows": int(df.shape[0]),
        "cols": int(df.shape[1]),
        "missing_by_col": missing_by_col,
        "total_missing": int(missing_by_col.sum()),
        "duplicates": int(df.duplicated().sum()),
    }


def print_before_cleaning(raw_df: pd.DataFrame) -> dict:
    """Display raw dataset diagnostics before any cleaning steps."""
    before = analyze_quality(raw_df)
    print("=" * 65)
    print("TASK 3: DATA CLEANING - BEFORE CLEANING ANALYSIS")
    print("=" * 65)
    print(f"  Raw Dataset Path  : {RAW_CSV}")
    print(f"  Shape             : {before['rows']} rows x {before['cols']} columns")
    print(f"  Duplicate Rows    : {before['duplicates']}")
    print(f"  Total Missing     : {before['total_missing']}")

    print("\n  Missing Values Per Column:")
    for col, cnt in before["missing_by_col"].items():
        print(f"    {col:<16}: {cnt}")

    print("\n  Raw Data Types (Notice 'attendance_pct' is non-numeric):")
    for col, dtype in raw_df.dtypes.items():
        print(f"    {col:<16}: {dtype}")

    dup_rows = raw_df[raw_df.duplicated(keep="first")]
    print("\n  Identified Duplicate Records:")
    print(dup_rows[["student_id", "name", "attendance_pct", "total_marks"]].to_string(index=True))
    return before


def clean_student_dataframe(raw_df: pd.DataFrame) -> pd.DataFrame:
    """Clean raw student dataframe: fix dtypes, deduplicate, and impute missing values."""
    df = raw_df.copy()

    # Step 1: Fix inappropriate data type in attendance_pct ('92%' -> 92.0)
    df["attendance_pct"] = (
        df["attendance_pct"]
        .astype(str)
        .str.replace("%", "", regex=False)
        .replace({"nan": None, "None": None, "": None})
    )
    df["attendance_pct"] = pd.to_numeric(df["attendance_pct"], errors="coerce")

    # Ensure all score & hour columns are proper numeric types
    numeric_cols = ["study_hours", "math_marks", "python_marks", "ai_marks", "total_marks"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Step 2: Remove exact duplicate records
    df = df.drop_duplicates(keep="first").reset_index(drop=True)

    # Step 3: Fill missing values with column medians (robust against outliers)
    for col in ["study_hours", "attendance_pct", "math_marks", "python_marks", "ai_marks"]:
        if df[col].isnull().any():
            median_val = round(float(df[col].median()), 1)
            df[col] = df[col].fillna(median_val)

    # Step 4: Recompute missing total_marks consistently as the mean of 3 subject scores
    missing_total_mask = df["total_marks"].isnull()
    if missing_total_mask.any():
        df.loc[missing_total_mask, "total_marks"] = (
            df.loc[missing_total_mask, ["math_marks", "python_marks", "ai_marks"]]
            .mean(axis=1)
            .round(1)
        )

    return df


def print_after_cleaning(before: dict, cleaned_df: pd.DataFrame, saved_path: str) -> dict:
    """Display cleaned dataset diagnostics and before/after comparison."""
    after = analyze_quality(cleaned_df)
    print("=" * 65)
    print("TASK 3: DATA CLEANING - AFTER CLEANING ANALYSIS")
    print("=" * 65)
    print(f"  Cleaned CSV Saved : {saved_path}")
    print("\n  Before vs After Summary:")
    print(f"    Row Count       : {before['rows']} -> {after['rows']} (removed {before['rows'] - after['rows']} duplicates)")
    print(f"    Total Missing   : {before['total_missing']} -> {after['total_missing']}")
    print(f"    Duplicate Rows  : {before['duplicates']} -> {after['duplicates']}")

    print("\n  Missing Values Per Column (After):")
    for col, cnt in after["missing_by_col"].items():
        print(f"    {col:<16}: {cnt}")

    print("\n  Cleaned Data Types:")
    for col, dtype in cleaned_df.dtypes.items():
        print(f"    {col:<16}: {dtype}")

    print("\n  Cleaned Dataset Preview (First 8 Rows):")
    print(cleaned_df.head(8).to_string(index=False))
    print("\nTask 3 completed successfully.\n")
    return after


def run_task3(stage: str = "all") -> tuple[dict, dict, pd.DataFrame]:
    """Execute Task 3 data cleaning pipeline (stage: 'before', 'after', or 'all')."""
    raw_df = pd.read_csv(RAW_CSV)
    before_stats = analyze_quality(raw_df)

    if stage in ("all", "before"):
        print_before_cleaning(raw_df)

    cleaned_df = clean_student_dataframe(raw_df)
    cleaned_df.to_csv(CLEANED_CSV, index=False)

    after_stats = analyze_quality(cleaned_df)
    if stage in ("all", "after"):
        print_after_cleaning(before_stats, cleaned_df, CLEANED_CSV)

    return before_stats, after_stats, cleaned_df


if __name__ == "__main__":
    selected_stage = "all"
    if "--stage" in sys.argv:
        idx = sys.argv.index("--stage")
        if idx + 1 < len(sys.argv):
            selected_stage = sys.argv[idx + 1]
    run_task3(stage=selected_stage)
