import streamlit as st
from auth import validate_phone, validate_dob

# 🔐 LOGIN PROTECTION
if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.warning("Please login to access this page")
    st.stop()

st.title("Profile")

user = st.session_state.users[st.session_state.user_email]

phone = st.text_input("Phone Number", user["phone"])
dob = st.text_input("Date of Birth (YYYY-MM-DD)", user["dob"])

if st.button("Update Profile"):
    if not validate_phone(phone):
        st.error("Phone must be exactly 10 digits")
    elif not validate_dob(dob):
        st.error("DOB must be YYYY-MM-DD format")
    else:
        user["phone"] = phone
        user["dob"] = dob
        st.success("Profile updated successfully")

# LOGOUT
if st.button("Logout"):
    st.session_state.logged_in = False
    st.session_state.user_email = ""
    st.rerun()