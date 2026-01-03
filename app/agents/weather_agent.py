import requests
import os

API_KEY = "3a481d031033ce109202caa9fc192126"

def get_weather(city):
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    res = requests.get(url).json()
    temp = res["main"]["temp"]
    desc = res["weather"][0]["description"]
    return f"Temperature: {temp}°C, Weather: {desc}"

def is_weather_good(city):
    weather = get_weather(city)
    return "good" if "rain" not in weather.lower() else "bad"
