import streamlit as st
import requests

st.title("🌦 Simple Weather App")

city = st.text_input("Enter a city:", "London")

if st.button("Get Weather"):
    with st.spinner("Fetching weather data..."):
        url = f"https://wttr.in/{city}?format=j1"
        data = requests.get(url).json()
        current = data["current_condition"][0]

    st.success("Weather data loaded!")
    st.write(f"**Temperature:** {current['temp_C']}°C")
    st.write(f"**Condition:** {current['weatherDesc'][0]['value']}")
