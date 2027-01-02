import os
import requests
from datetime import datetime, timezone, timedelta

WEBHOOK_URL = os.environ["DISCORD_WEBHOOK_URL"]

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

# Danh sách 3 khu vực kèm mã màu viền riêng cho từng khung
LOCATIONS = [
    {"name": "🏔️ Mang Yang, Gia Lai", "lat": 14.0333, "lon": 108.3167, "color": 3066993},   # Xanh lá
    {"name": "🏙️ TP. Hồ Chí Minh", "lat": 10.8231, "lon": 106.6297, "color": 3447003},     # Xanh dương
    {"name": "🌲 Lâm Đồng (Đà Lạt)", "lat": 11.9404, "lon": 108.4583, "color": 10181046},  # Tím
]

host = "api" + "." + "open" + "-" + "meteo" + "." + "com"
url = "https://" + host + "/v1/forecast"

vn_now = datetime.now(timezone(timedelta(hours=7)))
date_str = vn_now.strftime("%d/%m/%Y")

embeds = []

for loc in LOCATIONS:
    params = {
        "latitude": loc["lat"],
        "longitude": loc["lon"],
        "daily": "weather_code,temperature_2m_max,temperature_2m_min,precipitation_probability_max",
        "timezone": "Asia/Ho_Chi_Minh",
        "forecast_days": 1,
    }
    res = requests.get(url, params=params, timeout=15).json()
    daily = res["daily"]

    code = daily["weather_code"][0]
    t_min = daily["temperature_2m_min"][0]
    t_max = daily["temperature_2m_max"][0]
    rain_prob = daily["precipitation_probability_max"][0]
    desc = WEATHER_DESC.get(code, "Thời tiết biến đổi 🌤️")

    # Tạo mỗi khu vực thành 1 khung Embed riêng
    embeds.append({
        "title": f"{loc['name']} • {date_str}",
        "color": loc["color"],
        "fields": [
            {"name": "Tình trạng", "value": desc, "inline": True},
            {"name": "Nhiệt độ", "value": f"{t_min}°C – {t_max}°C", "inline": True},
            {"name": "Khả năng mưa", "value": f"{rain_prob}%", "inline": True},
        ],
        "footer": {"text": "Nguồn: Open-Meteo"}
    })

payload = {
    "content": f"📅 **Dự báo thời tiết hôm nay ({date_str})**",
    "embeds": embeds
}

resp = requests.post(WEBHOOK_URL, json=payload, timeout=15)
resp.raise_for_status()
