# Mars Atlas · 24 December 2026

Optional offline development scenario based on Genesis R2, e5c0a57. No release or production change. Mars Atlas is independent of the existing victory score. It does not change the three-colony limit. Its two regional towns are logistics sites with their own production choices, not additional instances of the original colony editor.

## Play
Choose Mars and Start with Mars Atlas, or expand Mars Atlas in Overview in an existing Mars campaign. The topographic plans are schematic and fictional. Numbered points focus the corresponding construction card. One shared crew takes one paid order at a time. A year advances the order only when the campaign advances. A pending decision pauses both.

| Region | Stations | Regional city | Alternative output |
| --- | --- | --- | --- |
| Tharsis Ridge | Basalt mine, ice gallery | Meridian, 8 credits/year | 4 food/year |
| Hellas Basin | Deep well, terrace farms | Haven, 10 credits/year | 3 ore/year |

Complete two deliveries each way. Every outbound load has a different cost and destination yield. Once the base campaign has won, the orbital elevator takes eight more years and adds 40 credits/year. Income starts the year after completion. Stations supply campaign stocks before automatic sales. Trade reserves can be adjusted in Economy.

## Compatibility
The optional atlas field extends schema 6. Campaigns without it stay unchanged until the first order. Atlas uses its own storage key gow-atlas-v1-campaign-book. If empty it copies a visible R2 book or follows the existing migration chain. File origins differ between browsers and paths. Export JSON from the original game before opening a new copy and import into Atlas. Preserve the original HTML and JSON. Continue an Atlas campaign in Atlas, since an earlier engine cannot advance its projects.

## Reproduce
Run python scripts/build-atlas.py to derive the procedural HTML from the preserved R2 source. Supply an existing packaged R2 MOLA HTML as argument to embed the verified elevation grid without network access. The delivered Atlas MOLA HTML can also provide the same grid. The source files under src/atlas* and the build script are authoritative for this extension.

With Node.js, Playwright and Chromium installed, set CHROME to the browser executable and GOW_HTML to the absolute target path. Run tests with node, individually.
- tests/atlas-model.cjs compares 500 years against R2 and simulates 5000 additional years with Atlas.
- tests/atlas-browser.cjs starts through the menu, exercises the maps, manual and portable saves, and completes both cities, freight and the elevator using the interface.
- tests/production-clock.cjs measures the actual browser loop. Set ATLAS_ACTIVE=1 only on the Atlas build to measure with both towns, the elevator and the open map.
- tests/time-profile.cjs retains the separate R2 per-tick cross-check harness. Its extra engine call and JSON checks do not belong in production timing.
- tests/clock-regression.cjs, tests/worker-clock.cjs, tests/time-save.cjs, tests/market-v0.9.5.test.cjs and tests/browser-v0.9.5.test.cjs cover the existing behavior.

The timing fixture is synthetic. It executes the existing Mars Beginner victory strategy, then funds stocks and establishes the remaining two colonies. No owner save was available. A fresh copy starts each speed sample. Only requestAnimationFrame timestamps, long tasks, trusted speed clicks and periodic decision checks are observed in the measured window. Decisions are handled through the UI. Campaign comparison and localStorage verification occur outside it. A reported peak of zero means that no task of at least 50 ms was observed. Budgets remain p95 frame interval ≤67 ms, peak long task ≤150 ms and speed click handling ≤250 ms. A physical Windows playtest remains required.
