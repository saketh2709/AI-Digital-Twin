import streamlit as st
import plotly.express as px
from utils import load_data

# 🔐 LOGIN PROTECTION
if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.warning("Please login to access this page")
    st.stop()

st.title("Insights")
st.caption("System analytics, forecasting, and intelligent recommendations")

df = load_data()

if df.empty:
    st.warning("No data available")
else:

    # 📊 GRAPH 1
    st.subheader("Energy vs Occupancy")
    fig1 = px.scatter(df, x="occupancy", y="energy_usage", color="temperature")
    st.plotly_chart(fig1, use_container_width=True)

    # 📊 GRAPH 2
    st.subheader("Temperature Distribution")
    fig2 = px.histogram(df, x="temperature")
    st.plotly_chart(fig2, use_container_width=True)

    # 📊 GRAPH 3
    st.subheader("Energy Usage Distribution")
    fig3 = px.box(df, y="energy_usage")
    st.plotly_chart(fig3, use_container_width=True)

    # 📊 GRAPH 4
    st.subheader("System Trends Over Time")
    st.line_chart(df[["temperature", "energy_usage", "occupancy"]])

    # 🔮 FORECASTING (NEW)
    st.subheader("Energy Forecast (Next Steps)")

    last_values = df["energy_usage"].tail(5)

    if len(last_values) > 1:
        trend = last_values.diff().mean()
        current = last_values.iloc[-1]

        next_1 = current + trend
        next_2 = current + 2 * trend
        next_3 = current + 3 * trend

        col1, col2, col3 = st.columns(3)

        col1.metric("Next Step", round(next_1, 2))
        col2.metric("Next +2", round(next_2, 2))
        col3.metric("Next +3", round(next_3, 2))

    # 🧠 RECOMMENDATIONS
    st.subheader("Smart Recommendations")

    temp = df["temperature"].mean()
    energy = df["energy_usage"].mean()
    occ = df["occupancy"].mean()

    if energy > 100:
        st.error("Energy is high → Optimize system usage")

    if temp > 30:
        st.warning("Temperature is high → Improve cooling")

    if occ > 35:
        st.warning("High occupancy → Optimize space usage")

    if energy < 80 and temp < 28:
        st.success("System operating efficiently")