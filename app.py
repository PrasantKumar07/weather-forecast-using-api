import streamlit as st
import requests

# API key
API_KEY = "110f97b288a00c195fd3b36b88e44df6"

st.title("🌦 Weather Forecast Application")

city = st.text_input("Enter City Name")

if st.button("Get Weather"):

    if city == "":
        st.warning("Please enter a city name")
    else:

        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

        response = requests.get(url)
        data = response.json()

        if response.status_code == 200:

            temp = data["main"]["temp"]
            humidity = data["main"]["humidity"]
            weather = data["weather"][0]["description"]
            wind = data["wind"]["speed"]

            st.subheader(f"Weather in {city}")

            st.write("🌡 Temperature:", temp, "°C")
            st.write("💧 Humidity:", humidity, "%")
            st.write("☁ Weather:", weather)
            st.write("🌬 Wind Speed:", wind, "m/s")

        else:
            st.error("City not found")