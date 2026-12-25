# Genesis of Worlds • Phobos

Base Survey 637e9b242f8524cb2b37c60685f547fc7370c30a. Keep the old file and export a JSON backup first. Open the new offline file and import the campaign. Different local file paths can have separate browser storage.

## Play

After Mars victory build both Atlas towns, deliver two convoys in each direction and finish the orbital elevator. On Overview the Phobos panel appears above Mars Atlas. One crew processes one prepaid order at a time. Use Advance year or normal speed controls. Resolve events when the clock pauses.

Meridian casts two hull sections for 120 credits and 18 ore in two years. Two single orders save four ore but cost ten more credits. Each section produces one unit of waste. The buffer holds two. Haven consumes one unit with 60 credits, eight food and five water in two years to produce a biome. Make four of each. Launch via the elevator for 240 credits, 30 food and 30 water. The flight takes four years. Settlement records its own founding year and delivers six food and six water every subsequent year before automatic market sales. The original victory date stays intact. This is a supply outpost, not another terraformable world.

A minimum-time route is double, biome, biome, double, biome, biome, launch. It takes 16 years, 720 credits, 36 ore, 62 food and 50 water before ongoing income and consumption. The optional campaign field is absent until the first order. Waste equals hull minus biomes. Preserve the old backup because earlier builds cannot advance these orders.

## Reproduce

Run from this game directory. Set BEFORE to the absolute path of the previous Survey standalone HTML, GOW_HTML to a new output HTML path, CHROME to a Chromium executable and OUT to a writable screenshot directory. The game requires no runtime downloads.

    python scripts/phobos.py "$BEFORE" "$GOW_HTML"
    node tests/phobos.cjs
    node tests/atlas-visual.cjs
    node tests/atlas-browser.cjs
    node tests/production-clock.cjs
    ATLAS_ACTIVE=1 PHOBOS=1 node tests/production-clock.cjs

The QA campaign is synthetic. The UI test imports a save generated with the prior Survey simulation. It mixes both manufacturing options, tests the two-unit limit, reloads mid-flight and exports and imports the completed colony. The timed fixture uses the double route. Each speed starts four years before landing with Atlas open. Timing runs separately from functional tests, recording the number of animation frames, p95 frame interval, long task durations, decision pauses and trusted speed clicks. Original limits are 67 ms, 150 ms and 250 ms respectively. Check each pass flag. Additional checks require zero observations of a running clock during a decision and successful settlement at every tested speed. No owner save, Windows hardware or physical touch screen was used.
