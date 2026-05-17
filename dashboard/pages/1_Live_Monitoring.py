import streamlit as st
import plotly.express as px
from utils import load_data
from utils import generate_alerts  

# 🔐 LOGIN PROTECTION
if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.warning("Please login to access this page")
    st.stop()

st.title("Live Monitoring")
st.caption("Real-time visualization of sensor data")

df = load_data()
alerts = generate_alerts(df)

for alert in alerts:
    if "Critical" in alert:
        st.error(alert)
    elif "Warning" in alert:
        st.warning(alert)

if df.empty:
    st.warning("No live data available")
else:

    # ✅ METRICS (RESTORED)
    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Temperature", round(df["temperature"].mean(), 2))
    col2.metric("Humidity", round(df["humidity"].mean(), 2))
    col3.metric("Occupancy", round(df["occupancy"].mean(), 2))
    col4.metric("Energy Usage", round(df["energy_usage"].mean(), 2))

    # 📈 GRAPH
    fig = px.line(df, y=["temperature", "humidity", "energy_usage"])
    st.plotly_chart(fig, use_container_width=True)

    latest = df.tail(1)

    if not latest.empty:
        row = latest.iloc[0]

        if row["energy_usage"] > 110:
            st.error("High energy usage detected")
        elif row["temperature"] > 33:
            st.warning("High temperature detected")
        else:
            st.success("System operating normally")

    st.subheader("Latest Readings")
    st.dataframe(df.tail(10))