# TrendStrategyV2 – Lern-/Teststrategie fuer Drini (nur Dry-Run / Backtest)
# Aenderung gegenueber V1: kein Verkaufssignal mehr.
#   V1 hat 395x mit kleinem Verlust verkauft, wenn der Kurs kurz unter EMA200 zuckte.
#   V2 verlaesst Trades nur noch ueber Stop-Loss (-5 %) und Trailing-Stop.
# Einstiegslogik bleibt identisch, damit der Vergleich fair ist.
# Keine Finanzberatung.

import talib.abstract as ta
from pandas import DataFrame
from freqtrade.strategy import IStrategy


class TrendStrategyV2(IStrategy):
    INTERFACE_VERSION = 3
    can_short = False

    timeframe = "1h"
    startup_candle_count = 200

    stoploss = -0.05

    trailing_stop = True
    trailing_stop_positive = 0.02
    trailing_stop_positive_offset = 0.04
    trailing_only_offset_is_reached = True

    minimal_roi = {"0": 0.15}

    process_only_new_candles = True
    use_exit_signal = False  # <- die einzige Aenderung zu V1

    def populate_indicators(self, dataframe: DataFrame, metadata: dict) -> DataFrame:
        dataframe["ema50"] = ta.EMA(dataframe, timeperiod=50)
        dataframe["ema200"] = ta.EMA(dataframe, timeperiod=200)
        dataframe["rsi"] = ta.RSI(dataframe, timeperiod=14)
        return dataframe

    def populate_entry_trend(self, dataframe: DataFrame, metadata: dict) -> DataFrame:
        dataframe.loc[
            (
                (dataframe["close"] > dataframe["ema200"])
                & (dataframe["ema50"] > dataframe["ema200"])
                & (dataframe["rsi"] > 40)
                & (dataframe["rsi"].shift(1) <= 40)
                & (dataframe["volume"] > 0)
            ),
            "enter_long",
        ] = 1
        return dataframe

    def populate_exit_trend(self, dataframe: DataFrame, metadata: dict) -> DataFrame:
        return dataframe
