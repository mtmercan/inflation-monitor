# Türkiye Inflation Monitor v2.2
Deploy index.html, manifest.webmanifest, sw.js, snapshot.json and the two icons to the same HTTPS directory. GitHub Pages: replace these files in the existing deployment and refresh. Original prior releases remain unchanged.

## Seasonal adjustment
Actual SA: original TurkStat November 2026 official seasonal adjustment table (2025=100), reconciled 25 December 2026. Headline raw CPI: TurkStat SDMX TT10. Original forecast vintages unchanged. Official method: indirect TRAMO-SEATS, JDemetra+; component series and specifications are not available here. Forecast SA: shown only for verified model-specific JDemetra+ TRAMO-SEATS results; otherwise unavailable. Forecasts use actual history up to prior month; 3m SA forecasts use previous two actual SA rates plus the projected current month. Historical comparisons use revised SA observations, not true real-time vintages. A history is survey proxy; B lacks comparable live history; C is backtest. An optional snapshot seasonal.modelSA[model][month] object with value, method='TRAMO-SEATS indirect', vintage can carry externally verified exact model-specific SA results. Missing values remain missing.

December annual forecast uses official November 2026 YTD inflation of 28.94% compounded with the forecast. Other months require prior month annual base and year-ago monthly CPI.

## v2.2 · Model B evidence quality
Open Today → Data quality, or Models → Mini-Basket Price Model → Data quality.
The optional `dataQuality` snapshot object is vintage-bound: `month`, `snapshotAsOf` and `forecastCutoff` must match the target month, snapshot `asOf` and Model B information cutoff respectively.
`coverage` contains direct, proxy, imputed and unclassified effective headline CPI weights (percentage points of total effective weight). When audited, all four must be finite, nonnegative and total 100% (within 0.05 pp); otherwise all four are null.
Direct means eligible comparable observed price changes or verified tariff changes; proxy means a primarily indirect indicator; imputed means model/rule-based missing price estimates. Assign mixed classes by documented effective-weight allocation without double counting. Unclassified represents weight not yet classified.
`auditAsOf` must be supplied when coverage is measured. Checks use keys window, matched, promotions, aggregation, weights, classification, provenance with statuses pass, fail, not_assessed, not_applicable; evaluated checks require evidence. Compliance is the unweighted share of applicable checks passed, and displayed only once every applicable check is evaluated. No coverage values or compliance score are fabricated for the archived December forecast.
`sourceAccess` records the separate 25 Dec 2026 connectivity test. The app displays the embedded operational test independent of the imported forecast snapshot. Grocery candidate sources are not incorporated into Model B.
Service worker cache updated; deploy all seven files together. The app remains a research snapshot, not a live data collector. Reopen after installation to pick up the refreshed cache.
