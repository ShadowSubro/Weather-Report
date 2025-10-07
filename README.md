# 🌤 Weather Report CLI

A simple Python command-line tool to check the current weather of any city using the **OpenWeatherMap API**.  
It displays temperature, humidity, and conditions with colorful icons for a better experience.

---

## 🚀 Features
- Get real-time weather information for any city.
- Shows:
  - Weather condition with an icon (☀ ☁ 🌧 ❄ 🌫 etc.)
  - Temperature (with "feels like" value).
  - Humidity percentage.
- Colorful output in the terminal using `colorama`.
- Handles invalid city names gracefully.

---

## 📦 Requirements
Install dependencies using:

```bash
pip install -r requirements.txt
```

Dependencies:
- `requests`
- `colorama`

---

## ⚙️ Setup & Usage

1. Clone this repository:
   ```bash
   git clone https://github.com/your-username/your-repo-name.git
   cd your-repo-name
   ```

2. Open `weather_report.py` and replace the `API_KEY` with your own [OpenWeatherMap API key](https://openweathermap.org/api).

   ```python
   API_KEY = "your_api_key_here"
   ```

3. Run the script:
   ```bash
   python weather_report.py
   ```

4. Enter the city name when prompted:
   ```
   Enter city name: New Delhi
   ```

   Example output:
   ```
   Weather in New Delhi:
   ☁ Overcast clouds
   🌡 Temperature: 30°C (feels like 32°C)
   💧 Humidity: 65%
   ```

---

## 🛠 Example

```
Enter city name: London

Weather in London:
☀ Clear sky
🌡 Temperature: 18°C (feels like 17°C)
💧 Humidity: 52%
```

---

## ❌ Errors
If the city is invalid or the API fails, you’ll see:
```
❌ City not found or API error!
```

---

## 📜 License
This project is for educational purposes. Feel free to modify and use it.

---
