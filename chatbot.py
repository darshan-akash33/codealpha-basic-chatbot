import requests

# Replace with your own API key from https://openweathermap.org/api
API_KEY = "your_api_key_here"
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

def get_weather(city):
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"  # Celsius
    }
    response = requests.get(BASE_URL, params=params)
    if response.status_code == 200:
        data = response.json()
        main = data["main"]
        weather = data["weather"][0]["description"]
        temp = main["temp"]
        humidity = main["humidity"]
        print(f"\nWeather in {city}:")
        print(f"Temperature: {temp}°C")
        print(f"Humidity: {humidity}%")
        print(f"Condition: {weather}")
    else:
        print("City not found or API error.")

# Main program
print("Welcome to the Weather App!")
city = input("Enter city name: ")
get_weather(city)
