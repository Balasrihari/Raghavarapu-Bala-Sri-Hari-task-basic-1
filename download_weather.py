"""Download real daily historical weather estimates from Open-Meteo."""
import json
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen
import pandas as pd

params = dict(latitude=16.5062, longitude=80.648,
              start_date="2025-01-01", end_date="2025-12-31",
              daily="temperature_2m_mean,precipitation_sum,relative_humidity_2m_mean",
              timezone="Asia/Kolkata")
url = "https://archive-api.open-meteo.com/v1/archive?" + urlencode(params)
with urlopen(url, timeout=60) as response:
    payload = json.load(response)
weather = pd.DataFrame(payload["daily"]).rename(columns={
    "time": "date", "temperature_2m_mean": "temperature_c",
    "precipitation_sum": "precipitation_mm",
    "relative_humidity_2m_mean": "humidity_pct"})
assert len(weather) == 365, "Unexpected number of days"
folder = Path(__file__).resolve().parent / "data"
folder.mkdir(exist_ok=True)
weather.to_csv(folder / "real_weather.csv", index=False)
(folder / "source.txt").write_text(url + "\n", encoding="utf-8")
print("Downloaded", len(weather), "daily records to data/real_weather.csv")
