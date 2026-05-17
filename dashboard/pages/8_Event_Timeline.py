import streamlit as st
from utils import load_data
import joblib
from datetime import datetime

# 🔐 LOGIN PROTECTION
if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.warning("Please login to access this page")
    st.stop()

st.title("Event Timeline")
st.caption("Chronological system events and alerts")

df = load_data()

# LOAD ANOMALY MODEL
try:
    anomaly_model = joblib.load("models/anomaly_model.pkl")
except:
    anomaly_model = None

if df.empty:
    st.warning("No data available")
else:

    df = df.tail(30).copy()  # last 30 events

    events = []

    # 🔥 GENERATE EVENTS
    for _, row in df.iterrows():

        time = row.get("timestamp", datetime.now())

        # ENERGY EVENT
        if row["energy_usage"] > 110:
            events.append((time, "High energy usage detected"))

        # TEMPERATURE EVENT
        elif row["temperature"] > 33:
            events.append((time, "High temperature detected"))

        # ANOMALY EVENT
        if anomaly_model:
            X = [[
                row["temperature"],
                row["humidity"],
                row["occupancy"],
                row["energy_usage"]
            ]]
            pred = anomaly_model.predict(X)[0]

            if pred == -1:
                events.append((time, "Anomaly detected"))

        # NORMAL EVENT
        if row["energy_usage"] < 90 and row["temperature"] < 30:
            events.append((time, "System stable"))

    # SORT EVENTS (LATEST FIRST)
    events = sorted(events, key=lambda x: x[0], reverse=True)

    # DISPLAY
    st.subheader("Recent Events")

    for time, msg in events[:20]:
        st.markdown(f"**{time}** → {msg}")