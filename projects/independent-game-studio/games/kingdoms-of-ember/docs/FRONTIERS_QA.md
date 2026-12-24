# Kingdoms of Ember v1.2 · Frontiers · 24 December 2026

Base 87d805f2b954303e4fe637a0233b5323a9b5e5be. HTML SHA-256 64a81ad51aaff04da5e8d1107e080ffea7198b5122ddf351cfee3af6c66ae3a6.
Run python tools/build.py followed by CHROMIUM=/path/to/chromium python tools/offline.py with Python Playwright. See frontiers.log for the recorded run. AI output uses zero-based chapters, then outcome, turn and kills.

## Rules

Start chapters 5 and 6 directly via New Game or continue from chapter 4. Losing a keep still ends a battle. Protect objective buildings from capture. Siege cannot destroy them. Scouts spend one movement point in marshes instead of three. Select a medic then an adjacent wounded ally for up to 30 HP once per action. Both are recruitable in the expansion. AI prioritizes objectives and heals adjacent wounded allies.

## Evidence

PASS offline file URLs in headless Linux Chromium 138.0.7204.0, no HTTP(S) requests or page errors. Original v1.0 startup. Actual v1.1 export after capture, hiring and AI response, imported into v1.2 with exact state after restart. Export before changing file paths because file storage varies by browser. No reverse migration of new maps.

PASS 18/18 deterministic AI battles. All 12 old outcomes and durations match v1.1. Blue won all six new simulations. Delta took four turns at each difficulty with zero kills, Pass reached turn nine after eight rounds. Difficulty balance still needs human review.

PASS normal difficulty mouse-only play from fresh chapter starts. Delta scout took north then central town. Score persisted after a full browser restart. Won 5–2, entered Pass with one win, moved commander to north castle, stationed medic next to commander and recruited golem at home. Held through round eight and returned to chapter one. Passing turns without orders lost both maps. Retry worked.

PASS controlled fixtures for damage and counterattack, both sides healing, marsh cost, completed battle restart and chapter 4 → 5 transition. PASS viewport 390×844 with 358 px canvas and 390 px page in RU, EN, AZ. Captured a town via scaled mouse coordinates. No physical touch or other engines tested.

Initial balance fail corrected before final suite. Passive defense previously won Pass and Delta ended after two turns. Final rules require ownership of the north castle at the deadline and five town points respectively.
