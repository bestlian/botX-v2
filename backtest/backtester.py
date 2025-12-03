import pandas as pd

class Backtester:

    def __init__(self, df, strategy_class, pair):
        self.df = df
        self.strategy = strategy_class(pair)

    def run(self):
        results = []
        for i in range(50, len(self.df)):
            window = self.df.iloc[:i]
            signal = self.strategy.compute_signal(window)
            results.append(signal)
        return results
