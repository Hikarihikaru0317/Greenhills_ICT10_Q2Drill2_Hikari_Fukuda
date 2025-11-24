# Working with weather dictionaries 
from pyscript import display

# 1. weather_today containing
weather_today = {
    'Location':'Manila',
    'temperature_c':'32',
    'humidity':'78',
    'condition':'Sunny',
} 
# 2. display the entire dictionary.
display(weather_today, target='output')

# 3. Access and display only the temperature
display("\n--- Temperature Only ---", target="output")
display(f"Temperature: {weather_today['temperature_c']}°C", target="output")

# 4. Update the "condition" to "Cloudy"
weather_today["condition"] = "Cloudy"

# 5. Add new key-value pair: "heat_index": 38
weather_today["heat_index"] = 38

# 6. Display the updated dictionary
display("\n=== Updated Weather Data ===", target="output")
display(weather_today, target="output")





