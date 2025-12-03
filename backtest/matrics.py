def count_signals(results):
    buy = sum(1 for r in results if r.signal == "BUY")
    sell = sum(1 for r in results if r.signal == "SELL")
    hold = sum(1 for r in results if r.signal == "HOLD")
    return {"buy": buy, "sell": sell, "hold": hold}
