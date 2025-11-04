import requests
import streamlit as st
import pandas as pd

st.title("🌤️ Open-Meteo Interactive Weather Dashboard")
st.write("Enter latitude and longitude (for example: Seoul = 37.57, 126.98)")

lat = st.number_input("Latitude", value=37.57, format="%.4f")
lon = st.number_input("Longitude", value=126.98, format="%.4f")

if st.button("Get Weather"):
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": lat,
        "longitude": lon,
        "current_weather": True,
        "hourly": "temperature_2m"
    }

    res = requests.get(url, params=params)
    data = res.json()

    # 当前天气
    current = data.get("current_weather", {})
    st.subheader("🌡️ Current Weather")
    st.write(f"Temperature: {current.get('temperature', '–')} °C")
    st.write(f"Windspeed: {current.get('windspeed', '–')} m/s")

    # 未来 24 小时温度折线图
    hourly = data.get("hourly", {})
    df = pd.DataFrame({
        "time": hourly.get("time", []),
        "temperature (°C)": hourly.get("temperature_2m", [])
    })
    if not df.empty:
        st.subheader("📈 Temperature Forecast")
        st.line_chart(df.set_index("time"))
