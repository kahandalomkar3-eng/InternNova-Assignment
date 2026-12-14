"""
InternNova Artificial Intelligence Internship - Week 1 Assignment
Task 5: Interactive Quiz Bot (20 Marks)

Student Name   : Omkar Kahandal
Student ID     : INST26AI095846
Application ID : INV3759
Domain         : Artificial Intelligence
Batch          : 09

Requirements:
- Exactly 5 AI/ML multiple-choice questions
- 4 options (A, B, C, D) per question
- Accept user answers and validate inputs
- Calculate final score out of 5
- Display correct answers and final result
"""

import sys

VALID_OPTIONS = ("A", "B", "C", "D")

QUIZ_QUESTIONS = [
    {
        "question": "What does 'AI' stand for in computer science?",
        "options": {
            "A": "Automated Integration",
            "B": "Artificial Intelligence",
            "C": "Applied Informatics",
            "D": "Algorithmic Interface",
        },
        "answer": "B",
        "explanation": "AI stands for Artificial Intelligence, the simulation of human intelligence in machines.",
    },
    {
        "question": "Which Python data structure stores data in key-value pairs?",
        "options": {
            "A": "List",
            "B": "Tuple",
            "C": "Dictionary",
            "D": "Set",
        },
        "answer": "C",
        "explanation": "A Python dictionary maps unique keys to corresponding values using curly braces {}.",
    },
    {
        "question": "In Machine Learning, which learning paradigm uses labeled training data?",
        "options": {
            "A": "Unsupervised Learning",
            "B": "Reinforcement Learning",
            "C": "Supervised Learning",
            "D": "Dimensionality Reduction",
        },
        "answer": "C",
        "explanation": "Supervised Learning trains models on input-output pairs where target labels are known.",
    },
    {
        "question": "Which Python keyword is used to define a reusable function?",
        "options": {
            "A": "func",
            "B": "define",
            "C": "function",
            "D": "def",
        },
        "answer": "D",
        "explanation": "Python uses the 'def' keyword followed by the function name and parentheses.",
    },
    {
        "question": "Which metric measures the proportion of correct predictions out of total predictions?",
        "options": {
            "A": "Accuracy",
            "B": "Entropy",
            "C": "Epoch",
            "D": "Gradient",
        },
        "answer": "A",
        "explanation": "Accuracy = (Correct Predictions / Total Predictions).",
    },
]


def get_validated_answer(question_number: int, input_fn=input) -> str | None:
    """Prompt the user until a valid option (A, B, C, or D) is entered."""
    while True:
        try:
            raw = input_fn(f"  Enter your answer for Q{question_number} (A/B/C/D): ")
            if input_fn is input and not sys.stdin.isatty():
                print(raw)
            choice = raw.strip().upper()
        except EOFError:
            return None

        if choice in VALID_OPTIONS:
            return choice
        print(f"  [Invalid Input] '{choice}' is not valid. Please choose A, B, C, or D.")


def evaluate_performance(score: int, total: int) -> str:
    """Return a qualitative feedback message based on quiz score."""
    percentage = (score / total) * 100
    if percentage == 100:
        return "Outstanding! Perfect score in AI/ML foundations."
    elif percentage >= 80:
        return "Great job! Strong grasp of AI/ML basics."
    elif percentage >= 60:
        return "Good effort! Review a few core concepts."
    else:
        return "Keep practicing! Revisit the Week 1 Python & AI fundamentals."


def run_quiz_bot(input_fn=input) -> tuple[int, list[dict]]:
    """Run the 5-question AI/ML MCQ quiz and display the complete score report."""
    print("=" * 60)
    print("TASK 5: INTERACTIVE AI/ML QUIZ BOT (20 MARKS)")
    print("=" * 60)
    print("Instructions: Answer all 5 questions by typing A, B, C, or D.\n")

    score = 0
    review_records = []
    total_questions = len(QUIZ_QUESTIONS)

    for idx, item in enumerate(QUIZ_QUESTIONS, start=1):
        print(f"Q{idx}. {item['question']}")
        for opt_key, opt_text in item["options"].items():
            print(f"    {opt_key}) {opt_text}")

        user_choice = get_validated_answer(idx, input_fn=input_fn)
        if user_choice is None:
            print("  Input stream ended early. Quiz stopped.")
            break

        correct_key = item["answer"]
        is_correct = user_choice == correct_key
        if is_correct:
            score += 1
            print("  Result: Correct!\n")
        else:
            print(f"  Result: Incorrect. Correct answer is {correct_key}) {item['options'][correct_key]}\n")

        review_records.append(
            {
                "number": idx,
                "question": item["question"],
                "user_choice": user_choice,
                "correct_choice": correct_key,
                "correct_text": item["options"][correct_key],
                "is_correct": is_correct,
                "explanation": item["explanation"],
            }
        )

    # Final Result & Correct Answers Summary
    percentage = round((score / total_questions) * 100, 2)
    remark = evaluate_performance(score, total_questions)

    print("=" * 60)
    print("QUIZ FINAL RESULT & ANSWER KEY")
    print("=" * 60)
    print(f"  Final Score : {score} / {total_questions} ({percentage}%)")
    print(f"  Feedback    : {remark}\n")
    print("  Detailed Answer Review:")
    print("  " + "-" * 56)
    for rec in review_records:
        mark = "PASS" if rec["is_correct"] else "MISS"
        print(
            f"  Q{rec['number']} [{mark}] | Your Answer: {rec['user_choice']} | "
            f"Correct: {rec['correct_choice']}) {rec['correct_text']}"
        )
        print(f"       Note: {rec['explanation']}")

    print("\nTask 5 completed successfully.\n")
    return score, review_records


if __name__ == "__main__":
    run_quiz_bot()
