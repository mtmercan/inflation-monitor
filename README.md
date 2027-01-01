# Türkiye Inflation Monitor v2.4
v2.4 (1 January 2027): seasonally adjusted forecasts for Models A, B and C. Headline forecasts are unchanged from v2.3.

v2.3 (1 January 2027): Model B v3.6 and Model C v1.1; earlier vintages, including Model B v3.0 and its ranges, stay in the archive.

## Updating the data
The app opens with the snapshot embedded in `index.html`, then loads `snapshot.json` and switches to it if its month or `asOf` date is newer. A routine update only needs a new `snapshot.json`. Month-specific wording lives in its `texts` object. An imported snapshot is used only while it is newer than the published one. A warning appears when the release date has passed without an actual, or when the snapshot is more than 10 days old.

Deploy index.html, manifest.webmanifest, sw.js, snapshot.json and the two icons to the same HTTPS directory. GitHub Pages: replace these files in the existing deployment and refresh. Original prior releases remain unchanged.

## Seasonal adjustment
Actual SA: original TurkStat November 2026 official seasonal adjustment table (2025=100), reconciled 25 December 2026. Headline raw CPI: TurkStat SDMX TT10. Original forecast vintages unchanged. Official method: indirect TRAMO-SEATS, JDemetra+; TurkStat's per-series specifications are not available here. Forecast SA: our own direct adjustment of the headline index (JDemetra+ 3.9.0, TRAMO-SEATS RSAfull) after appending each model forecast. It is not a replication of the official figure; method error is 0.24 pp RMSE over 24 months. Forecasts use actual history up to prior month; 3m SA forecasts use previous two actual SA rates plus the projected current month. Historical comparisons use revised SA observations, not true real-time vintages. A history is survey proxy; B lacks comparable live history; C is backtest. `seasonal.modelSA[model][month]` holds `value`, `vintage`, `method` (`TRAMO-SEATS direct headline` or `TRAMO-SEATS indirect`) and, for the direct method, `input`: the monthly forecast it was computed from. A direct value is ignored when `input` no longer matches the forecast, so recompute it whenever a forecast changes. `seasonal.modelSAInfo` holds the method text shown in the app. Missing values remain missing.

A December annual forecast compounds `seasonal.annualBase.ytd` with the forecast; the November 2026 value is computed from the index (142.33 / 110.386963). Other months require prior month annual base and year-ago monthly CPI.

## v2.2 · Model B evidence quality
Open Today → Data quality, or Models → Mini-Basket Price Model → Data quality.
The optional `dataQuality` snapshot object is vintage-bound: `month`, `snapshotAsOf` and `forecastCutoff` must match the target month, snapshot `asOf` and Model B information cutoff respectively.
`coverage` contains direct, proxy, imputed and unclassified effective headline CPI weights (percentage points of total effective weight). When audited, all four must be finite, nonnegative and total 100% (within 0.05 pp); otherwise all four are null.
Direct means eligible comparable observed price changes or verified tariff changes; proxy means a primarily indirect indicator; imputed means model/rule-based missing price estimates. Assign mixed classes by documented effective-weight allocation without double counting. Unclassified represents weight not yet classified.
`auditAsOf` must be supplied when coverage is measured. Checks use keys window, matched, promotions, aggregation, weights, classification, provenance with statuses pass, fail, not_assessed, not_applicable; evaluated checks require evidence. Compliance is the unweighted share of applicable checks passed, and displayed only once every applicable check is evaluated. No coverage values or compliance score are fabricated for the archived December forecast.
`sourceAccess` records the separate 25 Dec 2026 connectivity test. The app displays the embedded operational test independent of the imported forecast snapshot. Grocery candidate sources are not incorporated into Model B.
Service worker cache updated for v2.4; deploy `index.html`, `snapshot.json`, `sw.js` and `README.md` together. The app remains a research snapshot, not a live data collector. Reopen after installation to pick up the refreshed cache.
