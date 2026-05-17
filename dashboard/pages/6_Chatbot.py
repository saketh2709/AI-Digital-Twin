import streamlit as st
from utils import load_data, compute_health_score
import joblib

# LOGIN PROTECTION
if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.warning("Please login to access this page")
    st.stop()

st.title("AI Assistant")
st.caption("Ask questions and get intelligent recommendations")

df = load_data()

# LOAD MODEL
try:
    anomaly_model = joblib.load("models/anomaly_model.pkl")
except:
    anomaly_model = None

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# 🔥 RECOMMENDATION LOGIC
def generate_recommendation(df):

    temp = df["temperature"].mean()
    energy = df["energy_usage"].mean()
    occ = df["occupancy"].mean()

    recommendations = []

    if energy > 100:
        recommendations.append("Energy usage is high. Consider optimizing cooling systems.")

    if temp > 30:
        recommendations.append("Temperature is high. Improve ventilation or cooling.")

    if occ > 35:
        recommendations.append("High occupancy detected. Optimize space utilization.")

    if not recommendations:
        return "System is operating efficiently."

    return " ".join(recommendations)

# RESPONSE FUNCTION
def generate_response(query, df):

    query = query.lower()

    if df.empty:
        return "No data available."

    if "recommend" in query or "suggest" in query:
        return generate_recommendation(df)

    if "temperature" in query:
        return f"Average temperature is {round(df['temperature'].mean(),2)}"

    if "energy" in query:
        return f"Average energy usage is {round(df['energy_usage'].mean(),2)}"

    if "occupancy" in query:
        return f"Average occupancy is {round(df['occupancy'].mean(),2)}"

    if "health" in query:
        return f"Health score is {compute_health_score(df)}"

    if "anomaly" in query:
        if anomaly_model:
            X = df[["temperature","humidity","occupancy","energy_usage"]]
            preds = anomaly_model.predict(X)
            return f"Total anomalies detected: {(preds==-1).sum()}"
        return "Anomaly model not available"

    return "Try asking for recommendations, anomalies, or system status."

# UI
user_input = st.text_input("Ask something", key="chat_input")

if st.button("Send", key="chat_send"):
    if user_input:
        response = generate_response(user_input, df)

        st.session_state.chat_history.append(("You", user_input))
        st.session_state.chat_history.append(("AI", response))

# DISPLAY
for sender, msg in st.session_state.chat_history:
    if sender == "You":
        st.markdown(f"**You:** {msg}")
    else:
        st.markdown(f"**AI:** {msg}")