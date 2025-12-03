import pandas as pd

def vwap(df: pd.DataFrame):
    pv = df["close"] * df["volume"]
    cumulative_pv = pv.cumsum()
    cumulative_vol = df["volume"].cumsum()
    return (cumulative_pv / cumulative_vol).iloc[-1]
