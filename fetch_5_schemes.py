import requests
import pandas as pd
import os

os.makedirs("data/raw", exist_ok=True)

schemes = {
    "SBI_Bluechip": "119551",
    "ICICI_Bluechip": "120503",
    "Nippon_Large_Cap": "118632",
    "Axis_Bluechip": "119092",
    "Kotak_Bluechip": "120841"
}

for name, code in schemes.items():
    url = f"https://api.mfapi.in/mf/{code}"

    try:
        response = requests.get(url)
        data = response.json()

        df = pd.DataFrame(data["data"])

        filename = f"data/raw/{name}.csv"
        df.to_csv(filename, index=False)

        print(f"Saved: {filename}")

    except Exception as e:
        print(f"Error fetching {name}: {e}")
        