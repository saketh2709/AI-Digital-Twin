import streamlit as st
import joblib
import pandas as pd

# 🔐 LOGIN PROTECTION
if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.warning("Please login to access this page")
    st.stop()

st.title("Energy Prediction")
st.caption("Predict energy usage based on environmental conditions")

model = joblib.load("models/energy_model.pkl")

temperature = st.slider("Temperature", 15, 40, 25)
humidity = st.slider("Humidity", 20, 100, 60)
occupancy = st.slider("Occupancy", 0, 50, 20)

input_df = pd.DataFrame(
    [[temperature, humidity, occupancy]],
    columns=["temperature", "humidity", "occupancy"]
)

prediction = model.predict(input_df)

# 🎯 PROFESSIONAL CENTERED OUTPUT
st.markdown("""
<style>
.output-box {
    display: flex;
    justify-content: center;
    align-items: center;
    height: 120px;
    border-radius: 12px;
    background-color: #111827;
    font-size: 28px;
    font-weight: bold;
    text-align: center;
    margin-top: 20px;
}
</style>
""", unsafe_allow_html=True)

st.markdown(f"""
<div class="output-box">
Output: {round(prediction[0],2)}
</div>
""", unsafe_allow_html=True)