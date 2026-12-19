# TrendStrategy – Lern-/Teststrategie fuer Drini (nur Dry-Run / Backtest)
# Idee: Nur im Aufwaertstrend kaufen, und zwar bei einem Ruecksetzer.
#       Verluste klein halten (Stop -5 %), Gewinne mit Trailing-Stop laufen lassen.
# Keine Finanzberatung. Vor echtem Geld immer Backtest + Dry-Run.

import talib.abstract as ta
from pandas import DataFrame
from freqtrade.strategy import IStrategy


class TrendStrategy(IStrategy):
    INTERFACE_VERSION = 3
    can_short = False

    # 1-Stunden-Kerzen: weniger Rauschen und weniger Gebuehren als 5 Minuten
    timeframe = "1h"
    startup_candle_count = 200

    # Harter Stop-Loss: maximal -5 % pro Trade (vorher -10 %)
    stoploss = -0.05

    # Trailing-Stop: ab +4 % Gewinn zieht der Stop 2 % hinter dem Hoechststand nach
    trailing_stop = True
    trailing_stop_positive = 0.02
    trailing_stop_positive_offset = 0.04
    trailing_only_offset_is_reached = True

    # Festes Gewinnziel nur als Notbremse bei sehr grossen Spruengen
    minimal_roi = {"0": 0.15}

    process_only_new_candles = True
    use_exit_signal = True

    def populate_indicators(self, dataframe: DataFrame, metadata: dict) -> DataFrame:
        dataframe["ema50"] = ta.EMA(dataframe, timeperiod=50)
        dataframe["ema200"] = ta.EMA(dataframe, timeperiod=200)
        dataframe["rsi"] = ta.RSI(dataframe, timeperiod=14)
        return dataframe

    def populate_entry_trend(self, dataframe: DataFrame, metadata: dict) -> DataFrame:
        dataframe.loc[
            (
                # Trendfilter: Kurs ueber EMA200 und EMA50 ueber EMA200 = Aufwaertstrend
                (dataframe["close"] > dataframe["ema200"])
                & (dataframe["ema50"] > dataframe["ema200"])
                # Ruecksetzer: RSI kreuzt von unten wieder ueber 40
                & (dataframe["rsi"] > 40)
                & (dataframe["rsi"].shift(1) <= 40)
                & (dataframe["volume"] > 0)
            ),
            "enter_long",
        ] = 1
        return dataframe

    def populate_exit_trend(self, dataframe: DataFrame, metadata: dict) -> DataFrame:
        dataframe.loc[
            (
                # Trendbruch: Kurs faellt unter EMA200
                (dataframe["close"] < dataframe["ema200"])
                # oder stark ueberkauft
                | (dataframe["rsi"] > 75)
            )
            & (dataframe["volume"] > 0),
            "exit_long",
        ] = 1
        return dataframe
