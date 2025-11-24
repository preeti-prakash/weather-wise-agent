import os
import requests
from dotenv import load_dotenv
load_dotenv(override=True)


def get_weather(city: str) -> dict:
    api_key = os.getenv("WEATHER_API_KEY")
    if not api_key:
        return {"error": "Weather API key not set"}

    try:
        url = "https://api.weatherapi.com/v1/current.json"
        params = {"key": api_key, "q": city}
        resp = requests.get(url, params=params, timeout=10).json()

        if "error" in resp:
            return {"error": resp["error"]["message"]}

        weather_text = f"{resp['current']['condition']['text']}, {resp['current']['temp_c']}°C"
        return {"weather": weather_text}
    except Exception as e:
        return {"error": str(e)}
