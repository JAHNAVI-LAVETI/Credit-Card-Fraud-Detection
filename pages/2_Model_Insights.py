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
st.set_page_config(page_title="Model Insights", page_icon="🧠")

# ---------------- TITLE ----------------
st.title("🧠 Model Insights")
st.markdown("Detailed overview of the AI model used for fraud detection.")

st.markdown("---")

# ---------------- TOP METRICS ----------------
col1, col2, col3 = st.columns(3)

col1.metric("Accuracy", "99%")
col2.metric("Precision", "High")
col3.metric("Recall", "Strong")

st.markdown("---")

# ---------------- CARDS ----------------
st.markdown("""
<div style="
display:flex;
justify-content:space-around;
flex-wrap:wrap;
margin-top:20px;
">

<div style="
background:#4B0082;
color:white;
padding:20px;
border-radius:15px;
width:240px;
margin:10px;
box-shadow: 0 4px 10px rgba(0,0,0,0.3);
text-align:center;
">
<h3>🧮 Algorithm</h3>
<p>Logistic Regression</p>
</div>

<div style="
background:#008080;
color:white;
padding:20px;
border-radius:15px;
width:240px;
margin:10px;
box-shadow: 0 4px 10px rgba(0,0,0,0.3);
text-align:center;
">
<h3>📊 Accuracy</h3>
<p>~99%</p>
</div>

<div style="
background:#FF8C00;
color:white;
padding:20px;
border-radius:15px;
width:240px;
margin:10px;
box-shadow: 0 4px 10px rgba(0,0,0,0.3);
text-align:center;
">
<h3>📁 Dataset</h3>
<p>Kaggle Credit Card Dataset</p>
</div>

<div style="
background:#2E8B57;
color:white;
padding:20px;
border-radius:15px;
width:240px;
margin:10px;
box-shadow: 0 4px 10px rgba(0,0,0,0.3);
text-align:center;
">
<h3>⚙️ Features</h3>
<p>30 Input Variables</p>
</div>

</div>
""", unsafe_allow_html=True)

st.markdown("---")

# ---------------- DESCRIPTION ----------------
st.subheader("📘 Model Explanation")

st.write("""
The system uses a **Logistic Regression model**, a widely used supervised machine learning algorithm 
for binary classification problems.

It analyzes transaction patterns and predicts whether a transaction is **legitimate or fraudulent** 
based on historical data.
""")

# ---------------- EVALUATION ----------------
st.subheader("📈 Evaluation Metrics")

st.write("""
- **Accuracy** → Measures overall correctness  
- **Precision** → How many predicted frauds are actually fraud  
- **Recall** → Ability to detect actual fraud cases  
- **Confusion Matrix** → Shows correct vs incorrect predictions  
""")

st.info("These metrics ensure the model performs reliably in detecting fraudulent transactions.")

# ---------------- FOOTER ----------------
st.markdown("---")
st.markdown(
    "<p style='text-align:center; color:gray;'>Developed by Jahnavi | AI Fraud Detection System</p>",
    unsafe_allow_html=True
)