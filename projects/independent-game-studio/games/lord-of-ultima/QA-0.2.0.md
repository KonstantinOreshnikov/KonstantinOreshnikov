# Two shores · verification 2026-12-24

Base ce5653e26e015316c32f5db205fb8b9cf0cede51. HTML SHA-256 bb5a9ce27b210a23671fc26a8a16cfb8a5d7c9834efeb83c60cddd3554f68b3d.
Run from the game directory with Node.js and Python Playwright. CHROME may point to a Chromium executable. Linux Chromium 138.0.7204.0 used offline at 1366×768 unless specified. No automated change to main or deployment.

| Check | Result | Evidence |
| --- | --- | --- |
| python playthrough.py | PASS | Ordinary browser controls, Russian, Balanced 2312. Start, six buildings, raid, browser restart with identical export, colony, siege, victory at hour 54. |
| AMBER_011=/path/to/amber011.html python playthrough.py | PASS after correcting test | Started the previous build. Imported its in-flight raid export into 0.2.0. All fields equal except schema and empty cargo. Settled Ⅱ 3·4, sold at the fair, shipped 200 wood, saved and reloaded. Initial assertion expected immediate unloading but local production had filled storage. Retest verified waiting at hour 37, warehouse construction, one delivery log, 1270/2000 wood at hour 39. |
| node trade.cjs | PASS | Engine fixtures for route symmetry, east bonus, fair price and per-faction lock, conservation, duplicate prevention, overflow, return when destination lost, competing settlements, east raid and non-repeatability. Seeds 3 and 4 verify different AI coast and trading choices and new fort defense. |
| node campaign.cjs | PASS | 30 seed/difficulty combinations. Scripted wins at 54 match hourly JSON replay. Idle defeat at 102 on Balanced and 65–67 on Aggressive. Peaceful stays safe through 150. |
| python qa.py and python languages.py | PASS | Grid and save/import checks, English and Azerbaijani menu, advisor, map, log and persistence. |
| python mobile.py | PASS | Chromium touch emulation 390×844 in RU, EN, AZ. Selected eastern site and filled one market order. Verified no horizontal body overflow and checked visible EN/AZ text for residual Cyrillic. Reviewed English mobile map image. |

Archive includes test scripts, screenshots, baseline HTML for migration, logs and incremental patch against ce5653e. Run git apply amber-020.patch at that revision. The game itself needs only index.html. The controlled engine tests use fixtures. The full click-through and migration scenarios use the standard game clock and browser controls.

Not verified on physical phones, Windows or Safari. Mobile coverage stops at trade and map interaction. Native-language editorial review, long-term balance and subjective playtesting remain open.
