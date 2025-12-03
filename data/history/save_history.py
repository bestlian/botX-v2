import pandas as pd
import os

def save_history(pair: str, df: pd.DataFrame):
    folder = "data/history"
    os.makedirs(folder, exist_ok=True)
    df.to_csv(f"{folder}/{pair}.csv", index=False)
