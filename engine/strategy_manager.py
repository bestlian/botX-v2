# engine/strategy_manager.py

from strategies.pure_quant import PureQuantStrategy

class StrategyManager:

    def __init__(self, pairs):
        self.strategies = {pair: PureQuantStrategy(pair) for pair in pairs}

    def compute(self, pair, df):
        if df is None or len(df) < 40:
            return None
        return self.strategies[pair].compute_signal(df)
