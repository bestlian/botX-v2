import pandas as pd

def momentum(series: pd.Series, period=5):
    if len(series) < period + 1:
        return 0
    return series.iloc[-1] - series.iloc[-period]
