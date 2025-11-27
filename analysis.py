import csv
import yfinance as yf
import pandas as pd
import sys
import math

INPUT_FILE = "nifty50.csv"


# --------------------------------------------------------
# Read symbols from CSV created by scraper.py
# --------------------------------------------------------
def read_symbols(filename=INPUT_FILE):
    try:
        with open(filename, newline="", encoding="utf-8") as f:
            return list(csv.DictReader(f))
    except FileNotFoundError:
        print(f"[ERROR] {filename} not found. Run scraper.py first.", file=sys.stderr)
        sys.exit(1)


# --------------------------------------------------------
# Bulk fetch intraday data (MUCH faster than single requests)
# --------------------------------------------------------
def fetch_intraday_bulk(tickers):
    try:
        df = yf.download(
            tickers=tickers,
            period="1d",
            interval="1m",
            group_by="ticker",
            auto_adjust=False,
            prepost=False
        )
        return df
    except Exception as e:
        print(f"[ERROR] Failed to download bulk intraday data: {e}")
        return None

