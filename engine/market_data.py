# engine/market_data.py

import pandas as pd
from binance import AsyncClient, BinanceSocketManager

class MarketData:

    def __init__(self, client, pairs, interval="1m"):
        self.client = client
        self.pairs = pairs
        self.interval = interval
        self.cache = {pair: pd.DataFrame() for pair in pairs}

    async def fetch_history(self, limit=200):
        for pair in self.pairs:
            klines = await self.client.get_klines(
                symbol=pair, interval=self.interval, limit=limit
            )
            df = pd.DataFrame(klines, columns=[
                "open_time","open","high","low","close","volume",
                "_","_","_","_","_","close_time"
            ])
            df = df[["open","high","low","close","volume"]].astype(float)
            self.cache[pair] = df

    async def stream(self, callback):
        bm = BinanceSocketManager(self.client)
        streams = "/".join([f"{p.lower()}@kline_{self.interval}" for p in self.pairs])
        socket = bm._get_conn(streams)

        async with socket as s:
            while True:
                msg = await s.recv()
                if "stream" not in msg:
                    continue

                symbol = msg["stream"].split("@")[0].upper()
                k = msg["data"]["k"]

                tick = {
                    "open": float(k["o"]),
                    "high": float(k["h"]),
                    "low": float(k["l"]),
                    "close": float(k["c"]),
                    "volume": float(k["v"])
                }

                await callback(symbol, tick)
