#Example 1: This example searches OpenWeather for current weather information. Save the file as weather_api.py

import requests
import streamlit as st
#API_KEY = "a845ddabf172be0bd5398dc1c2426f6b"
API_KEY = st.secrets["OPENWEATHER_API_KEY"]
GEOCODING_URL = "https://api.openweathermap.org/geo/1.0/direct"
WEATHER_URL = "https://api.openweathermap.org/data/2.5/weather"


# Function 1: Search for weather information
def search_weather(location):
    geocoding_params = {
        "q": location,
        "limit": 1,
        "appid": API_KEY
    }

    response = requests.get(GEOCODING_URL, params=geocoding_params, timeout=10)
    response.raise_for_status()

    results = response.json()

    if results:
        location_result = results[0]

        latitude = location_result["lat"]
        longitude = location_result["lon"]

        weather_params = {
            "lat": latitude,
            "lon": longitude,
            "appid": API_KEY,
            "units": "imperial"
        }

        response = requests.get(WEATHER_URL, params=weather_params, timeout=10)
        response.raise_for_status()

        weather = response.json()

        return weather

    else:
        return None


# Function 2: Display the results
def display_results(weather):

    if weather:
        location = weather["name"]
        country = weather["sys"]["country"]
        description = weather["weather"][0]["description"]
        temperature = weather["main"]["temp"]
        feels_like = weather["main"]["feels_like"]
        minimum_temperature = weather["main"]["temp_min"]
        maximum_temperature = weather["main"]["temp_max"]
        humidity = weather["main"]["humidity"]
        wind_speed = weather["wind"]["speed"]

        # Perform numerical data analysis
        temperature_spread = round(maximum_temperature - minimum_temperature, 2)

        print("Location:", location)
        print("Country:", country)
        print("Weather Description:", description)
        print("Current Temperature:", temperature)
        print("Feels Like:", feels_like)
        print("Minimum Temperature:", minimum_temperature)
        print("Maximum Temperature:", maximum_temperature)
        print("Humidity:", humidity)
        print("Wind Speed:", wind_speed)
        print("Current Observed Temperature Spread:", temperature_spread)

        #Convert the results above to a string
        # so the chatbot can display more meaningful results to the user
        weather_info = (
            f"### 🌤 {location}, {country}\n\n"
            f"**Weather Description:** {description}\n\n"
            f"**Current Temperature:** {temperature}°F\n\n"
            f"**Feels Like:** {feels_like}°F\n\n"
            f"**Minimum Temperature:** {minimum_temperature}°F\n\n"
            f"**Maximum Temperature:** {maximum_temperature}°F\n\n"
            f"**Humidity:** {humidity}%\n\n"
            f"**Wind Speed:** {wind_speed} mph\n\n"
            f"**Current Observed Temperature Spread:** {temperature_spread}°F"
        )

        return weather_info

    else:
        return "Location not found"

#Testing Purposes
#These are for testing just to make sure I did not make any function set up error
#location = "Sacramento"
#weather_info = search_weather(location)
# Call function 2
#display_results(weather_info)