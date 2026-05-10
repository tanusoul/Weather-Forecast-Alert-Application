import streamlit as st
import json
import pandas as pd

# Page setup
st.set_page_config(page_title="Weather Forecast & Alert App")

st.title("Weather Forecast & Alert Application")

# Load weather data
with open("data/weather_data.json", "r") as file:
    weather_data = json.load(file)

# Extract city names
cities = [item["city"] for item in weather_data]

# City selection
selected_city = st.selectbox("Select a City", cities)

# Find selected city data
city_data = next(
    (item for item in weather_data if item["city"] == selected_city),
    None
)

# Display data
if city_data:

    temperature = city_data["temperature"]
    humidity = city_data["humidity"]
    weather = city_data["weather"]
    wind_speed = city_data["wind_speed"]

    st.subheader(f"Current Weather in {selected_city}")

    st.write(f"Temperature: {temperature} °C")
    st.write(f"Humidity: {humidity}%")
    st.write(f"Weather Condition: {weather}")
    st.write(f"Wind Speed: {wind_speed} m/s")

    # Alerts
    st.subheader("Weather Alerts")

    alerts = []

    if temperature > 35:
        alerts.append("High Temperature Alert")

    if humidity > 80:
        alerts.append("High Humidity Alert")

    if "rain" in weather.lower():
        alerts.append("Rain Alert")

    if "storm" in weather.lower():
        alerts.append("Storm Alert")

    if wind_speed > 10:
        alerts.append("High Wind Alert")

    if len(alerts) == 0:
        st.success("No Alerts")
    else:
        for alert in alerts:
            st.error(alert)

    # Visualization
    st.subheader("Weather Visualization")

    chart_data = pd.DataFrame({
        "Parameter": ["Temperature", "Humidity", "Wind Speed"],
        "Value": [temperature, humidity, wind_speed]
    })

    st.bar_chart(chart_data.set_index("Parameter"))

    # Raw JSON
    st.subheader("Raw Weather Data")
    st.json(city_data)