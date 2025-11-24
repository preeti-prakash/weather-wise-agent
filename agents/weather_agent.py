from tools.weather_tool import get_weather


class WeatherAgent:
    def get_weather(self, city):
        return get_weather(city)
