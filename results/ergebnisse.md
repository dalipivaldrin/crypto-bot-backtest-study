# Ergebnisse im Detail

Alle Tests: Binance Spot, 8 Paare (BTC, ETH, SOL, XRP, ADA, DOGE, LINK, AVAX gegen USDT),
Startkapital 1000 USDT (Dry-Run), max. 3 offene Trades, Gebuehr 0.1 % pro Order (Worst Case).
"Markt" = durchschnittliche Kursveraenderung der 8 Paare im gleichen Zeitraum (Buy & Hold).

## Test 1 – Beispielstrategie vs. Trendstrategie (20.09.–19.12.2026, 90 Tage)

| Strategie | Timeframe | Trades | Gewinnrate | Ergebnis | Max. Drawdown | Markt |
|---|---|---|---|---|---|---|
| SampleStrategy | 5m | 162 | 80.9 % | **−39.6 %** | 46.9 % | −42.5 % |
| TrendStrategy (V1) | 1h | 41 | 29.3 % | **−3.7 %** | 9.2 % | −41.8 % |

SampleStrategy nach Ausstiegsgrund:

| Ausstieg | Anzahl | Ø pro Trade | Summe |
|---|---|---|---|
| Gewinnziel (ROI) | 131 | +1.10 % | +367 USDT |
| Stop-Loss | 27 | −10.17 % | −745 USDT |
| Verkaufssignal | 4 | −1.91 % | −18 USDT |

## Test 2 – TrendStrategy V1 ueber 2 Jahre (27.12.2024–19.12.2026)

| Trades | Gewinnrate | Ergebnis | Max. Drawdown | Markt |
|---|---|---|---|---|
| 541 | 25.9 % | **−62.3 %** | 64.2 % | −69.3 % |

| Ausstieg | Anzahl | Ø pro Trade | Summe |
|---|---|---|---|
| Trailing-Stop | 109 | +3.21 % | +796 USDT |
| Stop-Loss | 37 | −5.18 % | −493 USDT |
| Verkaufssignal | 395 | −1.12 % | −926 USDT |

## Test 3 – V1 vs. V2, getrennt nach Trainings- und Testjahr

V2 = V1 ohne Verkaufssignal (einzige Aenderung).

| Zeitraum | Markt | V1 | V2 | V1 Drawdown | V2 Drawdown |
|---|---|---|---|---|---|
| 2025 (Training) | −37.0 % | −42.3 % (289 Trades) | −47.9 % (174 Trades) | 46.6 % | 52.0 % |
| 2026 (Test, bis 19.12.) | −50.9 % | −33.3 % (250 Trades) | −34.3 % (127 Trades) | 33.8 % | 34.7 % |

Stop-Losses in V2: 89 (2025) bzw. 63 (2026) statt 28 bzw. 8 in V1 –
die kleinen Verluste des Verkaufssignals wurden zu vollen −5 %-Verlusten.
