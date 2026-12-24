# Mars Atlas • Survey

Visual layer on 344806da9969f3155be904bb67ecf6017daa1d81. The original play file, simulation, clocks and storage schema remain unchanged. The selector follows the chosen world. Open Mars Atlas to see the route from each station to the regional city. A plus marks available work, the clock marks a crew in transit, the lock marks prerequisites and the check marks an operating facility. Dispatch from the project card. The year control advances one year per click. An event or crisis can pause the clock until a decision is made.

## Rebuild

Run from this game directory with Python 3, Node, Playwright and Chromium. BEFORE is the original offline Genesis-Atlas.html (SHA-256 6efccbb89fd2645bf7d17b570f0df188540adcf87628fcfe013c1ee1288862ea). Set CHROME to the Chromium executable and OUT to an existing output directory. Use absolute paths.

    python scripts/build-survey.py "$BEFORE"
    export GOW_HTML="$PWD/packages/Genesis-Atlas-Visual.html"
    BASELINE=1 node tests/atlas-visual.cjs
    node tests/atlas-visual.cjs
    node tests/atlas-browser.cjs
    node tests/production-clock.cjs
    ATLAS_ACTIVE=1 node tests/production-clock.cjs

BEFORE supplies the validated MOLA payload. Omitting the argument creates a procedural preview without measured elevation. The committed art is ready to use. To regenerate it run node scripts/atlas-art.cjs with ImageMagick convert and WebP support. The selection thumbnails and regional relief are illustrations. Regional craters are synthetic. The mission globe uses the existing renderer.

## Acceptance

Compare both viewport pairs. Check the world name in RU, EN and AZ, launch Mars Atlas, select Hellas Basin, dispatch Deep well, advance three years and continue after reload. Test clocks separately, using synthetic campaigns and the unchanged 67 ms frame p95, 150 ms longest task and 250 ms speed input limits. Inspect pass in each log record even when Node exits successfully. A zero peak means no reported Long Task. Earlier baseline captures are independent runs.

For a real PC, export JSON in the previous file first. Open the new file locally in the same browser, import the backup into a spare campaign if needed, verify the year and resources, run ×5 for 90 seconds then ×20 for six seconds, resolve any decisions, pause and reload. File URLs can have separate browser storage. Keep the backup and previous HTML.
