# Türkiye Inflation Monitor v3.2
v3.2 (2 January 2027): special CPI indicators (core measures A to F, goods, food, energy, services and their parts) with monthly, annual, seasonally adjusted and 3-month charts, contributions to the headline and a short assessment. Forecasts are unchanged.

v3.1.1 (1 January 2027): the app no longer waits on a slow or failed connection when it opens. After 2.5 seconds it shows the saved copy. Forecasts and data are unchanged.

v3.1 (1 January 2027): government price and tax decisions, with the assumption used and the likely direct effect on monthly CPI, for the forecast month and the month after. Forecasts are unchanged.

v3.0 (1 January 2027): redesigned default view with five tabs (Today, Drivers, Trend, Prices, More). The earlier layout is kept as the classic view: More → Use the classic view. The choice is stored on the device (`tr-view`). Forecasts are unchanged.

v2.6 (1 January 2027): daily price collection, CPI weight coverage and a comparison with TurkStat's collection rules in Monitor. Forecasts are unchanged.

v2.5 (1 January 2027): seasonally adjusted forecasts recomputed with TurkStat's indirect method and 2026 models. Headline forecasts are unchanged.

v2.4 (1 January 2027): seasonally adjusted forecasts for Models A, B and C. Headline forecasts are unchanged from v2.3.

v2.3 (1 January 2027): Model B v3.6 and Model C v1.1; earlier vintages, including Model B v3.0 and its ranges, stay in the archive.

## Two views, one data set
`index.html` holds two style sheets (`css-classic`, `css-new`) and switches between them. Both views read the same snapshot and collection files and share the calculations. New-view code starts at the comment `v3.0: new default view`.

## Updating the data
The app opens with the snapshot embedded in `index.html`, then loads `snapshot.json` and switches to it if its month or `asOf` date is newer. A routine update only needs a new `snapshot.json`. Month-specific wording lives in its `texts` object. An imported snapshot is used only while it is newer than the published one. A warning appears when the release date has passed without an actual, or when the snapshot is more than 10 days old.

Deploy index.html, manifest.webmanifest, sw.js, snapshot.json and the two icons to the same HTTPS directory. GitHub Pages: replace these files in the existing deployment and refresh. Original prior releases remain unchanged.

## Government prices and taxes
`snapshot.policy.items` lists decisions by CPI month: `kind` (`policy` or `company`), `status`, `treatment` (`included`, `not_included`, `no_forecast_yet`), `assumption`, `impact` (`central`, `low`, `high`, in percentage points, or null), `method` and source. Direct effects only. Items never change a frozen forecast.

## Special CPI indicators
`snapshot.special` holds official TurkStat rates from January 2022, contributions to the headline and the assessment text. Contributions are our calculation: weights are solved from TurkStat indices and the published food weight. TurkStat publishes adjusted figures after the main release. Until then the newest adjusted month is our TRAMO-SEATS estimate and `special.provisional` is `true` (for the headline, `seasonal.provisional` holds the month). When the official series is out, rebuild the file, compare the two and revise the text if its conclusion changes.

## Daily price collection
`collection.json` is a separate file with the month's collection days, source status, indicator prices, matched price changes and weight coverage. The app reads it on every start, so a daily update replaces only this file. It contains summaries, not the raw price list. An invalid file is ignored.

## Seasonal adjustment
Actual SA: original TurkStat November 2026 official seasonal adjustment table (2025=100), reconciled 25 December 2026. Headline raw CPI: TurkStat SDMX TT10. Original forecast vintages unchanged. Official method: indirect TRAMO-SEATS, JDemetra+; per-series models are in TurkStat's `tfee_mv_tb.xlsx`. Forecast SA: seven components adjusted with those 2026 models in JDemetra+ 2.2.2, eight left unadjusted, then aggregated to the headline. Against the official monthly rate the gap is at most 0.003 pp in February to November 2026 and 0.015 pp in January. Models A and C borrow Model B's component pattern. The 2026 models must not be carried into 2027 without checking TurkStat's new table. Forecasts use actual history up to prior month; 3m SA forecasts use previous two actual SA rates plus the projected current month. Historical comparisons use revised SA observations, not true real-time vintages. A history is survey proxy; B lacks comparable live history; C is backtest. `seasonal.modelSA[model][month]` holds `value`, `vintage`, `method` (`TRAMO-SEATS direct headline` or `TRAMO-SEATS indirect`) and `input`: the monthly forecast it was computed from. A value is ignored when `input` no longer matches the forecast, so recompute it whenever a forecast changes. `seasonal.modelSAInfo` holds the method text shown in the app. Missing values remain missing.

A December annual forecast compounds `seasonal.annualBase.ytd` with the forecast; the November 2026 value is computed from the index (142.33 / 110.386963). Other months require prior month annual base and year-ago monthly CPI.

## v2.2 · Model B evidence quality
Open Today → Data quality, or Models → Mini-Basket Price Model → Data quality.
The optional `dataQuality` snapshot object is vintage-bound: `month`, `snapshotAsOf` and `forecastCutoff` must match the target month, snapshot `asOf` and Model B information cutoff respectively.
`coverage` contains direct, proxy, imputed and unclassified effective headline CPI weights (percentage points of total effective weight). When audited, all four must be finite, nonnegative and total 100% (within 0.05 pp); otherwise all four are null.
Direct means eligible comparable observed price changes or verified tariff changes; proxy means a primarily indirect indicator; imputed means model/rule-based missing price estimates. Assign mixed classes by documented effective-weight allocation without double counting. Unclassified represents weight not yet classified.
`auditAsOf` must be supplied when coverage is measured. Checks use keys window, matched, promotions, aggregation, weights, classification, provenance with statuses pass, fail, not_assessed, not_applicable; evaluated checks require evidence. Compliance is the unweighted share of applicable checks passed, and displayed only once every applicable check is evaluated. No coverage values or compliance score are fabricated for the archived December forecast.
`sourceAccess` records the separate 25 Dec 2026 connectivity test. The app displays the embedded operational test independent of the imported forecast snapshot. Grocery candidate sources are not incorporated into Model B.
Service worker cache updated for v3.2; deploy `index.html`, `snapshot.json`, `collection.json`, `sw.js` and `README.md` together. The app remains a research snapshot, not a live data collector. Reopen after installation to pick up the refreshed cache.
