# InternNova Artificial Intelligence Internship — Week 1 Assignment

## Student Details
| Field | Information |
| :--- | :--- |
| **Student Name** | Omkar Kahandal |
| **Student ID** | `INST26AI095846` |
| **Application ID** | `INV3759` |
| **Domain** | Artificial Intelligence |
| **Batch** | 09 |
| **Assignment** | Python Foundations for AIML |
| **Duration** | 7 Days |
| **Total Marks** | 100 (5 Tasks × 20 Marks) |

---

## Project Structure

```text
InternNova_Week1_Omkar/
├── README.md
├── Week1_Complete_Assignment.ipynb
├── Week1_Complete_Assignment.py
├── Week1_Internship_Report.pdf
├── Output_Screenshots/
│   ├── Task1_Python_Basics_Output.png
│   ├── Task2_Lists_Dictionaries_Output.png
│   ├── Task3_String_Handling_Output.png
│   ├── Task4_AI_Mini_Examples_Output.png
│   ├── Task5_Quiz_Bot_Output.png
│   └── Week1_Combined_Execution_Output.png
├── Task_1_Python_Basics/
│   └── task1_python_basics.py
├── Task_2_Lists_Dictionaries/
│   └── task2_lists_dictionaries.py
├── Task_3_String_Handling/
│   └── task3_string_handling.py
├── Task_4_AI_Mini_Examples/
│   └── task4_ai_mini_examples.py
└── Task_5_Quiz_Bot/
    └── task5_quiz_bot.py
```

---

## Tasks Covered (100 Marks Total)

1. **Task 1 – Python Basics (20 Marks)** (`Task_1_Python_Basics/task1_python_basics.py`)
   - Variables and core data types (`int`, `float`, `str`, `bool`) with type inspection and conversion
   - Conditional logic (`if`, `elif`, `else`) for model accuracy evaluation
   - `for` loop (epoch loss simulation) and `while` loop (loss convergence check)
   - Modular reusable functions (`calculate_percentage`, `evaluate_model_accuracy`)

2. **Task 2 – Lists and Dictionaries (20 Marks)** (`Task_2_Lists_Dictionaries/task2_lists_dictionaries.py`)
   - Storing and updating student marks in a Python `list`
   - Computing count, total, average, minimum, and maximum marks
   - Storing student metadata in a Python `dict`, safe retrieval (`.get()`), and key updates
   - Detailed comparison table explaining **List vs Dictionary**

3. **Task 3 – String Handling (20 Marks)** (`Task_3_String_Handling/task3_string_handling.py`)
   - Case-insensitive vowel counter with per-vowel frequency breakdown
   - Palindrome checker handling words and punctuation-rich phrases
   - Rule-based Greeting Chatbot (**NovaBot**) using lowercase keyword/string matching

4. **Task 4 – AI-Related Mini Examples (20 Marks)** (`Task_4_AI_Mini_Examples/task4_ai_mini_examples.py`)
   - Rule-based **Pass/Fail Prediction** using marks (`0–100`) with grade tiers
   - **Weather Alert System** using ambient temperature (°C)
   - **Voting Eligibility Checker** using age (`0–120`) with interactive input validation

5. **Task 5 – Interactive Quiz Bot (20 Marks)** (`Task_5_Quiz_Bot/task5_quiz_bot.py`)
   - Exactly **5 AI/ML multiple-choice questions**, each with **4 options (`A`, `B`, `C`, `D`)**
   - Input validation loop rejecting invalid options and re-prompting cleanly
   - Score calculation out of 5, percentage, qualitative feedback, and full answer review

---

## Prerequisites & Execution Instructions

- **Python Version**: Python 3.10+ (tested on **Python 3.12.7**)
- **External Libraries**: None required for running any of the 5 tasks (uses Python standard library only).

### 1. Run the Complete Assignment (All 5 Tasks Together)
```powershell
# Interactive mode (prompts for Task 3 chatbot, Task 4 predictor, and Task 5 quiz)
python Week1_Complete_Assignment.py

# Non-interactive automated demo mode
python Week1_Complete_Assignment.py --demo
```

### 2. Run Individual Task Scripts
```powershell
python Task_1_Python_Basics\task1_python_basics.py
python Task_2_Lists_Dictionaries\task2_lists_dictionaries.py
python Task_3_String_Handling\task3_string_handling.py
python Task_4_AI_Mini_Examples\task4_ai_mini_examples.py
python Task_5_Quiz_Bot\task5_quiz_bot.py
```

### 3. Open and Run the Combined Jupyter Notebook
Open `Week1_Complete_Assignment.ipynb` in **JupyterLab**, **Jupyter Notebook**, or **VS Code** (with the Python & Jupyter extensions) and select **Run All**. All code cells are pre-populated with verified execution outputs.

### 4. View Report & Screenshots
- **Full PDF Report**: `Week1_Internship_Report.pdf`
- **Execution Screenshots**: `Output_Screenshots/`
