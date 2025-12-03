import os
from dotenv import load_dotenv

load_dotenv("secrets.env")

BINANCE_API_KEY = os.getenv("BINANCE_API_KEY")
BINANCE_API_SECRET = os.getenv("BINANCE_API_SECRET")

TIMEFRAME = "1m"

TOP_PAIRS = [
    "BTCUSDT", "ETHUSDT", "BNBUSDT", "SOLUSDT", "XRPUSDT",
    "ADAUSDT", "AVAXUSDT", "DOGEUSDT", "LINKUSDT", "DOTUSDT",
    "MATICUSDT", "LTCUSDT", "BCHUSDT", "ATOMUSDT", "FILUSDT",
    "TRXUSDT", "SUIUSDT", "SEIUSDT", "APTUSDT", "RNDRUSDT"
]
