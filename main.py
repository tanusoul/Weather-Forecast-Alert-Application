import json
import pandas as pd
from datetime import datetime

# Load weather data
with open("data/weather_data.json", "r") as file:
    data = json.load(file)

city = data["city"]
temperature = data["temperature"]
humidity = data["humidity"]
weather = data["weather"]
wind_speed = data["wind_speed"]

print("\n========== WEATHER REPORT ==========")
print(f"City: {city}")
print(f"Temperature: {temperature}°C")
print(f"Humidity: {humidity}%")
print(f"Weather: {weather}")
print(f"Wind Speed: {wind_speed} m/s")

# Alerts
print("\n========== ALERTS ==========")

alerts = []

if temperature > 35:
    alerts.append("High Temperature Alert")

if humidity > 80:
    alerts.append("High Humidity Alert")

if "rain" in weather.lower():
    alerts.append("Rain Alert")

if wind_speed > 10:
    alerts.append("High Wind Alert")

if len(alerts) == 0:
    alerts.append("No Alerts")

for alert in alerts:
    print(alert)

# Create report data
report = {
    "Date": [datetime.now().strftime("%Y-%m-%d %H:%M:%S")],
    "City": [city],
    "Temperature": [temperature],
    "Humidity": [humidity],
    "Weather": [weather],
    "Wind Speed": [wind_speed],
    "Alerts": [", ".join(alerts)]
}

# Convert to DataFrame
df = pd.DataFrame(report)

# Save CSV
output_file = "reports/weather_report.csv"

df.to_csv(output_file, index=False)

print(f"\nReport saved successfully: {output_file}")