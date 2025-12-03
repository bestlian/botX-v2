import pandas as pd

def zscore(series: pd.Series, length=20):
    if len(series) < length:
        return 0
    window = series.iloc[-length:]
    mean = window.mean()
    std = window.std()
    return 0 if std == 0 else (series.iloc[-1] - mean) / std
