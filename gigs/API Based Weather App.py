import requests

def get_weather(city, api_key="your_api_key_here"):
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    response = requests.get(url)
    
    if response.status_code == 200:
        data = response.json()
        weather = {"city": data["name"],"temperature": data["main"]["temp"],"description": data["weather"][0]["description"],"humidity": data["main"]["humidity"],"wind_speed": data["wind"]["speed"]}
        with open("weather_report.txt", "w") as f:
            for key, value in weather.items():
                f.write(f"{key}: {value}\n")
        return weather
    else:
        return {"error": "City not found or API error."}

if __name__ == "__main__":
    city = input("Enter city name: ")
    api_key = "873896fbd98be71b6548cb5dbfed7706"
    print(get_weather(city, api_key))