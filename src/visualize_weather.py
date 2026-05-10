import json
import matplotlib.pyplot as plt

# Load weather data
with open("data/weather_data.json", "r") as file:
    data = json.load(file)

# Data
labels = ["Temperature", "Humidity", "Wind Speed"]
values = [
    data["temperature"],
    data["humidity"],
    data["wind_speed"]
]

# Create chart
plt.figure(figsize=(8, 5))

bars = plt.bar(labels, values)

# Labels
plt.title("Weather Analysis")
plt.ylabel("Values")

# Save chart
output_path = "images/weather_chart.png"

plt.savefig(output_path)

print(f"Chart saved successfully: {output_path}")

# Show chart
plt.show()