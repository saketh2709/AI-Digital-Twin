import streamlit as st
from auth import init_auth, login, register
from utils import load_data, compute_health_score, generate_alerts

st.set_page_config(page_title="AI Digital Twin", layout="wide")

init_auth()

# Hide sidebar before login
if not st.session_state.logged_in:
    st.markdown("""
        <style>
        [data-testid="stSidebar"] {display: none;}
        </style>
    """, unsafe_allow_html=True)

# LOGIN SCREEN
if not st.session_state.logged_in:

    st.title("Smart Building AI Digital Twin")
    st.caption("Intelligent monitoring and prediction system")

    st.info("Monitor smarter. Predict faster. Optimize continuously.")

    tab1, tab2 = st.tabs(["Login", "Register"])

    with tab1:
        login()

    with tab2:
        register()

# MAIN APP
else:
    user = st.session_state.users[st.session_state.user_email]

    st.title("Dashboard")
    st.caption(f"Viewing data for {user['building']}")

    st.success(f"Logged in as {st.session_state.user_email}")

    if st.button("Logout"):
        st.session_state.logged_in = False
        st.session_state.user_email = ""
        st.rerun()

    df = load_data()

    if df.empty:
        st.warning("No data found")
    else:
        health = compute_health_score(df)

        # 🔥 ALERT PANEL (NEW)
        alerts = generate_alerts(df)

        st.subheader("Live Alerts")

        for alert in alerts:
            if "Critical" in alert:
                st.error(alert)
            elif "Warning" in alert:
                st.warning(alert)
            else:
                st.success(alert)

        # METRICS
        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Temperature", round(df["temperature"].mean(),2))
        col2.metric("Energy", round(df["energy_usage"].mean(),2))
        col3.metric("Occupancy", round(df["occupancy"].mean(),2))
        col4.metric("Health Score", health)