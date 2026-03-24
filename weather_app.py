import streamlit as st
import requests

API_KEY = "6db63259c32c90216a8d8fe31ec06e80"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

st.title("🌤️ Weather App")
st.write("Enter a city name to get the current weather.")

city = st.text_input("City name", placeholder="e.g. Paris, Tokyo, Marrakech")

if st.button("Get Weather"):
    if not city:
        st.warning("Please enter a city name.")
    else:
        params = {"q": city, "appid": API_KEY, "units": "metric"}
        response = requests.get(BASE_URL, params=params)
        data = response.json()

        if response.status_code != 200:
            st.error(f"Error: {data.get('message', 'Unknown error')}")
        else:
            temp = data["main"]["temp"]
            wind = data["wind"]["speed"]
            desc = data["weather"][0]["description"].capitalize()
            humidity = data["main"]["humidity"]

            st.success(f"Weather in **{city.title()}**")
            col1, col2, col3, col4 = st.columns(4)
            col1.metric("🌡️ Temp", f"{temp}°C")
            col2.metric("💨 Wind", f"{wind} m/s")
            col3.metric("💧 Humidity", f"{humidity}%")
            col4.metric("🌥️ Sky", desc)
