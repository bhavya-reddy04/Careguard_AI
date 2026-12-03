
# ==========================================================
# CAREGUARD AI
# FINANCIAL EXPENSE PREDICTION MODEL
# ==========================================================

import pandas as pd
import numpy as np
import joblib

from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error
from sklearn.metrics import mean_squared_error
from sklearn.metrics import r2_score


# ----------------------------------------------------------
# STEP 1: LOAD DATASET
# ----------------------------------------------------------

print("\nLoading financial dataset...")

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "datasets" / "financial" / "medical_insurance.csv"

df = pd.read_csv(DATA_PATH)

print("Dataset loaded successfully!")
print("Original dataset shape:", df.shape)


# ----------------------------------------------------------
# STEP 2: REMOVE EXACT DUPLICATES
# ----------------------------------------------------------

print("\nChecking duplicate records...")

df = df.drop_duplicates()

print("Dataset shape after removing duplicates:", df.shape)


# ----------------------------------------------------------
# STEP 3: SELECT INPUT FEATURES AND TARGET
# ----------------------------------------------------------

features = [
    "age",
    "gender",
    "bmi",
    "children",
    "discount_eligibility",
    "region"
]

target = "expenses"

X = df[features]
y = df[target]

print("\nInput features:")
print(X.head())

print("\nTarget values:")
print(y.head())


# ----------------------------------------------------------
# STEP 4: IDENTIFY COLUMN TYPES
# ----------------------------------------------------------

numerical_features = [
    "age",
    "bmi",
    "children"
]

categorical_features = [
    "gender",
    "discount_eligibility",
    "region"
]


# ----------------------------------------------------------
# STEP 5: PREPROCESS CATEGORICAL DATA
# ----------------------------------------------------------

preprocessor = ColumnTransformer(
    transformers=[
        (
            "categorical",
            OneHotEncoder(handle_unknown="ignore"),
            categorical_features
        )
    ],
    remainder="passthrough"
)


# ----------------------------------------------------------
# STEP 6: CREATE RANDOM FOREST MODEL
# ----------------------------------------------------------

model = RandomForestRegressor(
    n_estimators=300,
    random_state=42,
    min_samples_leaf=2
)


# ----------------------------------------------------------
# STEP 7: CREATE COMPLETE ML PIPELINE
# ----------------------------------------------------------

pipeline = Pipeline(
    steps=[
        ("preprocessing", preprocessor),
        ("model", model)
    ]
)


# ----------------------------------------------------------
# STEP 8: SPLIT DATA INTO TRAINING AND TESTING
# ----------------------------------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)

print("\nTraining records:", len(X_train))
print("Testing records:", len(X_test))


# ----------------------------------------------------------
# STEP 9: TRAIN THE MODEL
# ----------------------------------------------------------

print("\nTraining Random Forest Regressor...")

pipeline.fit(X_train, y_train)

print("Model training completed!")


# ----------------------------------------------------------
# STEP 10: MAKE PREDICTIONS
# ----------------------------------------------------------

predictions = pipeline.predict(X_test)


# ----------------------------------------------------------
# STEP 11: EVALUATE MODEL
# ----------------------------------------------------------

mae = mean_absolute_error(y_test, predictions)

rmse = np.sqrt(mean_squared_error(y_test, predictions))

r2 = r2_score(y_test, predictions)

print("\n========== MODEL EVALUATION ==========")

print(f"MAE  : {mae:.2f}")
print(f"RMSE : {rmse:.2f}")
print(f"R2   : {r2:.4f}")


# ----------------------------------------------------------
# STEP 12: SHOW SAMPLE PREDICTIONS
# ----------------------------------------------------------

results = pd.DataFrame({
    "Actual Expenses": y_test.values,
    "Predicted Expenses": predictions
})

print("\nSample predictions:")
print(results.head(10).round(2))


# ----------------------------------------------------------
# STEP 13: SAVE TRAINED MODEL
# ----------------------------------------------------------

MODEL_DIR = BASE_DIR / "models"

MODEL_DIR.mkdir(parents=True, exist_ok=True)

MODEL_PATH = MODEL_DIR / "financial_expense_model.joblib"

joblib.dump(pipeline, MODEL_PATH)

print("\nTrained model saved successfully!")

print("Model location:", MODEL_PATH)

print("\n========== FINANCIAL MODEL COMPLETED ==========")
