
from flask import Flask, request, jsonify, render_template

from src.predict_financial import predict_expenses

app = Flask(__name__)


# Main dashboard
@app.route("/")
def dashboard():
    return render_template("dashboard.html")


# Clinical page (we will build this next)
@app.route("/clinical")
def clinical():
    return render_template("clinical.html")


@app.route("/financial")
def financial():
    return render_template("financial.html")

# Financial prediction API
@app.route("/predict", methods=["POST"])
def predict():

    try:
        data = request.get_json()

        result = predict_expenses(
            age=int(data["age"]),
            gender=data["gender"],
            bmi=float(data["bmi"]),
            children=int(data["children"]),
            discount_eligibility=data["discount_eligibility"],
            region=data["region"]
        )

        return jsonify({
            "success": True,
            "predicted_expenses": result
        })

    except (KeyError, TypeError, ValueError) as error:
        return jsonify({
            "success": False,
            "error": str(error)
        }), 400


if __name__ == "__main__":
    app.run(debug=True)
