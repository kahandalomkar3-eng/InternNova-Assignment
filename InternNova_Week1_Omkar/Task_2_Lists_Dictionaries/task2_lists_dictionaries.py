"""
InternNova Artificial Intelligence Internship - Week 1 Assignment
Task 2: Lists and Dictionaries (20 Marks)

Student Name   : Omkar Kahandal
Student ID     : INST26AI095846
Application ID : INV3759
Domain         : Artificial Intelligence
Batch          : 09

Topics Covered:
1. Storing student marks in a Python list
2. Calculating average, total, minimum, and maximum marks
3. Storing student details in a Python dictionary
4. Retrieving and updating dictionary values
5. Explaining List vs Dictionary clearly
"""


def calculate_average(marks: list[float]) -> float:
    """Return the arithmetic mean of a list of numeric marks."""
    if not marks:
        return 0.0
    return round(sum(marks) / len(marks), 2)


def analyze_marks(marks: list[float]) -> dict[str, float]:
    """Compute summary statistics from a list of student marks."""
    return {
        "count": len(marks),
        "total": sum(marks),
        "average": calculate_average(marks),
        "highest": max(marks) if marks else 0,
        "lowest": min(marks) if marks else 0,
    }


def explain_list_vs_dictionary() -> None:
    """Print a beginner-friendly comparison between Python lists and dictionaries."""
    print("\n[2.4] Comparison: List vs Dictionary")
    print("-" * 60)
    comparison_rows = [
        ("Syntax", "[item1, item2]", "{key1: val1, key2: val2}"),
        ("Access Method", "Integer index (marks[0])", "Key lookup (student['name'])"),
        ("Ordering", "Ordered by position", "Insertion-ordered (Python 3.7+)"),
        ("Duplicates", "Duplicate values allowed", "Keys must be unique"),
        ("Lookup Speed", "O(n) search by value", "O(1) average lookup by key"),
        ("AI/ML Use Case", "Feature vectors, epoch losses", "Student records, model configs"),
    ]
    print(f"  {'Feature':<15} | {'List':<30} | {'Dictionary'}")
    print("  " + "-" * 76)
    for feature, list_desc, dict_desc in comparison_rows:
        print(f"  {feature:<15} | {list_desc:<30} | {dict_desc}")


def run_task2() -> None:
    """Execute all demonstrations for Task 2."""
    print("=" * 60)
    print("TASK 2: LISTS AND DICTIONARIES (20 MARKS)")
    print("=" * 60)

    # 1. Store student marks in a list
    print("\n[2.1] Student Marks List & Average Calculation")
    print("-" * 60)
    student_marks = [85, 90, 78, 92, 88]
    print(f"  Initial Marks List : {student_marks}")

    # Append a new assessment mark
    student_marks.append(95)
    print(f"  After appending 95 : {student_marks}")

    stats = analyze_marks(student_marks)
    print(f"  Total Subjects     : {stats['count']}")
    print(f"  Total Marks        : {stats['total']}")
    print(f"  Average Marks      : {stats['average']}")
    print(f"  Highest Mark       : {stats['highest']}")
    print(f"  Lowest Mark        : {stats['lowest']}")

    # 2. Store student details in a dictionary
    print("\n[2.2] Student Details Dictionary")
    print("-" * 60)
    student_details = {
        "name": "Omkar Kahandal",
        "student_id": "INST26AI095846",
        "application_id": "INV3759",
        "domain": "Artificial Intelligence",
        "batch": "09",
        "marks": student_marks,
        "average_marks": stats["average"],
        "status": "In Progress",
    }

    for key, value in student_details.items():
        print(f"  {key:<16}: {value}")

    # 3. Retrieve and update dictionary values
    print("\n[2.3] Retrieving and Updating Dictionary Values")
    print("-" * 60)
    print(f"  Direct access student_details['name'] : {student_details['name']}")
    print(f"  Safe .get('mentor', 'AI Mentor Team') : {student_details.get('mentor', 'AI Mentor Team')}")

    # Update existing key and add a new key
    student_details["status"] = "Week 1 Completed"
    student_details["assignment_score_target"] = 100
    print(f"  Updated 'status'                      : {student_details['status']}")
    print(f"  Added 'assignment_score_target'       : {student_details['assignment_score_target']}")

    # 4. Explain List vs Dictionary
    explain_list_vs_dictionary()
    print("\nTask 2 completed successfully.\n")


if __name__ == "__main__":
    run_task2()
