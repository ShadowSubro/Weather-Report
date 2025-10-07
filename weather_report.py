import requests
from colorama import Fore, Style, init

# Initialize colorama
init(autoreset=True)

API_KEY = "042fcfd191d697dce1e3b0c5faa76663"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

# Weather condition → icons
weather_icons = {
    "clear": "☀",
    "clouds": "☁",
    "rain": "🌧",
    "drizzle": "🌦",
    "thunderstorm": "⛈",
    "snow": "❄",
    "mist": "🌫",
    "fog": "🌫",
    "haze": "🌫"
}

city = input("Enter city name: ")

url = f"{BASE_URL}?q={city}&appid={API_KEY}&units=metric"
response = requests.get(url)

if response.status_code == 200:
    data = response.json()
    main = data["main"]
    weather = data["weather"][0]

    temp = main["temp"]
    feels_like = main["feels_like"]
    humidity = main["humidity"]
    description = weather["description"].capitalize()
    condition = weather["main"].lower()

    # Pick weather icon
    icon = weather_icons.get(condition, "🌍")

    print(f"\n{Fore.CYAN}Weather in {city}:{Style.RESET_ALL}")
    print(f"{Fore.YELLOW}{icon} {description}{Style.RESET_ALL}")
    print(f"{Fore.GREEN}🌡 Temperature: {temp}°C (feels like {feels_like}°C)")
    print(f"{Fore.BLUE}💧 Humidity: {humidity}%{Style.RESET_ALL}")

else:
    print(Fore.RED + "❌ City not found or API error!" + Style.RESET_ALL)
