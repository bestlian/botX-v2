from binance.client import Client

class Executor:

    def __init__(self, api_key, api_secret):
        self.client = Client(api_key, api_secret)

    def execute(self, signal, usdt_amount=20):

        if signal.signal == "BUY":
            order = self.client.order_market_buy(
                symbol=signal.pair,
                quoteOrderQty=usdt_amount
            )
            return order

        if signal.signal == "SELL":
            order = self.client.order_market_sell(
                symbol=signal.pair,
                quoteOrderQty=usdt_amount
            )
            return order

        return None
