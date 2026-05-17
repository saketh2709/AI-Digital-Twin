import streamlit as st
import joblib
from utils import load_data

# LOGIN PROTECTION
if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.warning("Please login to access this page")
    st.stop()

st.title("Anomaly Detection")
st.caption("Detect abnormal patterns and get recommendations")

df = load_data()

if df.empty:
    st.warning("No data available")
else:
    model = joblib.load("models/anomaly_model.pkl")

    X = df[["temperature","humidity","occupancy","energy_usage"]]
    df["anomaly"] = model.predict(X)

    anomalies = df[df["anomaly"] == -1]

    st.metric("Total Anomalies", len(anomalies))

    st.subheader("Recommendations")

    if len(anomalies) > 0:

        for _, row in anomalies.tail(5).iterrows():

            if row["energy_usage"] > 110:
                st.error("High energy spike → Reduce energy load")

            elif row["temperature"] > 33:
                st.warning("High temperature → Improve cooling")

            else:
                st.info("Unusual pattern → Monitor system")

    else:
        st.success("No anomalies detected. System stable.")

    st.dataframe(df.tail(20))