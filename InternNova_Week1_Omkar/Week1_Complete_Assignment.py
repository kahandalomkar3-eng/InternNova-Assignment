"""
InternNova Artificial Intelligence Internship - Week 1 Complete Assignment
Combined Python Submission (100 Marks)

Student Name   : Omkar Kahandal
Student ID     : INST26AI095846
Application ID : INV3759
Domain         : Artificial Intelligence
Batch          : 09
Duration       : 7 Days
Total Marks    : 100 (5 Tasks x 20 Marks)

Usage:
    python Week1_Complete_Assignment.py           # Runs all 5 tasks interactively
    python Week1_Complete_Assignment.py --demo    # Runs all 5 tasks with automated demo inputs
"""

import os
import sys

# Ensure project root is on sys.path regardless of working directory
PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from Task_1_Python_Basics.task1_python_basics import run_task1
from Task_2_Lists_Dictionaries.task2_lists_dictionaries import run_task2
from Task_3_String_Handling.task3_string_handling import run_task3
from Task_4_AI_Mini_Examples.task4_ai_mini_examples import (
    check_voting_eligibility,
    get_weather_alert,
    predict_pass_fail,
    run_task4,
)
from Task_5_Quiz_Bot.task5_quiz_bot import run_quiz_bot


def print_assignment_banner() -> None:
    """Display official InternNova student and assignment header."""
    print("*" * 68)
    print("INTERNNOVA ARTIFICIAL INTELLIGENCE INTERNSHIP - WEEK 1 ASSIGNMENT")
    print("*" * 68)
    print("Student Name   : Omkar Kahandal")
    print("Student ID     : INST26AI095846")
    print("Application ID : INV3759")
    print("Domain         : Artificial Intelligence | Batch: 09")
    print("Assignment     : Python Foundations for AIML (Total Marks: 100)")
    print("*" * 68 + "\n")


def _make_simulated_input(responses: list[str]):
    """Create a callable replacing input() for non-interactive demo runs."""
    iterator = iter(responses)

    def _sim_input(prompt: str = "") -> str:
        val = next(iterator)
        print(f"{prompt}{val}")
        return val

    return _sim_input


def run_all_tasks(demo_mode: bool = False) -> None:
    """Execute Tasks 1 through 5 sequentially as one unified submission."""
    print_assignment_banner()

    run_task1()
    run_task2()

    if demo_mode:
        run_task3(interactive=False)
        run_task4(interactive=False)
        print("  [Demo Mode] Sample Interactive Validation Check for Task 4:")
        print(f"    Marks 84 -> {predict_pass_fail(84)}")
        print(f"    Temp 39C -> {get_weather_alert(39)}")
        print(f"    Age 17   -> {check_voting_eligibility(17)}\n")

        # Include invalid ('E') and one wrong choice ('A' on Q3) to demonstrate validation & scoring
        demo_quiz_inputs = ["E", "B", "C", "A", "D", "A"]
        run_quiz_bot(input_fn=_make_simulated_input(demo_quiz_inputs))
    else:
        run_task3(interactive=True)
        run_task4(interactive=True)
        run_quiz_bot()

    print("*" * 68)
    print("ALL 5 WEEK 1 TASKS COMPLETED SUCCESSFULLY (100/100 SCOPE COVERED)")
    print("*" * 68)


if __name__ == "__main__":
    is_demo = "--demo" in sys.argv
    run_all_tasks(demo_mode=is_demo)
