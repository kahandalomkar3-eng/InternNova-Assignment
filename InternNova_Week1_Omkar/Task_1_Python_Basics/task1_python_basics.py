"""
InternNova Artificial Intelligence Internship - Week 1 Assignment
Task 1: Python Basics (20 Marks)

Student Name   : Omkar Kahandal
Student ID     : INST26AI095846
Application ID : INV3759
Domain         : Artificial Intelligence
Batch          : 09

Topics Covered:
1. Variables and Data Types (int, float, str, bool)
2. Conditional Statements (if, elif, else)
3. Loops (for loop and while loop)
4. Reusable Functions
"""


def demonstrate_variables_and_types() -> None:
    """Demonstrate core Python variables and data types in an AI/ML context."""
    print("\n[1.1] Variables and Data Types")
    print("-" * 50)

    model_name = "DigitClassifier_v1"   # str: text label
    epochs = 10                         # int: whole number
    learning_rate = 0.001               # float: decimal number
    accuracy = 87.5                     # float: percentage metric
    is_trained = True                   # bool: True or False

    variables = [
        ("model_name", model_name),
        ("epochs", epochs),
        ("learning_rate", learning_rate),
        ("accuracy", accuracy),
        ("is_trained", is_trained),
    ]

    for name, value in variables:
        print(f"  {name:<15} = {repr(value):<22} | type: {type(value).__name__}")

    # Simple type conversion example
    epochs_as_text = str(epochs)
    print(f"\n  Type conversion -> str(epochs): {repr(epochs_as_text)} ({type(epochs_as_text).__name__})")


def evaluate_model_accuracy(accuracy: float) -> str:
    """Classify an AI model's accuracy score using if-elif-else statements."""
    if accuracy >= 90.0:
        return "Excellent - Ready for Deployment"
    elif accuracy >= 75.0:
        return "Good Baseline - Consider Hyperparameter Tuning"
    elif accuracy >= 60.0:
        return "Moderate - Needs More Training Data"
    else:
        return "Low Performance - Retrain Model"


def demonstrate_conditionals() -> None:
    """Demonstrate if-else decision making on sample model metrics."""
    print("\n[1.2] Conditional Statements (if-elif-else)")
    print("-" * 50)

    sample_scores = [94.2, 82.0, 65.5, 48.0]
    for score in sample_scores:
        verdict = evaluate_model_accuracy(score)
        print(f"  Accuracy: {score:5.1f}% -> {verdict}")


def simulate_training_for_loop(num_epochs: int, initial_loss: float = 1.0) -> float:
    """Use a for loop to simulate decreasing training loss across epochs."""
    print("\n[1.3] For Loop - Simulated Epoch Training")
    print("-" * 50)

    loss = initial_loss
    for epoch in range(1, num_epochs + 1):
        loss = round(loss * 0.72, 4)
        print(f"  Epoch {epoch}/{num_epochs} | Training Loss: {loss:.4f}")
    return loss


def simulate_convergence_while_loop(start_loss: float = 0.85, target_loss: float = 0.25) -> int:
    """Use a while loop to run optimization steps until loss reaches target_loss."""
    print("\n[1.4] While Loop - Loss Convergence Check")
    print("-" * 50)

    loss = start_loss
    step = 0
    while loss > target_loss and step < 20:
        step += 1
        loss = round(loss - 0.14, 4)
        print(f"  Step {step}: current loss = {max(loss, 0.0):.4f} (target <= {target_loss})")

    print(f"  Converged in {step} steps!")
    return step


def calculate_percentage(obtained_marks: float, total_marks: float) -> float:
    """Calculate percentage score safely using a reusable function."""
    if total_marks <= 0:
        raise ValueError("Total marks must be greater than zero.")
    return round((obtained_marks / total_marks) * 100, 2)


def demonstrate_functions() -> None:
    """Demonstrate calling custom Python functions with arguments and return values."""
    print("\n[1.5] Reusable Functions")
    print("-" * 50)

    obtained = 92
    total = 100
    pct = calculate_percentage(obtained, total)
    status = evaluate_model_accuracy(pct)
    print(f"  Marks Scored : {obtained}/{total}")
    print(f"  Percentage   : {pct}%")
    print(f"  Evaluation   : {status}")


def run_task1() -> None:
    """Execute all demonstrations for Task 1."""
    print("=" * 60)
    print("TASK 1: PYTHON BASICS (20 MARKS)")
    print("=" * 60)
    demonstrate_variables_and_types()
    demonstrate_conditionals()
    simulate_training_for_loop(num_epochs=5, initial_loss=1.20)
    simulate_convergence_while_loop(start_loss=0.85, target_loss=0.25)
    demonstrate_functions()
    print("\nTask 1 completed successfully.\n")


if __name__ == "__main__":
    run_task1()
