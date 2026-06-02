#!/usr/bin/env python3
"""Weather Bot - Get current weather for any city"""

import requests
import sys
import json

def get_weather(city):
    """Get weather data from wttr.in API"""
    try:
        url = f"https://wttr.in/{city}?format=j1"
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        current = data['current_condition'][0]
        location = data['nearest_area'][0]
        
        result = {
            "city": location['areaName'][0]['value'],
            "country": location['country'][0]['value'],
            "temp_c": current['temp_C'],
            "temp_f": current['temp_F'],
            "humidity": current['humidity'],
            "description": current['weatherDesc'][0]['value'],
            "wind_speed": current['windspeedKmph'],
            "feels_like": current['FeelsLikeC']
        }
        
        return result
    except Exception as e:
        return {"error": str(e)}

def format_weather(weather):
    """Format weather data for display"""
    if "error" in weather:
        return f"❌ Error: {weather['error']}"
    
    return f"""
🌤️ Weather in {weather['city']}, {weather['country']}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🌡️ Temperature: {weather['temp_c']}°C ({weather['temp_f']}°F)
🤔 Feels like: {weather['feels_like']}°C
💧 Humidity: {weather['humidity']}%
🌬️ Wind: {weather['wind_speed']} km/h
📝 Description: {weather['description']}
"""

def main():
    if len(sys.argv) < 2:
        print("Usage: weather.py <city>")
        print("Example: weather.py Seoul")
        return
    
    city = sys.argv[1]
    print(f"🔍 Fetching weather for {city}...")
    weather = get_weather(city)
    print(format_weather(weather))

if __name__ == "__main__":
    main()
