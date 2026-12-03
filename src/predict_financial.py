import joblib
import pandas as pd
from pathlib import Path

# Find the project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Load the trained model
MODEL_PATH = BASE_DIR / "models" / "financial_expense_model.joblib"

model = joblib.load(MODEL_PATH)


def predict_expenses(age, gender, bmi, children,
                     discount_eligibility, region):

    # Create input data
    input_data = pd.DataFrame([{
        "age": age,
        "gender": gender,
        "bmi": bmi,
        "children": children,
        "discount_eligibility": discount_eligibility,
        "region": region
    }])

    # Generate prediction
    prediction = model.predict(input_data)

    return round(float(prediction[0]), 2)


# Test the prediction
if __name__ == "__main__":

    result = predict_expenses(
        age=30,
        gender="male",
        bmi=25.5,
        children=1,
        discount_eligibility="yes",
        region="southwest"
    )

    print("Predicted Expenses:", result)