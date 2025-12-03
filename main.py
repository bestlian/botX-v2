# main.py

import asyncio
from binance import AsyncClient
from config.settings import BINANCE_API_KEY, BINANCE_API_SECRET, TOP_PAIRS, TIMEFRAME

from engine.market_data import MarketData
from engine.strategy_manager import StrategyManager
from engine.risk_manager import RiskManager
from engine.executor import Executor
from utils.logger import log

async def main():
    client = await AsyncClient.create(BINANCE_API_KEY, BINANCE_API_SECRET)

    md = MarketData(client, TOP_PAIRS, TIMEFRAME)
    await md.fetch_history()

    strategy = StrategyManager(TOP_PAIRS)
    risk = RiskManager()
    executor = Executor(BINANCE_API_KEY, BINANCE_API_SECRET)

    async def on_kline(pair, tick):
        df = md.cache[pair]
        df.loc[len(df)] = tick
        df = df.tail(200)
        md.cache[pair] = df

        signal = strategy.compute(pair, df)
        if signal:
            log(f"{pair}: {signal.signal} | conf={signal.confidence}")

        if risk.allow_trade(signal):
            order = executor.execute(signal)
            log(f"TRADE: {order}")

    await md.stream(on_kline)

if __name__ == "__main__":
    asyncio.run(main())
