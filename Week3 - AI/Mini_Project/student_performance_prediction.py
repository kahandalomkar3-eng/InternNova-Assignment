"""
InternNova Artificial Intelligence Internship - Week 3 Mini Project
Student Performance Pass/Fail Prediction

Student Name   : Omkar Kahandal
Student ID     : INST26AI095846
Application ID : INV3759
Internship     : Artificial Intelligence
Week 3         : Introduction to Machine Learning

Dataset Disclosure:
Uses a synthetic Student Performance dataset (`student_performance.csv`)
created specifically for Week 3 ML training and evaluation.
"""

import os
import numpy as np
import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(BASE_DIR, "student_performance.csv")
RESULTS_PATH = os.path.join(BASE_DIR, "model_results.txt")

FEATURE_COLUMNS = ["Study_Hours", "Attendance", "Previous_Marks", "Assignment_Score"]
TARGET_COLUMN = "Final_Result"


def run_mini_project() -> dict:
    """Load data, clean duplicates, prevent leakage via Pipeline, train, evaluate, and predict."""
    lines: list[str] = []

    def log(text: str = "") -> None:
        print(text)
        lines.append(text)

    log("=" * 68)
    log("WEEK 3 MINI PROJECT: STUDENT PERFORMANCE PASS/FAIL PREDICTION")
    log("Dataset Note: Synthetic Student Performance Dataset (SYN001 - SYN150)")
    log("=" * 68)

    # 1. Load dataset using Pandas
    df = pd.read_csv(CSV_PATH)
    log("\n[1] Dataset Loading")
    log("-" * 68)
    log(f"Loaded File      : {CSV_PATH}")
    log(f"Initial Shape    : {df.shape[0]} rows x {df.shape[1]} columns")
    log(f"Missing Values   : {int(df.isnull().sum().sum())} total")
    log(df.isnull().sum().to_string())
    log(f"Duplicate Rows   : {int(df.duplicated().sum())}")
    log("\nFirst 5 Rows:")
    log(df.head().to_string(index=False))

    # 2. Data Cleaning (deduplication; missing value imputation fitted ONLY on train split)
    log("\n[2] Data Cleaning & Target Encoding")
    log("-" * 68)
    df_clean = df.drop_duplicates(keep="first").reset_index(drop=True)
    log(f"After Deduplication : {df_clean.shape[0]} unique rows (removed {len(df) - len(df_clean)} duplicates)")
    log("Missing values in numeric features will be imputed with training-set medians inside the ML Pipeline (zero data leakage).")

    # 3. Select Features (X) and Target (y)
    X = df_clean[FEATURE_COLUMNS].copy()
    y = df_clean[TARGET_COLUMN].map({"Fail": 0, "Pass": 1})
    log(f"\n[3] Features & Target Selection")
    log("-" * 68)
    log(f"Features (X) : {FEATURE_COLUMNS} | shape = {X.shape}")
    log(f"Target   (y) : {TARGET_COLUMN} (Fail=0, Pass=1) | shape = {y.shape}")
    log(f"Class Counts : Pass={int((y == 1).sum())}, Fail={int((y == 0).sum())}")

    # 4. Split Training and Testing Data (80% / 20%, random_state=42)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, random_state=42, stratify=y
    )
    log("\n[4] Train-Test Split (80% Train / 20% Test, random_state=42)")
    log("-" * 68)
    log("Pipeline Flow: Training Data -> Model Learning -> Testing Data -> Prediction")
    log(f"X_train shape : {X_train.shape} | y_train shape : {y_train.shape}")
    log(f"X_test  shape : {X_test.shape}  | y_test  shape : {y_test.shape}")

    # 5. Build Leakage-Free Pipeline & Train LogisticRegression Classifier
    model_pipeline = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler()),
            ("classifier", LogisticRegression(random_state=42)),
        ]
    )
    model_pipeline.fit(X_train, y_train)

    log("\n[5] Model Training (LogisticRegression inside Pipeline)")
    log("-" * 68)
    log("Fitted SimpleImputer(median), StandardScaler, and LogisticRegression ONLY on X_train.")
    clf = model_pipeline.named_steps["classifier"]
    coef_map = {col: round(float(c), 4) for col, c in zip(FEATURE_COLUMNS, clf.coef_[0])}
    log(f"Learned Feature Coefficients (scaled): {coef_map}")
    log(f"Learned Intercept                  : {clf.intercept_[0]:.4f}")

    # 6. Predictions & Evaluation on Test Set
    y_pred = model_pipeline.predict(X_test)
    y_prob = model_pipeline.predict_proba(X_test)[:, 1]

    acc = accuracy_score(y_test, y_pred)
    cm = confusion_matrix(y_test, y_pred)
    cls_report = classification_report(y_test, y_pred, target_names=["Fail", "Pass"])

    log("\n[6] Model Evaluation on Unseen Test Set")
    log("-" * 68)
    log(f"Actual Test Accuracy : {acc:.4f} ({acc * 100:.2f}%)")
    log("\nConfusion Matrix (rows=Actual [Fail, Pass], cols=Predicted [Fail, Pass]):")
    log(str(cm))
    log("\nClassification Report:")
    log(cls_report.strip())

    # Show first 10 Actual vs Predicted comparisons
    comparison_df = pd.DataFrame(
        {
            "Actual": np.where(y_test.values == 1, "PASS", "FAIL"),
            "Predicted": np.where(y_pred == 1, "PASS", "FAIL"),
            "Pass_Prob": np.round(y_prob, 3),
            "Correct": y_test.values == y_pred,
        }
    )
    log("\nSample Actual vs. Predicted Results (First 10 Test Records):")
    log(comparison_df.head(10).to_string(index=False))

    # 7. Predict on 3 New Sample Students
    new_students = pd.DataFrame(
        [
            {"Study_Hours": 18.0, "Attendance": 92.0, "Previous_Marks": 82.0, "Assignment_Score": 85.0},
            {"Study_Hours": 12.0, "Attendance": 78.0, "Previous_Marks": 64.0, "Assignment_Score": 68.0},
            {"Study_Hours": 3.5, "Attendance": 50.0, "Previous_Marks": 32.0, "Assignment_Score": 35.0},
        ]
    )
    new_preds = model_pipeline.predict(new_students)
    new_probs = model_pipeline.predict_proba(new_students)[:, 1]

    log("\n[7] Predictions for 3 New Student Inputs")
    log("-" * 68)
    pred_records = []
    for idx, row in new_students.iterrows():
        label = "PASS" if new_preds[idx] == 1 else "FAIL"
        prob_pass = float(new_probs[idx])
        pred_records.append(
            {
                "student": f"New Student {idx + 1}",
                "Study_Hours": float(row["Study_Hours"]),
                "Attendance": float(row["Attendance"]),
                "Previous_Marks": float(row["Previous_Marks"]),
                "Assignment_Score": float(row["Assignment_Score"]),
                "Prediction": label,
                "Pass_Probability": round(prob_pass, 4),
            }
        )
        log(
            f"  Student {idx + 1}: Study_Hours={row['Study_Hours']}, Attendance={row['Attendance']}%, "
            f"Prev_Marks={row['Previous_Marks']}, Assignment={row['Assignment_Score']} "
            f"-> Prediction: {label} (Pass Prob: {prob_pass:.2%})"
        )

    # 8. Limitations & Future Improvements
    log("\n[8] Limitations & Future Improvements")
    log("-" * 68)
    log("Limitations:")
    log("  - Uses a synthetic dataset (150 unique records), so patterns reflect simulated relationships rather than real institutional data.")
    log("  - Only 4 academic features are included; socio-economic, health, or exam-stress factors are not modeled.")
    log("  - Logistic Regression assumes a linear decision boundary in standardized feature space.")
    log("Future Improvements:")
    log("  - Validate on a larger, real-world multi-semester student dataset.")
    log("  - Compare Logistic Regression against Decision Trees, Random Forests, and Gradient Boosting using k-fold cross-validation.")
    log("  - Add hyperparameter tuning (GridSearchCV) and richer behavioral features.")

    with open(RESULTS_PATH, "w", encoding="utf-8") as rf:
        rf.write("\n".join(lines) + "\n")

    print(f"\nSaved reproduced model results -> {RESULTS_PATH}")
    return {
        "accuracy": float(acc),
        "confusion_matrix": cm.tolist(),
        "classification_report": cls_report,
        "predictions": pred_records,
        "train_size": len(X_train),
        "test_size": len(X_test),
        "total_clean": len(df_clean),
    }


if __name__ == "__main__":
    run_mini_project()
