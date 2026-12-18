"""
InternNova Artificial Intelligence Internship - Week 2 Assignment
Task 5: Mini Project - Student Performance Data Analysis (20 Marks)

Student Name   : Omkar Kahandal
Student ID     : INST26AI095846
Application ID : INV3759
Internship     : Artificial Intelligence
Batch          : 09

Pass Criterion:
A student passes if `total_marks >= 40` (out of 100); otherwise fails (`< 40`).
"""

import os
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_ROOT not in os.sys.path:
    os.sys.path.insert(0, PROJECT_ROOT)

from Task_3_Data_Cleaning.task3_data_cleaning import clean_student_dataframe  # noqa: E402

RAW_CSV = os.path.join(PROJECT_ROOT, "Dataset", "student_performance_raw.csv")
OUTPUT_DIR = os.path.join(PROJECT_ROOT, "Output_Screenshots")
CHARTS_PATH = os.path.join(OUTPUT_DIR, "Task5_Charts.png")
PASS_THRESHOLD = 40.0


def build_project_charts(df: pd.DataFrame, metrics: dict, out_path: str) -> None:
    """Create a 3-panel summary visualization for the student performance project."""
    fig, axes = plt.subplots(1, 3, figsize=(15, 4.8), dpi=150)

    # Panel 1: Pass vs Fail Count
    labels = ["Passed (>= 40)", "Failed (< 40)"]
    counts = [metrics["passed_count"], metrics["failed_count"]]
    bars1 = axes[0].bar(labels, counts, color=["#16A34A", "#DC2626"], width=0.5, edgecolor="#0F172A")
    axes[0].set_title("Pass vs. Fail Student Count", fontsize=11.5, fontweight="bold")
    axes[0].set_ylabel("Number of Students")
    axes[0].set_ylim(0, max(counts) + 5)
    axes[0].grid(axis="y", linestyle="--", alpha=0.4)
    for bar, val in zip(bars1, counts):
        pct = (val / metrics["total_students"]) * 100
        axes[0].text(
            bar.get_x() + bar.get_width() / 2,
            val + 0.5,
            f"{val} ({pct:.1f}%)",
            ha="center",
            fontweight="bold",
            fontsize=9.5,
        )

    # Panel 2: Subject-wise Averages
    subj_names = ["Math", "Python", "AI"]
    subj_avgs = [metrics["math_avg"], metrics["python_avg"], metrics["ai_avg"]]
    bars2 = axes[1].bar(subj_names, subj_avgs, color=["#2563EB", "#0D9488", "#7C3AED"], width=0.5, edgecolor="#0F172A")
    axes[1].set_title("Subject-Wise Average Marks", fontsize=11.5, fontweight="bold")
    axes[1].set_ylabel("Average Marks (out of 100)")
    axes[1].set_ylim(0, 100)
    axes[1].grid(axis="y", linestyle="--", alpha=0.4)
    for bar, val in zip(bars2, subj_avgs):
        axes[1].text(bar.get_x() + bar.get_width() / 2, val + 1.8, f"{val:.1f}", ha="center", fontweight="bold")

    # Panel 3: Attendance vs Total Marks
    passed_df = df[df["result"] == "Pass"]
    failed_df = df[df["result"] == "Fail"]
    axes[2].scatter(passed_df["attendance_pct"], passed_df["total_marks"], color="#16A34A", label="Pass", s=55, alpha=0.85)
    axes[2].scatter(failed_df["attendance_pct"], failed_df["total_marks"], color="#DC2626", label="Fail", s=65, marker="X")
    axes[2].axhline(PASS_THRESHOLD, color="#64748B", linestyle="--", linewidth=1.2, label="Pass Mark (40)")
    axes[2].set_title("Attendance % vs. Total Marks", fontsize=11.5, fontweight="bold")
    axes[2].set_xlabel("Attendance (%)")
    axes[2].set_ylabel("Total Marks")
    axes[2].grid(True, linestyle="--", alpha=0.4)
    axes[2].legend(loc="lower right", fontsize=8.5)

    fig.suptitle("Mini Project: Student Performance Data Analysis Dashboard", fontsize=13.5, fontweight="bold", y=1.02)
    plt.tight_layout()
    plt.savefig(out_path, bbox_inches="tight")
    plt.close(fig)


def generate_conclusion(metrics: dict) -> str:
    """Generate an original 150-200 word conclusion directly from calculated findings."""
    conclusion = (
        f"This mini project analyzed {metrics['total_students']} unique student records from the Week 2 "
        f"student performance dataset after resolving data quality issues. Cleaning the raw file removed "
        f"{metrics['duplicates_removed']} duplicate entries, converted percentage strings in attendance into "
        f"numeric values, and imputed {metrics['missing_fixed']} missing cells using column medians and "
        f"subject-score averages. Applying the pass criterion of {int(PASS_THRESHOLD)} marks out of 100 on "
        f"the total marks column showed that {metrics['passed_count']} students passed and "
        f"{metrics['failed_count']} students failed, producing a class pass rate of {metrics['pass_rate']:.1f}%. "
        f"Across the cleaned cohort, the overall average score was {metrics['avg_marks']:.2f}, with "
        f"{metrics['top_student']} achieving the highest mark of {metrics['max_marks']:.1f} and "
        f"{metrics['low_student']} recording the lowest mark of {metrics['min_marks']:.1f}. Subject-level "
        f"means remained closely aligned across Python ({metrics['python_avg']:.2f}), Mathematics "
        f"({metrics['math_avg']:.2f}), and AI ({metrics['ai_avg']:.2f}). Furthermore, total marks showed strong "
        f"positive correlations with weekly study hours (r = {metrics['corr_hours']:.2f}) and attendance "
        f"percentage (r = {metrics['corr_att']:.2f}), confirming that consistent attendance and study time "
        f"clearly separate passing learners from at-risk students."
    )
    return conclusion


def run_task5() -> dict:
    """Run the complete end-to-end Student Performance Data Analysis mini project."""
    print("=" * 65)
    print("TASK 5: STUDENT PERFORMANCE DATA ANALYSIS MINI PROJECT (20 MARKS)")
    print("=" * 65)

    # 1. Data Handling
    print("\n[5.1] Data Handling & Dataset Inspection")
    print("-" * 65)
    raw_df = pd.read_csv(RAW_CSV)
    print(f"  Raw Dataset Shape     : {raw_df.shape[0]} rows x {raw_df.shape[1]} columns")
    print(f"  Columns               : {list(raw_df.columns)}")
    print("  Key Analysis Columns  : study_hours, attendance_pct, math_marks, python_marks, ai_marks, total_marks")

    # 2. Data Cleaning
    print("\n[5.2] Data Cleaning & Decisions")
    print("-" * 65)
    duplicates_removed = int(raw_df.duplicated().sum())
    missing_before = int(raw_df.isnull().sum().sum())
    df = clean_student_dataframe(raw_df)
    print(f"  1. Stripped '%' from attendance_pct and converted to float64.")
    print(f"  2. Removed {duplicates_removed} duplicate student records -> {len(df)} unique rows.")
    print(f"  3. Imputed {missing_before} missing entries using medians and recomputed total_marks -> {int(df.isnull().sum().sum())} missing.")

    # 3. Data Analysis
    print("\n[5.3] Data Analysis Results (Pass Criterion >= 40 / 100)")
    print("-" * 65)
    df["result"] = df["total_marks"].apply(lambda x: "Pass" if x >= PASS_THRESHOLD else "Fail")

    top_row = df.loc[df["total_marks"].idxmax()]
    low_row = df.loc[df["total_marks"].idxmin()]

    passed_count = int((df["result"] == "Pass").sum())
    failed_count = int((df["result"] == "Fail").sum())
    total_students = int(len(df))

    metrics = {
        "total_students": total_students,
        "duplicates_removed": duplicates_removed,
        "missing_fixed": missing_before,
        "avg_marks": float(df["total_marks"].mean()),
        "max_marks": float(df["total_marks"].max()),
        "min_marks": float(df["total_marks"].min()),
        "top_student": str(top_row["name"]),
        "low_student": str(low_row["name"]),
        "passed_count": passed_count,
        "failed_count": failed_count,
        "pass_rate": (passed_count / total_students) * 100.0,
        "math_avg": float(df["math_marks"].mean()),
        "python_avg": float(df["python_marks"].mean()),
        "ai_avg": float(df["ai_marks"].mean()),
        "corr_hours": float(df["study_hours"].corr(df["total_marks"])),
        "corr_att": float(df["attendance_pct"].corr(df["total_marks"])),
    }

    print(f"  Total Unique Students : {metrics['total_students']}")
    print(f"  Average Total Marks   : {metrics['avg_marks']:.2f}")
    print(f"  Highest Total Marks   : {metrics['max_marks']:.1f} ({metrics['top_student']})")
    print(f"  Lowest Total Marks    : {metrics['min_marks']:.1f} ({metrics['low_student']})")
    print(f"  Students Passed (>=40): {metrics['passed_count']} ({metrics['pass_rate']:.1f}%)")
    print(f"  Students Failed (< 40): {metrics['failed_count']} ({100 - metrics['pass_rate']:.1f}%)")
    print(f"  Subject Means         : Math={metrics['math_avg']:.2f}, Python={metrics['python_avg']:.2f}, AI={metrics['ai_avg']:.2f}")
    print(f"  Correlations w/ Marks : study_hours r={metrics['corr_hours']:.2f}, attendance_pct r={metrics['corr_att']:.2f}")

    # 4. Data Visualization
    print("\n[5.4] Project Visualizations")
    print("-" * 65)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    build_project_charts(df, metrics, CHARTS_PATH)
    print(f"  Saved 3-chart project dashboard -> {CHARTS_PATH}")

    # 5. Conclusion
    conclusion = generate_conclusion(metrics)
    word_count = len(conclusion.split())
    metrics["conclusion"] = conclusion
    metrics["conclusion_words"] = word_count

    print(f"\n[5.5] Conclusion ({word_count} words)")
    print("-" * 65)
    print(f"  {conclusion}")
    print("\nTask 5 completed successfully.\n")
    return metrics


if __name__ == "__main__":
    run_task5()
