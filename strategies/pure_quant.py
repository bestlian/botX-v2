# strategies/pure_quant.py

import numpy as np
import pandas as pd
from dataclasses import dataclass


@dataclass
class Signal:
    pair: str
    signal: str     # BUY / SELL / HOLD
    confidence: float
    stoploss: float
    takeprofit: float


class PureQuantStrategy:

    def __init__(self, pair):
        self.pair = pair

    # ============================================================
    # EMA
    # ============================================================
    def ema(self, series: pd.Series, period: int):
        return series.ewm(span=period, adjust=False).mean()

    # ============================================================
    # Z-SCORE (mean reversion)
    # ============================================================
    def zscore(self, series: pd.Series, length=20):
        if len(series) < length:
            return 0
        window = series.iloc[-length:]
        mean = window.mean()
        std = window.std()
        return 0 if std == 0 else (series.iloc[-1] - mean) / std

    # ============================================================
    # ATR (volatility measure)
    # ============================================================
    def atr(self, df: pd.DataFrame, period=14):
        if len(df) < period + 2:
            return 0
        high = df["high"]
        low = df["low"]
        close_prev = df["close"].shift(1)

        tr1 = high - low
        tr2 = (high - close_prev).abs()
        tr3 = (low - close_prev).abs()

        true_range = pd.concat([tr1, tr2, tr3], axis=1).max(axis=1)
        return true_range.rolling(period).mean().iloc[-1]

    # ============================================================
    # VWAP
    # ============================================================
    def vwap(self, df: pd.DataFrame):
        pv = df["close"] * df["volume"]
        cumulative_pv = pv.cumsum()
        cumulative_vol = df["volume"].cumsum()
        return (cumulative_pv / cumulative_vol).iloc[-1]

    # ============================================================
    # MOMENTUM
    # ============================================================
    def momentum(self, series: pd.Series, period=5):
        if len(series) < period + 1:
            return 0
        return series.iloc[-1] - series.iloc[-period]

    # ============================================================
    # MAIN STRATEGY
    # ============================================================
    def compute_signal(self, df: pd.DataFrame):

        close = df["close"]
        last_price = close.iloc[-1]

        # Indicators
        ema_fast = self.ema(close, 12).iloc[-1]
        ema_slow = self.ema(close, 26).iloc[-1]
        z = self.zscore(close, 20)
        mom = self.momentum(close, 5)
        atr_val = self.atr(df, 14)
        vwap_val = self.vwap(df)

        # Trend filter
        trend_up = ema_fast > ema_slow
        trend_down = ema_fast < ema_slow

        # VWAP deviation
        vwap_delta = (last_price - vwap_val) / vwap_val

        # ============================================================
        # SIGNAL SCORING
        # ============================================================
        score = 0

        # Mean Reversion
        if z < -1:
            score += 0.4    # BUY opportunity
        elif z > 1:
            score -= 0.4    # SELL opportunity

        # Momentum
        score += 0.2 if mom > 0 else -0.2

        # Trend
        if trend_up:
            score += 0.2
        elif trend_down:
            score -= 0.2

        # VWAP
        if vwap_delta < -0.005:
            score += 0.2
        elif vwap_delta > 0.005:
            score -= 0.2

        # ============================================================
        # FINAL DECISION
        # ============================================================
        if score > 0.4:
            action = "BUY"
        elif score < -0.4:
            action = "SELL"
        else:
            action = "HOLD"

        # ============================================================
        # Risk Management (ATR-based SL/TP)
        # ============================================================
        sl = last_price - 1.5 * atr_val
        tp = last_price + 1.5 * atr_val

        if action == "SELL":
            sl, tp = tp, sl  # invert SL/TP for shorts

        # Confidence
        confidence = min(abs(score), 1.0)

        return Signal(
            pair=self.pair,
            signal=action,
            confidence=confidence,
            stoploss=sl,
            takeprofit=tp
        )
