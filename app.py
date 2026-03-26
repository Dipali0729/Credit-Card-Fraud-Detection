import streamlit as st
import joblib
import numpy as np

# Load model
model = joblib.load("fraud_model.pkl")
scaler = joblib.load("scaler.pkl")

# Page config
st.set_page_config(page_title="Fraud Detection", page_icon="💳")

# Title
st.markdown("<h1 style='text-align: center;'>💳 Credit Card Fraud Detection</h1>", unsafe_allow_html=True)
st.markdown("---")

# Input Section
st.subheader("Enter Transaction Details")

col1, col2 = st.columns(2)

with col1:
    time = st.number_input("⏱ Transaction Time", min_value=0.0)

with col2:
    amount = st.number_input("💰 Transaction Amount", min_value=0.0)

st.markdown("---")

# Button
if st.button("🔍 Check Transaction"):
    
    input_data = np.array([[time, amount]])
    input_scaled = scaler.transform(input_data)

    prediction = model.predict(input_scaled)

    st.markdown("### Result")

    if prediction[0] == -1:
        st.error("⚠️ Fraudulent Transaction Detected")
    else:
        st.success("✅ Transaction is Safe")

# Footer
st.markdown("---")
st.caption("Built with ❤️ using Streamlit")