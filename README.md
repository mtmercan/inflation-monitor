# Türkiye Inflation Monitor 2.0 — iOS Edition

## Install on an iPhone

1. Extract this ZIP on a computer. Keep `index.html`, `manifest.webmanifest`, `sw.js`, `snapshot.json` and both icon PNGs together in one folder.
2. Deploy those files to a trusted, preferably private or access-controlled, **HTTPS static hosting** location. The package is not yet hosted on a standalone server. Do not publish research data publicly without reviewing the snapshot.
3. Open the deployed URL in Safari on iPhone. Open Share, select Add to Home Screen and enable Open as Web App if offered. Add the icon. Launch from the home screen.
4. Open the app while online at least once; after the cache activates, the snapshot can be used offline. The offline cache is implemented, but the local HTTP test was blocked by the execution environment. Offline behavior is not verified. A standalone PWA does not provide native WidgetKit widgets, live data sync or push notifications.

## Use
Today shows the Mini-Basket model first. Models, Rankings, Monitor and More have grouped icon rows and detail screens. The navigation bar persists at the bottom. Tap the chart or use arrow keys to inspect monthly data. The information and price-collection buttons open bottom sheets. The theme follows the device. All 48 previously accessible subsections are preserved; the snapshot remains December 17, 2026. Model B is featured, not ranked by unsupported live error metrics. More > Snapshot management supports same-target-month JSON import/export. New months require a dated validated snapshot and updated narrative, not automatic live data.

## Files and QA
`index.html` is a standalone app; `page.html` is the separate embedded preview build. `snapshot.json` is unchanged from v1.1. The ZIP includes test scripts and a reproducible design transformation script for reference; its input is the original v1.1 app retained in the project archive. Mobile Chromium tests cover navigation, ranks, subclass filter, scenario calculator, JSON import/export, charts and sheets. Local HTTP access was blocked, so the service-worker test could not complete. Physical Safari and Add to Home Screen installation are unverified. Original research files and versions remain unchanged.
