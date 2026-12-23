# Янтарный рубеж · offline 0.1.1 candidate · 2026-12-23

Open index.html locally in desktop Chrome. Start paused, select production advice, confirm a building and choose 10×. The map panel handles troop hiring and dispatch. Export JSON before moving the HTML file. Browser storage on file URLs varies. No server, network dependency or paid feature.

The November design documents describe the baseline. This is the first playable candidate. No release or human acceptance yet. The campaign ends on a capital claim. A second settlement is optional. Recruitment is immediate. The map is public. City stocks are local, gold belongs to the faction. Capturing a city dissolves its outgoing missions and queue. Food shortage reduces attack after three hours. Builder unlocks last for this campaign.

## Local evidence

- Run node campaign.cjs here. Seeds 1–10 on Balanced each pass two raids, settlement, siege and victory at hour 54 with matching JSON round trips every tick. Idle players lose at hour 102 after bot expansion. Includes blocked orders, queue capacity, resource bounds and preview comparison.
- Run python qa.py here with Python Playwright and Chromium installed, optionally setting CHROME to its executable. Chromium 138.0.7204.0 offline at 1366×768, seed 2312. Both grids, advice, construction, reload, site eligibility, cancellation and export/import passed. Writes city.png and region.png locally.
- Remaining work includes owner visual acceptance, broader balance testing and native-language review. Iron plan covers a queue-sized first stage. The standalone implementation uses inline JavaScript and original SVG. See QA-0.1.1.md for the offline click-through and language tests. Physical Windows testing remains open.
