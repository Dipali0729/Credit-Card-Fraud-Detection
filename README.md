# 💳 Credit Card Fraud Detection

## 📌 Description

This project detects fraudulent credit card transactions using Machine Learning.
It uses the **Isolation Forest Algorithm** to identify anomalies in transaction data and classify them as fraud or normal.

---

## 🚀 Features

* 🔍 Fraud detection using ML model
* ⚡ Fast and lightweight prediction
* 🎯 Simple UI with only essential inputs (Time & Amount)
* 💻 Interactive web app using Streamlit

---

## 🛠 Technologies Used

* Python
* Pandas, NumPy
* Scikit-learn
* Streamlit
* Matplotlib

---

## 📂 Project Structure

```
Credit-Card-Fraud-Detection/
│── main.py
│── app.py
│── fraud_model.pkl
│── scaler.pkl
│── README.md
│── .gitignore
```

---

## ▶️ How to Run

### 1️⃣ Train the Model

```
python main.py
```

### 2️⃣ Run the App

```
streamlit run app.py
```

---

## 📊 How It Works

* The model is trained using **Time** and **Amount** features
* Data is scaled using StandardScaler
* Isolation Forest detects anomalies (fraud transactions)
* Streamlit UI allows users to input transaction details and get results instantly

---

## 📂 Dataset

The dataset is too large to upload on GitHub.

👉 Download it from:
https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud

---

## 🎯 Output

* ✅ Normal Transaction
* ⚠️ Fraudulent Transaction Detected


## 📌 Future Improvements

* Use more features for higher accuracy
* Try advanced models like Random Forest or XGBoost
* Deploy app online for public access


