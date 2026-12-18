"""
InternNova Artificial Intelligence Internship - Week 2 Complete Assignment
Combined Python Submission (Python for AI & Data Handling)

Student Name   : Omkar Kahandal
Student ID     : INST26AI095846
Application ID : INV3759
Internship     : Artificial Intelligence
Batch          : 09
Duration       : 7 Days
Total Marks    : 100 (5 Tasks x 20 Marks)

Usage:
    python Week2_Complete_Assignment.py
"""

import os
import sys

PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from Task_1_NumPy.task1_numpy_fundamentals import run_task1
from Task_2_Pandas.task2_pandas_dataset import run_task2
from Task_3_Data_Cleaning.task3_data_cleaning import run_task3
from Task_4_Visualization.task4_visualization import run_task4
from Task_5_Student_Performance_Project.task5_student_performance import run_task5


def print_banner() -> None:
    """Display student and assignment metadata banner."""
    print("*" * 70)
    print("INTERNNOVA ARTIFICIAL INTELLIGENCE INTERNSHIP - WEEK 2 ASSIGNMENT")
    print("*" * 70)
    print("Student Name   : Omkar Kahandal")
    print("Student ID     : INST26AI095846")
    print("Application ID : INV3759")
    print("Internship     : Artificial Intelligence | Batch: 09")
    print("Assignment     : Week 2 - Python for AI & Data Handling (100 Marks)")
    print("*" * 70 + "\n")


def run_all_tasks() -> None:
    """Execute all five Week 2 tasks sequentially."""
    print_banner()
    run_task1()
    run_task2()
    run_task3(stage="all")
    run_task4()
    run_task5()
    print("*" * 70)
    print("ALL 5 WEEK 2 TASKS EXECUTED SUCCESSFULLY")
    print("*" * 70)


if __name__ == "__main__":
    run_all_tasks()
