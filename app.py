import streamlit as st
import json
import os

st.set_page_config(page_title="Login | Fraud Detection", page_icon="💳", layout="centered")

# ---------------- SESSION INIT ----------------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

# ✅ ADD THIS (IMPORTANT)
if "username" not in st.session_state:
    st.session_state.username = ""

# ---------------- FILE SETUP ----------------
USER_FILE = "users.json"

def load_users():
    if os.path.exists(USER_FILE):
        with open(USER_FILE, "r") as f:
            return json.load(f)
    return {}

def save_user(username, password):
    users = load_users()
    users[username] = password
    with open(USER_FILE, "w") as f:
        json.dump(users, f)

# ---------------- PAGE TOGGLE ----------------
page = st.radio("", ["Login", "Sign Up"], horizontal=True)

# ---------------- UI HEADER ----------------
st.markdown("""
<div style="
    max-width: 400px;
    margin: auto;
    padding: 40px;
    background-color: #f0f2f6;
    border-radius: 20px;
    box-shadow: 0 6px 12px rgba(0,0,0,0.3);
    text-align: center;
">
<h1 style="color:#4B0082;">🔐 {}</h1>
<p style="color:#555;">Credit Card Fraud Detection System</p>
</div>
""".format(page), unsafe_allow_html=True)

# ---------------- LOGIN ----------------
if page == "Login" and not st.session_state.logged_in:

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        users = load_users()

        if username in users and users[username] == password:
            st.session_state.logged_in = True
            st.session_state.username = username   # ✅ THIS FIXES YOUR ISSUE
            st.success("✅ Login successful! Redirecting...")
            st.rerun()
        else:
            st.error("❌ Invalid username or password")

# ---------------- SIGNUP ----------------
elif page == "Sign Up":

    new_user = st.text_input("Create Username")
    new_pass = st.text_input("Create Password", type="password")
    confirm_pass = st.text_input("Confirm Password", type="password")

    if st.button("Create Account"):
        users = load_users()

        if new_user in users:
            st.warning("⚠ Username already exists")
        elif new_pass != confirm_pass:
            st.error("❌ Passwords do not match")
        elif new_user == "" or new_pass == "":
            st.error("❌ Fields cannot be empty")
        else:
            save_user(new_user, new_pass)
            st.success("✅ Account created successfully! You can now login")

# ---------------- AFTER LOGIN ----------------
elif st.session_state.logged_in:
    st.success(f"✅ You are already logged in as {st.session_state.username}")
    st.info("👉 Use the sidebar to navigate to Dashboard, History, and other pages.")

# ---------------- FOOTER ----------------
st.markdown("---")
st.markdown(
    "<p style='text-align:center; color:gray;'>AI Fraud Detection System | Developed by Jahnavi</p>",
    unsafe_allow_html=True
)