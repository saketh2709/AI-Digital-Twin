import streamlit as st
import re

def init_auth():
    if "users" not in st.session_state:
        st.session_state.users = {}
    if "logged_in" not in st.session_state:
        st.session_state.logged_in = False
    if "user_email" not in st.session_state:
        st.session_state.user_email = ""

def validate_email(email):
    return "@" in email and "." in email

def validate_phone(phone):
    return phone.isdigit() and len(phone) == 10

def validate_dob(dob):
    pattern = r"\d{4}-\d{2}-\d{2}"
    return re.match(pattern, dob)

# REGISTER
def register():
    st.subheader("Register")

    name = st.text_input("Full Name", key="reg_name")
    email = st.text_input("Email", key="reg_email")
    phone = st.text_input("Phone Number", key="reg_phone")
    password = st.text_input("Password", type="password", key="reg_pass")

    if st.button("Create Account", key="reg_btn"):

        if not name or not email or not phone or not password:
            st.error("All fields are required")

        elif not validate_email(email):
            st.error("Invalid email format")

        elif not validate_phone(phone):
            st.error("Phone must contain exactly 10 digits")

        elif email in st.session_state.users:
            st.error("User already exists. Please login.")

        else:
            # 🆕 ADD USER BUILDING PROFILE
            st.session_state.users[email] = {
                "name": name,
                "password": password,
                "phone": phone,
                "dob": "",
                "building": f"Building_{len(st.session_state.users)+1}"
            }

            st.success("Registration successful. Please login.")

# LOGIN
def login():
    st.subheader("Login")

    email = st.text_input("Email", key="login_email")
    password = st.text_input("Password", type="password", key="login_pass")

    if st.button("Login", key="login_btn"):

        if email not in st.session_state.users:
            st.error("User not registered. Please register first.")

        else:
            user = st.session_state.users[email]

            if user["password"] == password:
                st.session_state.logged_in = True
                st.session_state.user_email = email
                st.success("Login successful")
                st.rerun()
            else:
                st.error("Incorrect password")