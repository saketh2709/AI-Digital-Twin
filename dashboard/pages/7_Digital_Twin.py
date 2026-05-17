import streamlit as st
from utils import load_data

# 🔐 LOGIN PROTECTION
if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.warning("Please login to access this page")
    st.stop()

st.title("Digital Twin View")
st.caption("Floor-wise and room-wise virtual building representation")

df = load_data()

if df.empty:
    st.warning("No data available")
else:

    latest = df.tail(1).iloc[0]

    # 🏢 FLOOR SELECTION
    floors = ["Floor 1", "Floor 2", "Floor 3"]
    selected_floor = st.selectbox("Select Floor", floors)

    # 🧠 ROOM SIMULATION PER FLOOR (SAFE)
    base_temp = latest["temperature"]
    base_energy = latest["energy_usage"]

    rooms = {
        "Floor 1": [
            {"name": "Room 101", "temp": base_temp - 2, "energy": base_energy - 10},
            {"name": "Room 102", "temp": base_temp, "energy": base_energy},
            {"name": "Room 103", "temp": base_temp + 2, "energy": base_energy + 5},
        ],
        "Floor 2": [
            {"name": "Room 201", "temp": base_temp - 1, "energy": base_energy - 5},
            {"name": "Room 202", "temp": base_temp + 3, "energy": base_energy + 15},
            {"name": "Room 203", "temp": base_temp, "energy": base_energy + 2},
        ],
        "Floor 3": [
            {"name": "Room 301", "temp": base_temp - 3, "energy": base_energy - 8},
            {"name": "Room 302", "temp": base_temp + 1, "energy": base_energy + 6},
            {"name": "Room 303", "temp": base_temp + 4, "energy": base_energy + 12},
        ],
    }

    # 🎨 STYLE
    st.markdown("""
    <style>
    .room-box {
        padding: 20px;
        border-radius: 12px;
        text-align: center;
        font-weight: bold;
        margin: 10px;
        color: white;
    }
    </style>
    """, unsafe_allow_html=True)

    st.subheader(f"{selected_floor} Overview")

    cols = st.columns(3)

    for i, room in enumerate(rooms[selected_floor]):

        # STATUS LOGIC
        if room["energy"] > 110 or room["temp"] > 33:
            color = "#7f1d1d"
            status = "Critical"
        elif room["energy"] > 90:
            color = "#78350f"
            status = "Moderate"
        else:
            color = "#064e3b"
            status = "Normal"

        with cols[i % 3]:
            st.markdown(f"""
            <div class="room-box" style="background-color:{color}">
                {room['name']} <br><br>
                Temp: {round(room['temp'],2)} <br>
                Energy: {round(room['energy'],2)} <br><br>
                Status: {status}
            </div>
            """, unsafe_allow_html=True)