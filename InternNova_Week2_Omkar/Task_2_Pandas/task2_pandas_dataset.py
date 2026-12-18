"""
InternNova Artificial Intelligence Internship - Week 2 Assignment
Task 2: Pandas & Dataset Handling (20 Marks)

Student Name   : Omkar Kahandal
Student ID     : INST26AI095846
Application ID : INV3759
Internship     : Artificial Intelligence
Batch          : 09

Dataset Note:
Uses a realistic sample CSV dataset (`Dataset/student_performance.csv`) created
specifically for this internship assignment with 25 student records.
"""

import os
import pandas as pd

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SAMPLE_CSV = os.path.join(PROJECT_ROOT, "Dataset", "student_performance.csv")


def run_task2(csv_path: str = SAMPLE_CSV) -> pd.DataFrame:
    """Demonstrate DataFrame creation, CSV loading, inspection, selection, and filtering."""
    print("=" * 65)
    print("TASK 2: PANDAS & DATASET HANDLING (20 MARKS)")
    print("=" * 65)

    # 1. Creating a DataFrame from a Python dictionary
    print("\n[2.1] Creating a DataFrame from a Dictionary")
    print("-" * 65)
    sample_dict = {
        "module": ["Python Basics", "NumPy", "Pandas", "Matplotlib"],
        "max_marks": [20, 20, 20, 20],
        "completed": [True, True, True, True],
    }
    module_df = pd.DataFrame(sample_dict)
    print(module_df.to_string(index=False))

    # 2. Loading the sample CSV dataset
    print("\n[2.2] Loading CSV Dataset (Sample Dataset)")
    print("-" * 65)
    df = pd.read_csv(csv_path)
    print(f"  Loaded file : {csv_path}")
    print(f"  Shape       : {df.shape[0]} rows x {df.shape[1]} columns")

    # 3. head() and tail()
    print("\n[2.3] First 5 Rows - head()")
    print("-" * 65)
    print(df.head().to_string(index=False))

    print("\n[2.4] Last 5 Rows - tail()")
    print("-" * 65)
    print(df.tail().to_string(index=False))

    # 4. Data types using dtypes
    print("\n[2.5] Column Data Types - dtypes")
    print("-" * 65)
    for col, dtype in df.dtypes.items():
        print(f"  {col:<16}: {dtype}")

    # 5. Summary statistics using describe()
    print("\n[2.6] Statistical Summary - describe()")
    print("-" * 65)
    print(df.describe().round(2).to_string())

    # 6. Selecting specific columns
    print("\n[2.7] Selecting Specific Columns")
    print("-" * 65)
    selected_cols = df[["student_id", "name", "python_marks", "ai_marks", "total_marks"]]
    print(selected_cols.head(6).to_string(index=False))

    # 7. Filtering rows based on meaningful conditions
    print("\n[2.8] Filtering Rows (Top Performers >= 85 and Need Support < 40)")
    print("-" * 65)
    top_students = df[df["total_marks"] >= 85.0][["student_id", "name", "study_hours", "total_marks"]]
    print(f"  High Performers (total_marks >= 85): {len(top_students)} students")
    print(top_students.to_string(index=False))

    need_support = df[df["total_marks"] < 40.0][["student_id", "name", "study_hours", "total_marks"]]
    print(f"\n  Students Below Pass Mark (< 40): {len(need_support)} students")
    print(need_support.to_string(index=False))

    print("\nTask 2 completed successfully.\n")
    return df


if __name__ == "__main__":
    run_task2()
