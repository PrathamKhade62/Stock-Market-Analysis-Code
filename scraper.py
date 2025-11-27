import requests
import json
from bs4 import BeautifulSoup

def fetch_nifty50_list():
    url = "https://www.nseindia.com/market-data/live-equity-market?symbol=NIFTY%2050"
    session = requests.Session()
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
        "Accept-Encoding": "gzip, deflate",
        "Accept-Language": "en-US,en;q=0.9",
        "Referer": "https://www.nseindia.com/"
    }

    try:
        response = session.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")
        
        script_data = soup.find_all("script")[-1].string
        start = script_data.index("symbolList") + len("symbolList") + 3
        end = script_data.index("]", start) + 1
        symbols = json.loads(script_data[start:end])

        with open("nifty50.json", "w") as file:
            json.dump(symbols, file, indent=4)

        print("✔ NIFTY50 list saved to nifty50.json")
        return symbols

    except Exception as e:
        print("❌ Error fetching NIFTY list:", e)
        return []

if __name__ == "_main_":
    fetch_nifty50_list()
