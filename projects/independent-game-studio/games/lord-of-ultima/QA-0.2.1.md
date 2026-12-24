# Amber Frontier 0.2.1 · Visual and interaction QA · 24 December 2026

Base c86e6dbe3b5d7127f2ee1519c0427cae2bda498a. Standalone HTML SHA-256 03105f66c45afb896e979bb4b8bf49756209073d1ad088e93083debfc654298f. Linux Chromium 133.0.6943.0, offline. Original inline SVG artwork and procedural terrain. No asset downloads, audio or game services. Browser automation via Python Playwright. Set CHROME to the executable if needed. Run scripts from the game folder.

## Reproducing the review

Set AMBER_020 to the path of amber020.html in the evidence archive. Run python visual.py. Each build starts in a new clean context at 375×812 touch emulation and 1280×900 desktop. Screenshots use seed 2312, Russian, Balanced. The paired images show the opening dialog, first paused frame, completed woodcutter after reload and the western map. Both builds use 1× and the ordinary live clock. The new build additionally zooms in, selects 9·9, returns to 10·9 and zooms out. Measured after the first frame:

| Gate | Result |
| --- | --- |
| Construction without page scrolling | PASS. On mobile the button starts at (253,747), 108×44. Desktop (1033,240), 220×44. Selected building, 64 wood and 48 stone are visible. |
| Selection and zoom | PASS. 441 city buttons and 100 per regional view. The selected coordinate changes after zoom and touch. Grouped zoom, 91×58 city diamonds on mobile at 100%, separate map scrolling and fixed order area. |
| Accounting and persistence | PASS. After one hour stock 651 wood and +55 per hour. Reload and JSON export match the previous version. Previous JSON imported successfully in a separate context. |
| Dialog and sizing | PASS. Initial action fully visible. Reopened New game and returned. No horizontal document overflow in tested city or regional views. Map and side panels intentionally scroll. |
| python touch_costs.py | PASS. Academy selected and ordered at 375×812 in RU, EN and AZ. Four resource prices fit the order area, one pending job. |
| python qa.py, python languages.py, python mobile.py | PASS. Queue, cancellation, saves, three languages, eastern settlement site and market at 390×844. |
| node campaign.cjs and node trade.cjs | PASS. Ten seeds × three difficulties, hourly serialization, wins, idle outcomes, trade, settlement conflicts and shipment conservation. These are engine tests. |
| python playthrough.py | PASS on clean retry. Initial persistent profile launch timed out before game load. Fresh process completed the campaign through UI controls with restart during a raid and victory at hour 54. |
| AMBER_011=/path/to/amber011.html python playthrough.py | PASS. Browser migration during mission, eastern colony, fair, shipment reload and warehouse acceptance at hour 39. |

No physical-device test, native editorial acceptance or independent human playtest. The two longer browser campaigns use normal 10× controls. They check scripted routes and do not assess enjoyment, pacing, all screen sizes or all browser families.
