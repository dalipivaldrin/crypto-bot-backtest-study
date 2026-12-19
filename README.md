# Krypto-Trading-Bots im Backtest – warum (fast) alle verlieren

Ein kleines Data-Science-Experiment mit dem Open-Source-Bot [Freqtrade](https://github.com/freqtrade/freqtrade):
Ich habe drei einfache Krypto-Strategien systematisch auf historischen Daten getestet –
mit Hypothesen, Trainings-/Testtrennung und ehrlicher Auswertung.

**Kurzfassung:** Keine der Strategien hat Geld verdient. Das Projekt zeigt, *warum* –
und warum hohe Gewinnraten und schoene Backtests wenig aussagen.

> Nur Backtests/Dry-Run mit Spielgeld. Keine Finanzberatung, keine Handelsempfehlung.

## Setup

| | |
|---|---|
| Tool | Freqtrade 2026.11 (Python 3.12, TA-Lib 0.8.4) |
| Boerse / Modus | Binance, Spot, Dry-Run |
| Paare | BTC, ETH, SOL, XRP, ADA, DOGE, LINK, AVAX (gegen USDT) |
| Kapital | 1000 USDT, max. 3 offene Trades |
| Gebuehren | 0.1 % pro Order |
| Daten | 5-Minuten-Kerzen (90 Tage), 1-Stunden-Kerzen (2 Jahre) |

## Strategien

| Datei | Idee |
|---|---|
| `strategies/sample_strategy.py` | Freqtrade-Beispiel: RSI-Signale, fixe Gewinnziele 1–4 %, Stop-Loss −10 %, 5m |
| `strategies/trend_strategy.py` (V1) | Nur im Aufwaertstrend kaufen (Kurs > EMA200, EMA50 > EMA200), Einstieg bei RSI-Ruecksetzer; Stop −5 %, Trailing-Stop ab +4 %; Verkauf bei Trendbruch; 1h |
| `strategies/trend_strategy_v2.py` (V2) | Wie V1, aber **ohne** Verkaufssignal (nur Stop-Loss / Trailing-Stop) |

## Ergebnisse

| Test | Zeitraum | Markt (Buy & Hold) | Strategie | Ergebnis | Max. Drawdown |
|---|---|---|---|---|---|
| 1 | Sep–Dez 2026 | −42.5 % | SampleStrategy | **−39.6 %** | 46.9 % |
| 1 | Sep–Dez 2026 | −41.8 % | TrendStrategy V1 | **−3.7 %** | 9.2 % |
| 2 | Dez 2024–Dez 2026 | −69.3 % | TrendStrategy V1 | **−62.3 %** | 64.2 % |
| 3 | 2025 (Training) | −37.0 % | V1 / V2 | **−42.3 % / −47.9 %** | 46.6 % / 52.0 % |
| 3 | 2026 (Test) | −50.9 % | V1 / V2 | **−33.3 % / −34.3 %** | 33.8 % / 34.7 % |

Details und Aufschluesselung nach Ausstiegsgrund: [`results/ergebnisse.md`](results/ergebnisse.md)

## Erkenntnisse

1. **Gewinnrate ist irrefuehrend.** Die Beispielstrategie gewann 81 % aller Trades und verlor trotzdem 40 %:
   131 Gewinne von Ø +1.1 % gegen 27 Stop-Losses von Ø −10.2 %. Ein Verlust frisst ~9 Gewinne.
2. **Ein Trendfilter reduziert Schaden, schafft aber keinen Gewinn.** In 90 fallenden Tagen sank der Verlust
   von −40 % auf −4 % – ueber 2 Jahre blieb es bei −62 %.
3. **Hypothesen testen statt raten.** Die Annahme "das Verkaufssignal ist schuld" (395 kleine Verluste) wurde mit V2
   widerlegt: Ohne Signal wurden aus kleinen Verlusten volle −5 %-Stops. Das eigentliche Problem ist der **Einstieg** –
   er hat keinen messbaren Vorteil.
4. **Gebuehren zaehlen.** 541 Trades × 2 Orders × 0.1 % bei Ø 214 USDT Einsatz ≈ 230 USDT nur an Gebuehren.
5. **Overfitting vermeiden.** Wer Parameter so lange dreht, bis der Backtest positiv ist, optimiert auf Zufall.
   Deshalb: Training (2025) und Test (2026) getrennt – und aufhoeren, wenn die Idee in beiden versagt.
6. **Kontext:** Der Testzeitraum war ein ausgepraegter Baermarkt (−69 % in 2 Jahren). Long-only-Strategien
   koennen hier strukturell kaum gewinnen. Ein positives Ergebnis in einem Bullenmarkt waere ebenso wenig
   ein Beweis fuer einen echten Vorteil.

## Reproduzieren

```bash
conda create -n freqtrade python=3.12 -y && conda activate freqtrade
pip install "TA-Lib==0.8.4" freqtrade
freqtrade create-userdir --userdir user_data
cp config/config.example.json user_data/config.json
cp strategies/*.py user_data/strategies/

freqtrade download-data --config user_data/config.json --timeframes 5m --days 90
freqtrade download-data --config user_data/config.json --timeframes 1h --days 730

freqtrade backtesting --config user_data/config.json --strategy SampleStrategy
freqtrade backtesting --config user_data/config.json --strategy-list TrendStrategy TrendStrategyV2 \
  --timeframe 1h --timerange 20250101-20260101
freqtrade backtesting --config user_data/config.json --strategy-list TrendStrategy TrendStrategyV2 \
  --timeframe 1h --timerange 20260101-
```

Hinweis macOS (Apple Silicon): TA-Lib aus `conda-forge` (0.8.3) war mit pandas 3 inkompatibel
(`TypeError: Argument 'real' has incorrect type`); die PyPI-Version 0.8.4 funktioniert.

## Naechste Schritte (offen)

- Walk-Forward-Analyse ueber mehrere Jahre inkl. Bullenmarkt
- Vergleich mit einfacher Benchmark (z. B. monatliches BTC-Sparen)
- Statistische Signifikanz der Einstiegssignale pruefen, bevor Ausstiege optimiert werden

---
Autor: Valdrin Dalipi · Wirtschaftsinformatik (Data Science), ZHAW
