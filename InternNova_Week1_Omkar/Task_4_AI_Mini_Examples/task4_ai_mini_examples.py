"""
InternNova Artificial Intelligence Internship - Week 1 Assignment
Task 4: AI-Related Mini Examples (20 Marks)

Student Name   : Omkar Kahandal
Student ID     : INST26AI095846
Application ID : INV3759
Domain         : Artificial Intelligence
Batch          : 09

Topics Covered:
1. Pass/Fail prediction using marks
2. Weather alert system using temperature (Celsius)
3. Voting eligibility checker using age
"""


import sys


def predict_pass_fail(marks: float) -> tuple[str, str]:
    """Rule-based Pass/Fail classifier based on marks (0 to 100)."""
    if marks < 0 or marks > 100:
        raise ValueError("Marks must be between 0 and 100.")
    if marks >= 75:
        return "PASS", "Distinction"
    elif marks >= 60:
        return "PASS", "First Class"
    elif marks >= 40:
        return "PASS", "Second / Pass Class"
    else:
        return "FAIL", "Needs Improvement"


def get_weather_alert(temperature_c: float) -> str:
    """Rule-based weather alert classifier from ambient temperature in Celsius."""
    if temperature_c < 5:
        return "Severe Cold Alert - Wear heavy winter protection."
    elif temperature_c < 15:
        return "Cool Weather Advisory - Light jacket recommended."
    elif temperature_c <= 30:
        return "Normal / Pleasant Weather - Safe outdoor conditions."
    elif temperature_c < 38:
        return "Warm Weather Advisory - Stay hydrated."
    else:
        return "Heatwave Alert - Avoid direct sunlight and drink plenty of water."


def check_voting_eligibility(age: int) -> tuple[bool, str]:
    """Determine voting eligibility based on legal voting age (18+)."""
    if age < 0 or age > 120:
        raise ValueError("Age must be between 0 and 120.")
    if age >= 18:
        return True, "Eligible to Vote"
    years_left = 18 - age
    return False, f"Not Eligible to Vote ({years_left} more year(s) required)"


def _read_number(prompt: str, cast_fn, validator_fn, input_fn=input):
    """Prompt until the user enters a valid number passing validator_fn."""
    while True:
        try:
            raw = input_fn(prompt)
            if input_fn is input and not sys.stdin.isatty():
                print(raw)
            raw = raw.strip()
            value = cast_fn(raw)
            validator_fn(value)
            return value
        except ValueError as exc:
            print(f"  Invalid input ({exc}). Please try again.")
        except EOFError:
            return None


def run_task4(interactive: bool = True) -> None:
    """Execute sample runs and optional interactive checks for Task 4."""
    print("=" * 60)
    print("TASK 4: AI-RELATED MINI EXAMPLES (20 MARKS)")
    print("=" * 60)

    # 1. Pass/Fail prediction examples
    print("\n[4.1] Pass/Fail Prediction Using Marks")
    print("-" * 60)
    for m in [91, 64, 40, 28]:
        status, tier = predict_pass_fail(m)
        print(f"  Marks: {m:5.1f} -> Prediction: {status:<4} | Category: {tier}")

    # 2. Weather alert examples
    print("\n[4.2] Weather Alert Using Temperature")
    print("-" * 60)
    for temp in [2.5, 12.0, 24.5, 34.0, 41.2]:
        alert = get_weather_alert(temp)
        print(f"  Temp: {temp:5.1f} C -> {alert}")

    # 3. Voting eligibility examples
    print("\n[4.3] Voting Eligibility Checker Using Age")
    print("-" * 60)
    for age in [15, 18, 22]:
        _, message = check_voting_eligibility(age)
        print(f"  Age: {age:3d} -> {message}")

    # Interactive test section
    if interactive:
        print("\n[4.4] Interactive AI Mini-Predictor Test")
        print("-" * 60)
        marks = _read_number(
            "  Enter student marks (0-100): ",
            float,
            lambda x: predict_pass_fail(x),
        )
        if marks is not None:
            status, tier = predict_pass_fail(marks)
            print(f"  -> Result: {status} ({tier})")

        temp = _read_number(
            "  Enter current temperature in Celsius: ",
            float,
            lambda x: None if -60 <= x <= 70 else (_ for _ in ()).throw(ValueError("Temp must be -60 to 70 C")),
        )
        if temp is not None:
            print(f"  -> Alert : {get_weather_alert(temp)}")

        age = _read_number(
            "  Enter person's age (0-120): ",
            int,
            lambda x: check_voting_eligibility(x),
        )
        if age is not None:
            _, msg = check_voting_eligibility(age)
            print(f"  -> Status: {msg}")

    print("\nTask 4 completed successfully.\n")


if __name__ == "__main__":
    run_task4(interactive=True)
