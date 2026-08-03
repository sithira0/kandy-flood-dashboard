import requests
import sys

def get_weather(city_name, api_key):
    """
    Fetch current weather data for a given city from OpenWeatherMap API.
    """
    base_url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        'q': city_name,
        'appid': api_key,
        'units': 'metric'  # Fetch temperature in Celsius
    }
    
    try:
        response = requests.get(base_url, params=params)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.HTTPError as http_err:
        print(f"HTTP error occurred: {http_err}")
    except Exception as err:
        print(f"An error occurred: {err}")
    return None

def display_weather(data):
    """
    Format and print the extracted weather details to the console.
    """
    if not data:
        print("No data available to display.")
        return

    city = data.get('name')
    country = data.get('sys', {}).get('country')
    temp = data.get('main', {}).get('temp')
    feels_like = data.get('main', {}).get('feels_like')
    humidity = data.get('main', {}).get('humidity')
    weather_desc = data.get('weather', [{}])[0].get('description')

    print("\n" + "="*30)
    print(f"Weather in {city}, {country}")
    print("="*30)
    print(f"Temperature : {temp}°C")
    print(f"Feels Like  : {feels_like}°C")
    print(f"Humidity    : {humidity}%")
    print(f"Condition   : {weather_desc.capitalize()}")
    print("="*30 + "\n")

if __name__ == "__main__":
    # Replace this placeholder with your actual OpenWeatherMap API key
    API_KEY = "YOUR_API_KEY"
    
    if API_KEY == "YOUR_API_KEY":
        print("Please configure your OpenWeatherMap API key first.")
        sys.exit(1)
        
    city = input("Enter city name: ").strip()
    
    if city:
        print(f"Fetching weather details for {city}...")
        weather_data = get_weather(city, API_KEY)
        display_weather(weather_data)
    else:
        print("City name cannot be blank.")