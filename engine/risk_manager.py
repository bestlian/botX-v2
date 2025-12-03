class RiskManager:

    def __init__(self, min_conf=0.55):
        self.min_conf = min_conf

    def allow_trade(self, signal):
        if signal is None:
            return False
        return signal.confidence >= self.min_conf
