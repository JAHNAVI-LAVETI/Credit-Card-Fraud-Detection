import streamlit as st
import numpy as np
import pickle
import pandas as pd

# 🔐 AUTH CHECK
if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.warning("⚠️ Please login to access this page.")
    st.stop()

# ---------------- SIDEBAR ----------------
st.sidebar.markdown("### 👤 User Profile")

st.sidebar.markdown(f"""
- **Username:** {st.session_state.get("username", "User")}  
- **Role:** AI Analyst  
""")

st.sidebar.markdown("---")

if st.sidebar.button("🚪 Logout"):
    st.session_state.logged_in = False
    st.rerun()

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="Dashboard", page_icon="📊")

# ---------------- LOAD MODEL ----------------
with open("model.pkl","rb") as f:
    model = pickle.load(f)

with open("scaler.pkl","rb") as f:
    scaler = pickle.load(f)

# ---------------- TITLE ----------------
st.title("📊 Fraud Detection Dashboard")
st.markdown("Enter transaction details to predict fraud.")

# ---------------- METRICS ----------------
col1, col2 = st.columns(2)
col1.metric("Model Accuracy", "99%")
col2.metric("Detection System", "Active")

st.markdown("---")

# ---------------- INPUT ----------------
st.subheader("📝 Transaction Input")

time = st.number_input("Transaction Time", min_value=0.0)
amount = st.number_input("Transaction Amount", min_value=0.0)

st.warning("⚠️ Please enter valid transaction details before prediction.")

# ---------------- HISTORY INIT ----------------
if "history" not in st.session_state:
    st.session_state["history"] = []

# ---------------- PREDICTION ----------------
if st.button("🔍 Predict Transaction"):

    with st.spinner("Analyzing transaction with AI model..."):
        data = np.zeros((1,30))
        data[0,0] = time
        data[0,29] = amount

        scaled = scaler.transform(data)
        result = model.predict(scaled)[0]

        # 🔥 PROBABILITY
        proba = model.predict_proba(scaled)[0][1]

    label = "Legitimate" if result==0 else "Fraudulent"
    color = "#4CAF50" if result==0 else "#FF4136"

    st.markdown("---")
    st.subheader("📊 Prediction Result")

    # ---------------- RESULT CARD ----------------
    st.markdown(f"""
    <div style="
        background-color:{color};
        padding:25px;
        border-radius:20px;
        text-align:center;
        color:white;
        font-size:24px;
        font-weight:bold;
        box-shadow: 0 4px 10px rgba(0,0,0,0.3);
    ">
        {label} Transaction
    </div>
    """, unsafe_allow_html=True)

    # ---------------- STATUS MESSAGE ----------------
    if result == 0:
        st.success("✅ Status: SAFE TRANSACTION")
    else:
        st.error("🚨 Status: FRAUD ALERT")

    # ---------------- PROBABILITY ----------------
    st.write(f"🔍 Fraud Probability: {proba:.2f}")

    # ---------------- RISK LEVEL ----------------
    if proba < 0.3:
        st.success("🟢 Low Risk")
    elif proba < 0.7:
        st.warning("🟡 Medium Risk")
    else:
        st.error("🔴 High Risk")

    # ---------------- CHART ----------------
    chart_data = pd.DataFrame({
        "Type": ["Fraud", "Legitimate"],
        "Probability": [proba, 1 - proba]
    })

    st.subheader("📊 Prediction Confidence")
    st.bar_chart(chart_data.set_index("Type"))

    # ---------------- SAVE HISTORY ----------------
    import datetime
    st.session_state["history"].append({
        "Time": time,
        "Amount": amount,
        "Result": label,
        "Date": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })

# ---------------- FOOTER ----------------
st.markdown("---")
st.markdown(
    "<p style='text-align:center; color:gray;'>Developed by Jahnavi | AI Fraud Detection System</p>",
    unsafe_allow_html=True
)