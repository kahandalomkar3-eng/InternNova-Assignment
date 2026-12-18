"""
InternNova Artificial Intelligence Internship - Week 2 Assignment
Task 1: NumPy Fundamentals (20 Marks)

Student Name   : Omkar Kahandal
Student ID     : INST26AI095846
Application ID : INV3759
Internship     : Artificial Intelligence
Batch          : 09

What is NumPy?
NumPy (Numerical Python) is the foundational library for scientific computing
and AI/ML in Python. It provides fast, memory-efficient multidimensional arrays
(ndarray) and vectorized mathematical operations.
"""

import numpy as np


def run_task1() -> dict:
    """Demonstrate core NumPy array creation, indexing, math ops, and aggregations."""
    print("=" * 65)
    print("TASK 1: NUMPY FUNDAMENTALS (20 MARKS)")
    print("=" * 65)

    # 1. Creating 1D and 2D NumPy arrays
    print("\n[1.1] Creating 1D and 2D NumPy Arrays")
    print("-" * 65)
    marks_1d = np.array([78, 85, 92, 67, 89])
    # 2D array: 4 students (rows) x 3 subjects [Math, Python, AI] (columns)
    marks_2d = np.array([
        [84, 88, 86],
        [91, 94, 90],
        [62, 65, 60],
        [79, 82, 81],
    ])
    epoch_sequence = np.arange(1, 6)
    baseline_weights = np.zeros((2, 3))

    print(f"  1D Array (marks_1d)       : {marks_1d}")
    print(f"  2D Array (marks_2d):\n{marks_2d}")
    print(f"  np.arange(1, 6)           : {epoch_sequence}")
    print(f"  np.zeros((2, 3)):\n{baseline_weights}")

    # 2. Array shape, dimensions, size, and dtype
    print("\n[1.2] Array Shape and Dimensions")
    print("-" * 65)
    print(f"  marks_1d -> shape: {marks_1d.shape}, ndim: {marks_1d.ndim}, size: {marks_1d.size}, dtype: {marks_1d.dtype}")
    print(f"  marks_2d -> shape: {marks_2d.shape}, ndim: {marks_2d.ndim}, size: {marks_2d.size}, dtype: {marks_2d.dtype}")

    # 3. Array indexing and slicing
    print("\n[1.3] Array Indexing and Slicing")
    print("-" * 65)
    print(f"  First mark (marks_1d[0])          : {marks_1d[0]}")
    print(f"  Last mark  (marks_1d[-1])         : {marks_1d[-1]}")
    print(f"  Slice      (marks_1d[1:4])        : {marks_1d[1:4]}")
    print(f"  Student 2 AI mark (marks_2d[1,2]) : {marks_2d[1, 2]}")
    print(f"  All students Python col [:, 1]    : {marks_2d[:, 1]}")
    print(f"  First 2 students, last 2 cols:\n{marks_2d[:2, 1:]}")

    # 4. Basic mathematical operations (vectorized & broadcasting)
    print("\n[1.4] Basic Mathematical Operations")
    print("-" * 65)
    bonus_marks = marks_1d + 5
    scaled_scores = np.round(marks_1d / 100.0, 2)
    extra_credit = np.array([2, 3, 1, 4, 2])
    adjusted_marks = marks_1d + extra_credit
    squared_diffs = (marks_1d - marks_1d.mean()) ** 2

    print(f"  Original marks_1d          : {marks_1d}")
    print(f"  Add +5 bonus (broadcast)   : {bonus_marks}")
    print(f"  Normalize / 100            : {scaled_scores}")
    print(f"  Element-wise + extra       : {adjusted_marks}")
    print(f"  Squared deviations         : {np.round(squared_diffs, 2)}")

    # 5. Aggregation functions: mean(), max(), min(), sum()
    print("\n[1.5] Aggregations: mean(), max(), min(), sum()")
    print("-" * 65)
    print(f"  1D -> sum: {marks_1d.sum()}, mean: {marks_1d.mean():.2f}, max: {marks_1d.max()}, min: {marks_1d.min()}")
    print(f"  2D Overall -> sum: {marks_2d.sum()}, mean: {marks_2d.mean():.2f}, max: {marks_2d.max()}, min: {marks_2d.min()}")
    print(f"  2D Subject-wise mean (axis=0) [Math, Python, AI] : {np.round(marks_2d.mean(axis=0), 2)}")
    print(f"  2D Student-wise mean (axis=1)                    : {np.round(marks_2d.mean(axis=1), 2)}")

    print("\nTask 1 completed successfully.\n")
    return {
        "marks_1d_mean": float(marks_1d.mean()),
        "marks_2d_shape": marks_2d.shape,
        "marks_2d_mean": float(marks_2d.mean()),
    }


if __name__ == "__main__":
    run_task1()
