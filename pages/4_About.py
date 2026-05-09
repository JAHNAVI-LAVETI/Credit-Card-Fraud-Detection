import streamlit as st

# 🔐 AUTH CHECK
if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.warning("⚠️ Please login to access this page.")
    st.stop()

# ---------------- SIDEBAR ----------------
st.sidebar.markdown("""
### 👤 User Profile
- **Username:** Admin  
- **Role:** AI Analyst  
""")

st.sidebar.markdown("---")

if st.sidebar.button("🚪 Logout"):
    st.session_state.logged_in = False
    st.rerun()

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="About", page_icon="ℹ️")

# ---------------- TITLE ----------------
st.title("ℹ️ About This Project")
st.markdown("Overview of the Credit Card Fraud Detection System.")

st.markdown("---")

# ---------------- MAIN CARD ----------------
st.markdown("""
<div style="
background:#f0f2f6;
padding:25px;
border-radius:20px;
box-shadow: 0 6px 12px rgba(0,0,0,0.25);
">

<h2 style="color:#2c3e50;">💳 Credit Card Fraud Detection System</h2>

<p style="font-size:16px;">
This is an <b>AI-powered web application</b> designed to detect fraudulent credit card transactions 
using Machine Learning techniques. The system analyzes transaction patterns and classifies them 
as <b>legitimate</b> or <b>fraudulent</b>.
</p>

<h4>🎯 Objective</h4>
<p>
To build a reliable system that helps in identifying fraudulent financial activities 
and enhances transaction security.
</p>

<h4>⚙️ Technologies Used</h4>
<ul>
<li>Python</li>
<li>Streamlit (Web Framework)</li>
<li>Scikit-learn (Machine Learning)</li>
<li>Logistic Regression Algorithm</li>
</ul>

<h4>🚀 Key Features</h4>
<ul>
<li>🔐 Secure Login System</li>
<li>📊 Real-time Fraud Prediction</li>
<li>📁 Transaction History Tracking</li>
<li>📥 Downloadable Reports</li>
<li>🧠 Model Insights Dashboard</li>
</ul>

</div>
""", unsafe_allow_html=True)

st.markdown("---")

# ---------------- ADDITIONAL INFO ----------------
st.subheader("📌 Project Highlights")

col1, col2 = st.columns(2)

col1.success("✔ High Accuracy Fraud Detection")
col1.success("✔ User-friendly Interface")

col2.success("✔ Real-time Predictions")
col2.success("✔ Secure Session Management")

st.markdown("---")

# ---------------- FOOTER ----------------
st.markdown(
    "<p style='text-align:center; color:gray;'>Developed by Jahnavi | AI Fraud Detection System</p>",
    unsafe_allow_html=True
)