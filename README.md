# 💳 Credit Scoring Model — Loan Eligibility Web App

A complete **Machine Learning web application** that predicts whether a customer is eligible for a loan based on their financial profile — built with **Python, Scikit-Learn, and Flask**.

![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.x-black?logo=flask&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/ScikitLearn-1.3+-orange?logo=scikit-learn&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)

---

## 🌐 Live Preview

> Open `http://localhost:5000` after running the app locally (see setup below).

---
HOME PAGE
<img width="1600" height="766" alt="Home Page" src="https://github.com/user-attachments/assets/6c525250-cbe1-48bd-bfa3-42b3ecb024bd" />



 CUSTOMER-FINANCIAL-DETAILS
<img width="1351" height="720" alt="customer-financial-details" src="https://github.com/user-attachments/assets/5f43fed3-4d83-4f82-82f1-7b0b5f0401da" />



PREDICTION-RESULT
<img width="1318" height="801" alt="prediction-result" src="https://github.com/user-attachments/assets/5f92b023-d80f-4593-9134-fba884a94b5e" />


## 📸 Features

- 🔍 **Instant loan eligibility prediction** — enter customer details, get a result in milliseconds
- 📊 **Confidence score** with animated progress bar
- 📐 **Auto-calculated ratios** — Debt-to-Income & Loan-to-Income shown live
- 🤖 **Logistic Regression model** (ROC-AUC: **0.888**, Precision: **86.7%**, Recall: **93.2%**)
- 🎨 Clean, responsive UI — works on desktop and mobile

---

## 🗂 Project Structure

```
Credit_Scoring_WebApp/
│
├── app.py                  # Flask backend — loads model, exposes /predict API
├── trained_model.pkl       # Saved model bundle (model + scaler + feature names)
├── requirements.txt        # Python dependencies
├── README.md               # This file
│
└── static/
    └── index.html          # Full frontend (HTML + CSS + JavaScript)
```

---

## ⚙️ How It Works

```
User fills form
      ↓
Flask receives POST /predict
      ↓
Feature engineering (Debt-to-Income, Loan-to-Income, Disposable Income Ratio)
      ↓
StandardScaler transforms input
      ↓
Logistic Regression model predicts
      ↓
Returns: label + confidence % → displayed in browser
```

---

## 🚀 Setup & Run Locally

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/credit-scoring-webapp.git
cd credit-scoring-webapp
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Start the Flask server
```bash
python app.py
```

### 4. Open in browser
```
http://localhost:5000
```

---

## 📋 Input Fields

| Field | Description | Example |
|---|---|---|
| Annual Income | Customer's yearly earnings | ₹65,000 |
| Total Debt | All existing outstanding liabilities | ₹15,000 |
| Age | Customer's age (18+) | 35 |
| Loan Amount | Amount requested | ₹20,000 |
| Payment History | % of past payments made on time (0–100) | 85 |
| Credit Card Usage | Credit utilization ratio % (0–100) | 30% |

---

## 📈 Model Performance

| Metric | Score |
|---|---|
| Accuracy | 83.75% |
| Precision | 86.75% |
| Recall | 93.20% |
| F1-Score | 89.86% |
| **ROC-AUC** | **88.77%** |

> Model was selected from Logistic Regression, Decision Tree, and Random Forest — Logistic Regression won on ROC-AUC.

---

## 🛠 Tech Stack

- **Backend** — Python 3.12, Flask
- **ML** — Scikit-Learn (Logistic Regression), Joblib, Pandas, NumPy
- **Frontend** — Vanilla HTML, CSS, JavaScript (no frameworks needed)
- **Model Persistence** — Joblib (.pkl bundle with model + scaler + feature list)

---

## 🔮 Future Improvements

- Deploy to cloud (Render / Railway / Hugging Face Spaces)
- Add batch prediction (upload CSV)
- Show SHAP explainability values per prediction
- Add XGBoost / LightGBM model comparison

---

## 👤 Author

**Vignesh**
B.E CSE (AIML) — KPR Institute of Engineering and Technology

[![GitHub](https://img.shields.io/badge/GitHub-Vigneshs0313-181717?logo=github)](https://github.com/Vigneshs0313)

---

## 📄 License

This project is open source under the [MIT License](LICENSE).
