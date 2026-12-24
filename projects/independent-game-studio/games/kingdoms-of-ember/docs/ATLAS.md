# Kingdoms of Ember 1.3 · Field Atlas

Open dist/KingdomsOfEmber_v1.3.html locally. Before switching files export JSON in the previous build. Open ☰ to import it, export again or read the guide. Swipe the field sideways on narrow screens. Обзор fits all 16 columns and + enlarges them. Gold diamonds mark keeps and key sites. Red hatching marks enemy reach.

## Changelog

Replaced generic counters with original class silhouettes, team shields and health bars. Added mountain ridges, marsh reflections, grass detail, objective frames and hatched danger. Moved the inspector and recruitment ahead of campaign notes on phones. New menu, zoom and responsive field. Rules, AI, translations, six chapters and save schema retained from a84730c5690309bac063b5d4cf5af6b298611619.
HTML SHA256 61ac8899e4d8b927ebe91a73fb9073a54e101837dcd76e731763e10c3f7b7206.

## Verification

From the game directory run python tools/build.py and set CHROMIUM to a Chromium executable before running python tools/offline.py and python tools/atlas.py with Playwright. Linux Chromium 133 offline, file URLs. See offline.log and atlas.log. The persistent-profile launcher stalled, so restart means reopening the page in the same context or reloading it. No OS restart, physical Windows or phone test.

375×812 touch emulation measured board top 399 → 171 CSS px and default cell 21.44 → 40 px with horizontal panning. At 1280×900 the field fits the panel without horizontal scrolling. On both, actual UI export from 1.2 after capture, import to 1.3 and reload matched state. New Game → Delta → scout capture → threat. Restart first map, move king and hire (850 → 660), end turns, move soldier (3,4) to (6,4) and strike (7,4) on turn 4 (105 → 77 HP), export, reset, import, reload. Coordinates zero-based. The script reads state to find a legal strike. The separate regression suite includes synthetic fixtures, 1.1 migration, retries and 18 completed AI games (6 blue wins on new maps, 3 on old).

## Side comparison

Same terrain, modes and seeds, swapping owners of forces and structures plus starting wallets. Blue always moves first. Each atlas.log pair gives original then swapped from blue's perspective. Delta 5–2 vs 3–5 at turn 4 in all modes. Pass blue control vs red control after 8 rounds in all modes. The original western force won 12/12 including both colours. Delta has two western towns and the pass objective is at (5,3). This confirms a starting-position concern in deterministic bot play. The swap also exchanges resources and changes attacker/defender roles. The pass is an asymmetric defence mission. No rule or economy changes pending separate human difficulty evidence.
