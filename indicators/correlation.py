import pandas as pd

def correlation(series1: pd.Series, series2: pd.Series, length=50):
    if len(series1) < length or len(series2) < length:
        return 0
    return series1.iloc[-length:].corr(series2.iloc[-length:])
