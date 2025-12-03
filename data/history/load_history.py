import pandas as pd
import os

def load_history(pair: str):
    path = f"data/history/{pair}.csv"
    if not os.path.exists(path):
        return None
    return pd.read_csv(path)
