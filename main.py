import requests
from dotenv import load_dotenv
import os
from pathlib import Path
from datetime import datetime
import csv


load_dotenv()
POLYGON_API_KEY = os.getenv("POLYGON_API_KEY")
LIMIT = 1000

# Initial request to get tickers
url = f"https://api.polygon.io/v3/reference/tickers?market=stocks&active=true&order=asc&limit={LIMIT}&sort=ticker&apiKey={POLYGON_API_KEY}"
response = requests.get(url, timeout=10)
data = response.json()
tickers = data.get("results", [])

# Pagination handling
while data.get("next_url"):
    print(f"Fetching next page: {data['next_url']}")
    next_url = data["next_url"] + f"&apiKey={POLYGON_API_KEY}"
    response = requests.get(next_url, timeout=10)
    data = response.json()
    tickers.extend(data.get("results", []))

# Save tickers to CSV
output_file = "tickers.csv"
if tickers:
    keys = tickers[0].keys()
    with open(output_file, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=keys)
        writer.writeheader()
        writer.writerows(tickers)
    print(f"Saved {len(tickers)} tickers to {output_file}")
else:
    print("No tickers to save.")

print(len(tickers))



