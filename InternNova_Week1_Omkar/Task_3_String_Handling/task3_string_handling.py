"""
InternNova Artificial Intelligence Internship - Week 1 Assignment
Task 3: String Handling (20 Marks)

Student Name   : Omkar Kahandal
Student ID     : INST26AI095846
Application ID : INV3759
Domain         : Artificial Intelligence
Batch          : 09

Topics Covered:
1. Counting vowels in a string
2. Checking whether a string is a palindrome
3. Rule-based Greeting Chatbot using string matching
"""


import sys

VOWELS = "aeiou"


def count_vowels(text: str) -> tuple[int, dict[str, int]]:
    """Count total vowels and per-vowel frequencies in a given string."""
    breakdown = {v: 0 for v in VOWELS}
    for char in text.lower():
        if char in breakdown:
            breakdown[char] += 1
    total = sum(breakdown.values())
    return total, breakdown


def is_palindrome(text: str) -> bool:
    """Return True if text reads the same forwards and backwards (ignoring case and punctuation)."""
    cleaned = "".join(ch.lower() for ch in text if ch.isalnum())
    if not cleaned:
        return False
    return cleaned == cleaned[::-1]


def greeting_chatbot_response(user_message: str) -> tuple[str, bool]:
    """Generate a rule-based chatbot reply using lowercase string matching.

    Returns:
        tuple[str, bool]: (response_text, should_exit)
    """
    msg = user_message.lower().strip()

    if not msg:
        return "Please type a message so I can respond!", False

    if any(word in msg for word in ("bye", "exit", "quit", "goodbye")):
        return "Goodbye Omkar! Best of luck with your AI internship at InternNova!", True

    if any(greet in msg for greet in ("good morning", "good afternoon", "good evening")):
        return "Good day! How can I assist you with your AI learning today?", False

    if any(greet in msg for greet in ("hello", "hi", "hey", "namaste")):
        return "Hello! I am NovaBot, your Week 1 AI Greeting Assistant. How are you doing?", False

    if "how are you" in msg:
        return "I am running smoothly on Python 3! Ready to help you practice AI foundations.", False

    if "name" in msg or "who are you" in msg:
        return "I am NovaBot, a rule-based string-matching chatbot built for InternNova Week 1.", False

    if "ai" in msg or "internnova" in msg or "help" in msg:
        return "You can say hello, ask my name, ask how I am, or type 'bye' to exit.", False

    return "That's interesting! Try greeting me with 'hi', asking 'how are you', or typing 'bye'.", False


def run_chatbot(interactive: bool = True, sample_messages: list[str] | None = None) -> None:
    """Run the greeting chatbot either interactively via input() or with sample messages."""
    print("\n[3.3] Greeting Chatbot (String Matching)")
    print("-" * 60)
    print("  NovaBot: Hi! Type a greeting (or 'bye' to exit).")

    if not interactive:
        messages = sample_messages or ["Hello!", "How are you?", "What is your name?", "Bye"]
        for user_msg in messages:
            print(f"  You    : {user_msg}")
            reply, should_exit = greeting_chatbot_response(user_msg)
            print(f"  NovaBot: {reply}")
            if should_exit:
                break
        return

    while True:
        try:
            user_msg = input("  You    : ")
            if not sys.stdin.isatty():
                print(user_msg)
        except EOFError:
            print("\n  NovaBot: Input stream ended. Exiting chat.")
            break
        reply, should_exit = greeting_chatbot_response(user_msg)
        print(f"  NovaBot: {reply}")
        if should_exit:
            break


def run_task3(interactive: bool = True) -> None:
    """Execute all demonstrations for Task 3."""
    print("=" * 60)
    print("TASK 3: STRING HANDLING (20 MARKS)")
    print("=" * 60)

    # 1. Count vowels
    print("\n[3.1] Vowel Counter")
    print("-" * 60)
    sample_texts = [
        "Artificial Intelligence Internship",
        "Python Foundations for AIML",
    ]
    for text in sample_texts:
        total, breakdown = count_vowels(text)
        print(f"  Text   : {text!r}")
        print(f"  Vowels : {total} -> {breakdown}")

    # 2. Check palindrome
    print("\n[3.2] Palindrome Checker")
    print("-" * 60)
    palindrome_candidates = [
        "madam",
        "racecar",
        "A man, a plan, a canal: Panama",
        "InternNova",
    ]
    for word in palindrome_candidates:
        result = "Palindrome" if is_palindrome(word) else "Not a Palindrome"
        print(f"  {word!r:<34} -> {result}")

    # 3. Greeting chatbot
    run_chatbot(interactive=interactive)
    print("\nTask 3 completed successfully.\n")


if __name__ == "__main__":
    run_task3(interactive=True)
