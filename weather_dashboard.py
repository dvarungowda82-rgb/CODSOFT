# Enhanced OpenWeatherMap One Call API v3.0 Integration

import requests

class WeatherDashboard:
    def __init__(self, api_key, latitude, longitude):
        self.api_key = api_key
        self.latitude = latitude
        self.longitude = longitude
        self.weather_data = None
        self.alerts = None

    def fetch_weather_data(self):
        url = f'https://api.openweathermap.org/data/2.5/onecall?lat={self.latitude}&lon={self.longitude}&exclude=minutely,hourly&appid={self.api_key}'
        response = requests.get(url)
        if response.status_code == 200:
            self.weather_data = response.json()
            self.alerts = self.weather_data.get('alerts', [])
        else:
            print(f'Error fetching weather data: {response.status_code}')

    def display_weather_info(self):
        if self.weather_data:
            print(f"Current Temperature: {self.weather_data['current']['temp']} K")
            print(f"Weather Description: {self.weather_data['current']['weather'][0]['description']}")
            if self.alerts:
                for alert in self.alerts:
                    print(f"Alert: {alert['description']}")
        else:
            print('No weather data available.')

# Usage
if __name__ == '__main__':
    latitude = YOUR_LATITUDE_HERE
    longitude = YOUR_LONGITUDE_HERE
    api_key = 'YOUR_API_KEY_HERE'
    weather_dashboard = WeatherDashboard(api_key, latitude, longitude)
    weather_dashboard.fetch_weather_data()
    weather_dashboard.display_weather_info()