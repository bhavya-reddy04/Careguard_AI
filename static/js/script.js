
document.addEventListener("DOMContentLoaded", function () {

    // ==================================
    // FINANCIAL PREDICTION
    // ==================================

    const financialForm = document.getElementById("financialForm");

    if (financialForm) {

        financialForm.addEventListener("submit", async function (event) {

            event.preventDefault();

            const button = document.getElementById("financialButton");
            const resultBox = document.getElementById("financialResult");
            const amountElement = document.getElementById("predictedAmount");

            const formData = {
                age: Number(document.getElementById("age").value),

                gender: document.getElementById("gender").value,

                bmi: Number(document.getElementById("bmiFinancial").value),

                children: Number(document.getElementById("children").value),

                discount_eligibility:
                    document.getElementById("discount").value,

                region: document.getElementById("region").value
            };

            button.disabled = true;
            button.textContent = "Predicting...";

            resultBox.hidden = true;

            try {

                const response = await fetch("/predict", {

                    method: "POST",

                    headers: {
                        "Content-Type": "application/json"
                    },

                    body: JSON.stringify(formData)

                });

                const data = await response.json();

                if (!response.ok || !data.success) {
                    throw new Error(data.error || "Prediction failed.");
                }

                amountElement.textContent =
                    Number(data.predicted_expenses).toLocaleString(
                        undefined,
                        {
                            minimumFractionDigits: 2,
                            maximumFractionDigits: 2
                        }
                    );

                resultBox.hidden = false;

            }

            catch (error) {

                alert("Error: " + error.message);

            }

            finally {

                button.disabled = false;
                button.textContent = "Predict Expenses";

            }

        });

    }


    // ==================================
    // CLINICAL DATA FORM
    // ==================================

    const clinicalForm = document.getElementById("clinicalForm");

    if (clinicalForm) {

        clinicalForm.addEventListener("submit", async function (event) {

            event.preventDefault();

            const resultBox =
                document.getElementById("clinicalResult");

            const clinicalData = {

                age: Number(
                    document.getElementById("clinicalAge").value
                ),

                gender:
                    document.getElementById("clinicalGender").value,

                bmi: Number(
                    document.getElementById("bmi").value
                ),

                blood_pressure:
                    document.getElementById("bloodPressure").value,

                glucose: Number(
                    document.getElementById("glucose").value
                ),

                heart_rate: Number(
                    document.getElementById("heartRate").value
                )

            };

            resultBox.hidden = false;

            resultBox.textContent =
                "Clinical form is ready. The clinical prediction API " +
                "still needs to be connected to your actual clinical model.";

            // We will add the clinical fetch() request here
            // after confirming the actual clinical model and its features.

        });

    }

});
