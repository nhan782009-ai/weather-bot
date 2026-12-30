import os
import requests
from datetime import datetime, timezone, timedelta

WEBHOOK_URL = os.environ["DISCORD_WEBHOOK_URL"]

# Tọa độ TP. Hồ Chí Minh
LAT = 10.8231
LON = 106.6297

params = {
    "latitude": LAT,
    "longitude": LON,
    "daily": "weather_code,temperature_2m_max,temperature_2m_min,precipitation_probability_max",
    "timezone": "Asia/Ho_Chi_Minh",
    "forecast_days": 1
}

WEATHER_DESC = {
    0: "Trời quang mây ☀️",
    1: "Ít mây 🌤️",
    2: "Có mây rải rác ⛅",
    3: "Nhiều mây ☁️",
    45: "Có sương mù 🌫️",
    48: "Sương mù dày 🌫️",
    51: "Mưa phùn nhẹ 🌦️",
    53: "Mưa phùn vừa 🌦️",
    55: "Mưa phùn dày 🌧️",
    61: "Mưa nhỏ 🌦️",
    63: "Mưa vừa 🌧️",
    65: "Mưa to ⛈️",
    80: "Mưa rào nhẹ 🌦️",
    81: "Mưa rào vừa 🌧️",
    82: "Mưa rào lớn ⛈️",
    95: "Có dông ⛈️",
    96: "Dông kèm mưa đá ⛈️",
    99: "Dông mạnh kèm mưa đá ⛈️",
}

host = "api" + "." + "open" + "-" + "meteo" + "." + "com"
url = "https://" + host + "/v1/forecast"

res = requests.get(url, params=params, timeout=15).json()
daily = res["daily"]

code = daily["weather_code"][0]
t_min = daily["temperature_2m_min"][0]
t_max = daily["temperature_2m_max"][0]
rain_prob = daily["precipitation_probability_max"][0]

vn_now = datetime.now(timezone(timedelta(hours=7)))
date_str = vn_now.strftime("%d/%m/%Y")
desc = WEATHER_DESC.get(code, "Thời tiết biến đổi 🌤️")

message = (
    f"📅 **Dự báo thời tiết TP. Hồ Chí Minh ({date_str})**\n"
    f"• **Tình trạng:** {desc}\n"
    f"• **Nhiệt độ:** {t_min}°C – {t_max}°C\n"
    f"• **Khả năng mưa:** {rain_prob}%"
)

resp = requests.post(WEBHOOK_URL, json={"content": message}, timeout=15)
resp.raise_for_status()
