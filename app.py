"""
Credit Scoring Web App — Flask Backend
Run:  python app.py
Then open:  http://localhost:5000
"""

from flask import Flask, request, jsonify, send_from_directory
import joblib
import numpy as np
import pandas as pd
import os

app = Flask(__name__, static_folder="static")

# Load model bundle once at startup
bundle = joblib.load("trained_model.pkl")
MODEL   = bundle["model"]
SCALER  = bundle["scaler"]
FEATURES = bundle["feature_names"]

@app.route("/")
def index():
    return send_from_directory("static", "index.html")

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()
    try:
        income            = float(data["income"])
        debt              = float(data["debt"])
        age               = float(data["age"])
        payment_history   = float(data["payment_history"])
        loan_amount       = float(data["loan_amount"])
        credit_card_usage = float(data["credit_card_usage"])
    except (KeyError, ValueError) as e:
        return jsonify({"error": f"Invalid input: {e}"}), 400

    # Feature engineering — same as training pipeline
    eps = 1e-6
    row = pd.DataFrame([{
        "Income":                  income,
        "Debt":                    debt,
        "Age":                     age,
        "Payment_History":         payment_history,
        "Loan_Amount":             loan_amount,
        "Credit_Card_Usage":       credit_card_usage,
        "Debt_to_Income":          debt / (income + eps),
        "Loan_to_Income":          loan_amount / (income + eps),
        "Disposable_Income_Ratio": 1 - debt / (income + eps),
    }])[FEATURES]

    scaled    = SCALER.transform(row)
    pred      = int(MODEL.predict(scaled)[0])
    proba     = float(MODEL.predict_proba(scaled)[0][1])

    return jsonify({
        "creditworthy": pred == 1,
        "label":        "Creditworthy" if pred == 1 else "Not Creditworthy",
        "confidence":   round(proba * 100, 2),
        "risk_score":   round((1 - proba) * 100, 2),
    })

if __name__ == "__main__":
    os.makedirs("static", exist_ok=True)
    print("\n🚀  Credit Scoring App running at  http://localhost:5000\n")
    app.run(debug=True, port=5000)
