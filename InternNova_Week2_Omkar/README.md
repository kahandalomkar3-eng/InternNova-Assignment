# InternNova Artificial Intelligence Internship — Week 2 Assignment

## Student Details
| Field | Information |
| :--- | :--- |
| **Student Name** | Omkar Kahandal |
| **Student ID** | `INST26AI095846` |
| **Application ID** | `INV3759` |
| **Internship** | Artificial Intelligence |
| **Batch** | 09 |
| **Assignment** | Week 2 – Python for AI & Data Handling |
| **Duration** | 7 Days |
| **Total Marks** | 100 (5 Tasks × 20 Marks) |

---

## Project Structure

```text
InternNova_Week2_Omkar/
├── README.md
├── requirements.txt
├── Week2_Complete_Assignment.ipynb
├── Week2_Complete_Assignment.py
├── Week2_Internship_Report.pdf
├── Dataset/
│   ├── student_performance.csv
│   ├── student_performance_raw.csv
│   └── student_performance_cleaned.csv
├── Task_1_NumPy/
│   └── task1_numpy_fundamentals.py
├── Task_2_Pandas/
│   └── task2_pandas_dataset.py
├── Task_3_Data_Cleaning/
│   └── task3_data_cleaning.py
├── Task_4_Visualization/
│   └── task4_visualization.py
├── Task_5_Student_Performance_Project/
│   └── task5_student_performance.py
└── Output_Screenshots/
    ├── Task1_NumPy_Output.png
    ├── Task2_Pandas_Output.png
    ├── Task3_Before_Cleaning.png
    ├── Task3_After_Cleaning.png
    ├── Task4_Bar_Chart.png
    ├── Task4_Line_Chart.png
    ├── Task4_Histogram.png
    ├── Task4_Scatter_Plot.png
    ├── Task5_Analysis_Output.png
    ├── Task5_Charts.png
    └── Week2_Combined_Execution_Output.png
```

---

## Tasks Covered

1. **Task 1 – NumPy Fundamentals (20 Marks)** (`Task_1_NumPy/task1_numpy_fundamentals.py`)
   - 1D and 2D NumPy arrays (`np.array`, `np.arange`, `np.zeros`)
   - Shape, dimensions (`ndim`), size, and `dtype`
   - Indexing, slicing, broadcasting, and vectorized math operations
   - Aggregations: `mean()`, `max()`, `min()`, `sum()` (overall and by axis)

2. **Task 2 – Pandas & Dataset Handling (20 Marks)** (`Task_2_Pandas/task2_pandas_dataset.py`)
   - Creating a DataFrame from a Python dictionary
   - Loading a realistic sample CSV dataset (`Dataset/student_performance.csv`, 25 rows)
   - Inspecting `head()`, `tail()`, `shape`, `dtypes`, and `describe()`
   - Selecting columns and filtering rows based on score conditions

3. **Task 3 – Data Cleaning (20 Marks)** (`Task_3_Data_Cleaning/task3_data_cleaning.py`)
   - Inspecting `Dataset/student_performance_raw.csv` (preserved untouched)
   - Identifying and counting missing values and duplicate rows
   - Fixing string-formatted percentages (`attendance_pct`) to `float64`
   - Removing duplicates, imputing missing values with medians, recomputing `total_marks`, and saving `Dataset/student_performance_cleaned.csv`

4. **Task 4 – Data Visualization (20 Marks)** (`Task_4_Visualization/task4_visualization.py`)
   - Four Matplotlib charts saved to `Output_Screenshots/`:
     - Bar Chart (`Task4_Bar_Chart.png`)
     - Line Chart (`Task4_Line_Chart.png`)
     - Histogram (`Task4_Histogram.png`)
     - Scatter Plot (`Task4_Scatter_Plot.png`)

5. **Task 5 – Mini Project: Student Performance Data Analysis (20 Marks)** (`Task_5_Student_Performance_Project/task5_student_performance.py`)
   - Full workflow: Data Handling -> Data Cleaning -> Data Analysis (`>= 40` out of 100 pass criterion) -> 3-Chart Dashboard (`Task5_Charts.png`) -> Data-driven 150–200 word Conclusion

---

## Setup & Execution Instructions

### 1. Environment Setup
```powershell
python -m venv --system-site-packages .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### 2. Run the Combined Assignment Script
```powershell
.\.venv\Scripts\python.exe Week2_Complete_Assignment.py
```

### 3. Run Individual Task Scripts
```powershell
.\.venv\Scripts\python.exe Task_1_NumPy\task1_numpy_fundamentals.py
.\.venv\Scripts\python.exe Task_2_Pandas\task2_pandas_dataset.py
.\.venv\Scripts\python.exe Task_3_Data_Cleaning\task3_data_cleaning.py
.\.venv\Scripts\python.exe Task_4_Visualization\task4_visualization.py
.\.venv\Scripts\python.exe Task_5_Student_Performance_Project\task5_student_performance.py
```

### 4. Execute the Jupyter Notebook
```powershell
.\.venv\Scripts\python.exe -m jupyter nbconvert --to notebook --execute --inplace Week2_Complete_Assignment.ipynb
```
Or open `Week2_Complete_Assignment.ipynb` in JupyterLab / VS Code and click **Run All**.
