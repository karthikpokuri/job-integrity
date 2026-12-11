import os
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report


# -----------------------------------
# 1. Load Dataset
# -----------------------------------

BASE_DIR = os.path.dirname(
    os.path.abspath(__file__)
)

dataset_path = os.path.join(
    BASE_DIR,
    "dataset.csv"
)

data = pd.read_csv(dataset_path)


# -----------------------------------
# 2. Basic Data Cleaning
# -----------------------------------

data = data.dropna(
    subset=["text", "label"]
)

data["text"] = (
    data["text"]
    .astype(str)
    .str.lower()
    .str.strip()
)

data["label"] = data["label"].astype(int)


# -----------------------------------
# 3. Input and Output
# -----------------------------------

X = data["text"]
y = data["label"]


# -----------------------------------
# 4. Train/Test Split
# -----------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)


# -----------------------------------
# 5. NLP + Machine Learning Pipeline
# -----------------------------------

model = Pipeline([
    (
        "tfidf",
        TfidfVectorizer(
            lowercase=True,
            stop_words="english",
            ngram_range=(1, 2),
            max_features=5000
        )
    ),
    (
        "classifier",
        LogisticRegression(
            max_iter=1000,
            random_state=42
        )
    )
])


# -----------------------------------
# 6. Train Model
# -----------------------------------

print("\nTraining Job Integrity ML model...")

model.fit(
    X_train,
    y_train
)


# -----------------------------------
# 7. Evaluate Model
# -----------------------------------

predictions = model.predict(
    X_test
)

accuracy = accuracy_score(
    y_test,
    predictions
)

print("\n-----------------------------------")
print("JOB INTEGRITY ML MODEL")
print("-----------------------------------")

print(
    f"Accuracy: {accuracy * 100:.2f}%"
)

print("\nClassification Report:")

print(
    classification_report(
        y_test,
        predictions,
        target_names=[
            "Genuine",
            "Fake"
        ],
        zero_division=0
    )
)


# -----------------------------------
# 8. Save Model
# -----------------------------------

model_path = os.path.join(
    BASE_DIR,
    "job_integrity_model.pkl"
)

joblib.dump(
    model,
    model_path
)

print("-----------------------------------")
print("Model saved successfully!")
print(
    f"Location: {model_path}"
)
print("-----------------------------------")