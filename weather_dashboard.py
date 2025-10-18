# weather_dashboard.py

import requests
from datetime import datetime, timedelta
import matplotlib.pyplot as plt
import seaborn as sns

class WeatherDashboard:
    def __init__(self, api_key):
        self.api_key = api_key

    def get_weather(self, city):
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={self.api_key}&units=metric"
        response = requests.get(url)
        data = response.json()

        if data['cod'] == 200:
            weather = {
                'city': data['name'],
                'coord': data['coord'],
                'temperature': data['main']['temp'],
                'feels_like': data['main']['feels_like'],
                'temp_min': data['main']['temp_min'],
                'temp_max': data['main']['temp_max'],
                'description': data['weather'][0]['description'],
                'humidity': data['main']['humidity'],
                'pressure': data['main']['pressure'],
                'sea_level': data['main'].get('sea_level'),
                'grnd_level': data['main'].get('grnd_level'),
                'wind_speed': data['wind']['speed'],
                'wind_deg': data['wind']['deg'],
                'wind_gust': data['wind'].get('gust'),
                'cloudiness': data['clouds']['all'],
                'visibility': data['visibility'],
                'rain_1h': data['rain'].get('1h') if 'rain' in data else None,
                'rain_3h': data['rain'].get('3h') if 'rain' in data else None,
                'snow_1h': data['snow'].get('1h') if 'snow' in data else None,
                'snow_3h': data['snow'].get('3h') if 'snow' in data else None,
                'sunrise': data['sys']['sunrise'],
                'sunset': data['sys']['sunset'],
                'timezone': data['timezone']
            }
            return weather
        else:
            return None

    def get_forecast(self, city):
        url = f"http://api.openweathermap.org/data/2.5/forecast?q={city}&appid={self.api_key}&units=metric"
        response = requests.get(url)
        data = response.json()
        return data

    def get_air_pollution(self, lat, lon):
        url = f"http://api.openweathermap.org/data/2.5/air_pollution?lat={lat}&lon={lon}&appid={self.api_key}"
        response = requests.get(url)
        data = response.json()
        return data

    @staticmethod
    def format_time(timestamp, timezone):
        utc_time = datetime.utcfromtimestamp(timestamp)
        local_time = utc_time + timedelta(seconds=timezone)
        return local_time.strftime('%Y-%m-%d %H:%M:%S')


