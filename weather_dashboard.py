import requests
import json
import time
from datetime import datetime

class WeatherDashboard:
    def __init__(self, api_key):
        self.api_key = api_key
        self.cache = {}

    def fetch_weather(self, city):
        if city in self.cache and (time.time() - self.cache[city]['time'] < 3600):  # Cache for 1 hour
            return self.cache[city]['data']

        url = f'http://api.openweathermap.org/data/2.5/weather?q={city}&appid={self.api_key}&units=metric'
        response = requests.get(url)

        if response.status_code == 200:
            data = response.json()
            self.cache[city] = {'data': data, 'time': time.time()}
            return data
        else:
            print(f'Error fetching weather data: {response.status_code}')
            return None

    def display_weather(self, city):
        data = self.fetch_weather(city)
        if data:
            temperature = data['main']['temp']
            weather_description = data['weather'][0]['description']
            print(f'Current temperature in {city}: {temperature}°C, {weather_description}')
        else:
            print('Could not retrieve weather data.')

    def convert_temperature(self, temperature, to_unit):
        if to_unit.lower() == 'f':
            return (temperature * 9/5) + 32
        return temperature

    def run(self):
        city = input('Enter city name: ')
        self.display_weather(city)
        temp_unit = input('Convert temperature to (C/F): ')
        if temp_unit.upper() in ['C', 'F']:
            temperature = self.fetch_weather(city)['main']['temp']
            converted_temp = self.convert_temperature(temperature, temp_unit)
            print(f'Temperature in {temp_unit}: {converted_temp}°{temp_unit}')
        else:
            print('Invalid temperature unit.')

if __name__ == '__main__':
    api_key = 'YOUR_API_KEY'
    dashboard = WeatherDashboard(api_key)
    dashboard.run()