import streamlit as st
import pandas as pd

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
st.set_page_config(page_title="Prediction History", page_icon="📁")

# ---------------- TITLE ----------------
st.title("📁 Prediction History")
st.markdown("View past transaction predictions and analysis.")

st.markdown("---")

# ---------------- CHECK HISTORY ----------------
if "history" in st.session_state and len(st.session_state["history"]) > 0:

    df = pd.DataFrame(st.session_state["history"])

    # ---------------- METRICS ----------------
    total = len(df)
    fraud = len(df[df["Result"] == "Fraudulent"])
    legit = len(df[df["Result"] == "Legitimate"])

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Transactions", total)
    col2.metric("Fraud Cases", fraud)
    col3.metric("Legitimate", legit)

    st.markdown("---")

    # ---------------- TABLE ----------------
    st.subheader("📊 Transaction Records")

    def highlight_row(row):
        color = '#4CAF50' if row['Result'] == 'Legitimate' else '#FF4136'
        return ['background-color:{}'.format(color) if col == 'Result' else '' for col in row.index]

    st.dataframe(df.style.apply(highlight_row, axis=1), use_container_width=True)

    # ---------------- DOWNLOAD BUTTON ----------------
    csv = df.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="⬇️ Download History as CSV",
        data=csv,
        file_name='fraud_detection_history.csv',
        mime='text/csv'
    )

    # ---------------- CLEAR HISTORY ----------------
    if st.button("🗑️ Clear History"):
        st.session_state["history"] = []
        st.success("History cleared successfully!")
        st.rerun()

else:
    st.warning("No predictions yet. Go to Dashboard and make predictions.")

# ---------------- FOOTER ----------------
st.markdown("---")
st.markdown(
    "<p style='text-align:center; color:gray;'>Developed by Jahnavi | AI Fraud Detection System</p>",
    unsafe_allow_html=True
)