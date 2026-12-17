# Türkiye Inflation Monitor v2.1
Deploy index.html, manifest.webmanifest, sw.js, snapshot.json and the two icons to the same HTTPS directory. GitHub Pages: replace these files in the existing deployment and refresh. Original v2.0 files remain unchanged.

## Seasonal adjustment
Actual SA: TurkStat headline series as republished by Rakamlar, 6 Dec 2026 vintage (direct official table download unavailable). Official method: indirect TRAMO-SEATS, JDemetra+; component series and specifications are not available here. Forecast SA: projected multiplicative seasonal factor (geometric mean of up to three previous same-month raw/SA ratios, at least two). Forecasts use actual history up to prior month; 3m SA forecasts use previous two actual SA rates plus the projected current month. Historical comparisons use revised SA observations, not true real-time vintages. A history is survey proxy; B lacks comparable live history; C is backtest. An optional snapshot seasonal.modelSA[model][month] object with value, method='TRAMO-SEATS indirect', vintage can carry externally verified exact model-specific SA results. Missing values remain missing.

December annual forecast uses official November 2026 YTD inflation of 28.94% compounded with the forecast. Other months require prior month annual base and year-ago monthly CPI.
