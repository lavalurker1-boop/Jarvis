import requests
from config import WEATHER_API_KEY, DEFAULT_CITY


def execute_weather_command(command):
    command = command.lower().strip()

    if "weather" not in command and "temperature" not in command:
        return None

    city = DEFAULT_CITY

    if "weather in " in command:
        city = command.split("weather in ", 1)[1].strip()

    elif "temperature in " in command:
        city = command.split("temperature in ", 1)[1].strip()

    url = (
        f"https://api.openweathermap.org/data/2.5/weather"
        f"?q={city}&appid={WEATHER_API_KEY}&units=metric"
    )

    try:
        response = requests.get(url, timeout=5)
        data = response.json()

       

        if response.status_code != 200:
            return "I couldn't find that city."

        temperature = data["main"]["temp"]
        feels_like = data["main"]["feels_like"]
        description = data["weather"][0]["description"]
        humidity = data["main"]["humidity"]
        wind = data["wind"]["speed"]

        return (
            f"In {city}, it is {temperature:.0f} degrees Celsius with {description}. "
            f"It feels like {feels_like:.0f} degrees. "
            f"Humidity is {humidity} percent and wind speed is {wind} meters per second."
        )

    except Exception as e:
        print("Weather Error:", e)
        return "I couldn't retrieve the weather right now."