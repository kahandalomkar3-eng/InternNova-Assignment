"""
InternNova Artificial Intelligence Internship - Week 2 Assignment
Task 4: Data Visualization with Matplotlib (20 Marks)

Student Name   : Omkar Kahandal
Student ID     : INST26AI095846
Application ID : INV3759
Internship     : Artificial Intelligence
Batch          : 09

Generates four clean, publication-ready Matplotlib visualizations:
1. Bar Chart    -> Output_Screenshots/Task4_Bar_Chart.png
2. Line Chart   -> Output_Screenshots/Task4_Line_Chart.png
3. Histogram    -> Output_Screenshots/Task4_Histogram.png
4. Scatter Plot -> Output_Screenshots/Task4_Scatter_Plot.png
"""

import os
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATASET_CSV = os.path.join(PROJECT_ROOT, "Dataset", "student_performance.csv")
OUTPUT_DIR = os.path.join(PROJECT_ROOT, "Output_Screenshots")


def create_bar_chart(df: pd.DataFrame, out_path: str) -> None:
    """1. Bar Chart: Compare average marks across Math, Python, and AI."""
    subjects = ["Mathematics", "Python", "Artificial Intelligence"]
    averages = [
        df["math_marks"].mean(),
        df["python_marks"].mean(),
        df["ai_marks"].mean(),
    ]
    colors_list = ["#2563EB", "#0D9488", "#7C3AED"]

    fig, ax = plt.subplots(figsize=(8, 5), dpi=150)
    bars = ax.bar(subjects, averages, color=colors_list, width=0.52, edgecolor="#1E293B")
    ax.set_title("Average Student Marks by Subject", fontsize=13, fontweight="bold", pad=12)
    ax.set_xlabel("Subject", fontsize=11)
    ax.set_ylabel("Average Marks (out of 100)", fontsize=11)
    ax.set_ylim(0, 100)
    ax.grid(axis="y", linestyle="--", alpha=0.45)

    for bar, val in zip(bars, averages):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            val + 1.8,
            f"{val:.2f}",
            ha="center",
            va="bottom",
            fontsize=10,
            fontweight="bold",
        )

    plt.tight_layout()
    plt.savefig(out_path)
    plt.close(fig)


def create_line_chart(df: pd.DataFrame, out_path: str) -> None:
    """2. Line Chart: Subject-wise score trends across the first 10 students."""
    subset = df.head(10)
    fig, ax = plt.subplots(figsize=(9, 5), dpi=150)

    ax.plot(subset["student_id"], subset["math_marks"], marker="o", linewidth=2, label="Math Marks", color="#2563EB")
    ax.plot(subset["student_id"], subset["python_marks"], marker="s", linewidth=2, label="Python Marks", color="#0D9488")
    ax.plot(subset["student_id"], subset["ai_marks"], marker="^", linewidth=2, label="AI Marks", color="#DC2626")

    ax.set_title("Subject Score Comparison Across Students (ST101 - ST110)", fontsize=13, fontweight="bold", pad=12)
    ax.set_xlabel("Student ID", fontsize=11)
    ax.set_ylabel("Marks (out of 100)", fontsize=11)
    ax.set_ylim(20, 105)
    ax.grid(True, linestyle="--", alpha=0.4)
    ax.legend(loc="lower right", frameon=True)

    plt.tight_layout()
    plt.savefig(out_path)
    plt.close(fig)


def create_histogram(df: pd.DataFrame, out_path: str) -> None:
    """3. Histogram: Frequency distribution of total marks with pass & mean markers."""
    fig, ax = plt.subplots(figsize=(8, 5), dpi=150)
    bins = [20, 30, 40, 50, 60, 70, 80, 90, 100]
    ax.hist(df["total_marks"], bins=bins, color="#3B82F6", edgecolor="#0F172A", alpha=0.85)

    mean_val = df["total_marks"].mean()
    ax.axvline(40, color="#DC2626", linestyle="--", linewidth=2, label="Pass Criterion (40)")
    ax.axvline(mean_val, color="#059669", linestyle="-.", linewidth=2, label=f"Class Mean ({mean_val:.2f})")

    ax.set_title("Distribution of Student Total Marks", fontsize=13, fontweight="bold", pad=12)
    ax.set_xlabel("Total Marks Range (out of 100)", fontsize=11)
    ax.set_ylabel("Number of Students", fontsize=11)
    ax.grid(axis="y", linestyle="--", alpha=0.4)
    ax.legend(loc="upper left", frameon=True)

    plt.tight_layout()
    plt.savefig(out_path)
    plt.close(fig)


def create_scatter_plot(df: pd.DataFrame, out_path: str) -> None:
    """4. Scatter Plot: Weekly study hours vs total marks grouped by Pass/Fail."""
    passed = df[df["total_marks"] >= 40]
    failed = df[df["total_marks"] < 40]

    fig, ax = plt.subplots(figsize=(8, 5), dpi=150)
    ax.scatter(
        passed["study_hours"],
        passed["total_marks"],
        color="#16A34A",
        s=75,
        alpha=0.85,
        edgecolors="#0F172A",
        label="Passed (>= 40)",
    )
    ax.scatter(
        failed["study_hours"],
        failed["total_marks"],
        color="#DC2626",
        s=85,
        marker="X",
        edgecolors="#0F172A",
        label="Failed (< 40)",
    )
    ax.axhline(40, color="#64748B", linestyle="--", linewidth=1.3, label="Pass Line (40 Marks)")

    ax.set_title("Weekly Study Hours vs. Total Marks", fontsize=13, fontweight="bold", pad=12)
    ax.set_xlabel("Weekly Study Hours", fontsize=11)
    ax.set_ylabel("Total Marks (out of 100)", fontsize=11)
    ax.grid(True, linestyle="--", alpha=0.4)
    ax.legend(loc="lower right", frameon=True)

    plt.tight_layout()
    plt.savefig(out_path)
    plt.close(fig)


def run_task4() -> list[str]:
    """Generate all four Matplotlib charts and print explanations."""
    print("=" * 65)
    print("TASK 4: DATA VISUALIZATION WITH MATPLOTLIB (20 MARKS)")
    print("=" * 65)

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    df = pd.read_csv(DATASET_CSV)

    chart_paths = [
        os.path.join(OUTPUT_DIR, "Task4_Bar_Chart.png"),
        os.path.join(OUTPUT_DIR, "Task4_Line_Chart.png"),
        os.path.join(OUTPUT_DIR, "Task4_Histogram.png"),
        os.path.join(OUTPUT_DIR, "Task4_Scatter_Plot.png"),
    ]

    create_bar_chart(df, chart_paths[0])
    create_line_chart(df, chart_paths[1])
    create_histogram(df, chart_paths[2])
    create_scatter_plot(df, chart_paths[3])

    explanations = [
        ("Bar Chart", chart_paths[0], "Compares average scores across Math, Python, and AI to reveal subject-level strengths."),
        ("Line Chart", chart_paths[1], "Tracks score consistency across the first 10 students in all three technical subjects."),
        ("Histogram", chart_paths[2], "Displays the score distribution relative to the 40-mark pass line and class mean."),
        ("Scatter Plot", chart_paths[3], "Shows a strong positive relationship between weekly study hours and total marks."),
    ]

    for title, path, desc in explanations:
        print(f"\n  [{title}] Saved -> {path}")
        print(f"    Explanation: {desc}")

    print("\nTask 4 completed successfully.\n")
    return chart_paths


if __name__ == "__main__":
    run_task4()
