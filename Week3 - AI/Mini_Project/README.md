# Student Performance Pass/Fail Prediction – Week 3 Mini Project

**Student Name:** Omkar Kahandal  
**Student ID:** `INST26AI095846`  
**Application ID:** `INV3759`  
**Internship:** InternNova – Artificial Intelligence  
**Week:** Week 3 – Introduction to Machine Learning  

---

## Dataset Disclosure (Synthetic Data)
The dataset `student_performance.csv` is a **synthetic dataset** (`SYN001`–`SYN150`) created specifically for practicing Machine Learning preprocessing, train-test splitting, classification modeling, and evaluation. It contains `153` raw rows (`150` unique student profiles + `3` intentional duplicate rows) and `5` intentional missing feature entries.

### Features & Target
- **Features (`X`)**: `Study_Hours`, `Attendance`, `Previous_Marks`, `Assignment_Score`
- **Target (`y`)**: `Final_Result` (`Pass` = 1, `Fail` = 0)

---

## How to Run Independently

```powershell
python student_performance_prediction.py
```

The script:
1. Loads `student_performance.csv` using Pandas.
2. Removes exact duplicates and handles missing values inside a Scikit-learn `Pipeline` (`SimpleImputer(strategy="median")` + `StandardScaler` fitted **only on training data** to avoid data leakage).
3. Splits data `80%` train / `20%` test (`random_state=42`, stratified).
4. Trains a `LogisticRegression` classifier.
5. Outputs actual test accuracy, confusion matrix, classification report, and `PASS`/`FAIL` predictions for 3 new student profiles.
6. Saves the full reproduced report to `model_results.txt`.
