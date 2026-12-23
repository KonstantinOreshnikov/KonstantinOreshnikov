# Amber Frontier 0.1.1 · 2026-12-23

Base ab9c9673fdefc38661fc90b24d4f327bf95cbf89. HTML SHA-256 8ae7b629927b48c9100caeba8c6b6399ce6bb071ba221f084e00b48599459522.
Tests run from this directory on Linux, Chromium 138.0.7204.0 in offline Playwright contexts at 1366×768. Set CHROME to a Chromium executable or use the Playwright default. Only the HTML is needed to play.

| Gate | Result | Evidence and reproduction |
| --- | --- | --- |
| Browser campaign | PASS | python playthrough.py. Seed 2312, Balanced, Russian. Ordinary visible clicks and 10× game time. Six different buildings, two raids, academy, fort, 46 infantry, two rams, one baron. Siege sent at 42, claims at 52/53/54, victory with 61 renown. No state injection or virtual clock. |
| Restart | PASS | Same test closes a persistent browser context during a raid, launches a fresh browser on its profile and compares the two downloaded JSON files byte for byte. |
| UI regression | FAIL then PASS | Original inline type assignment selected the button type, building six woodcutters. Dedicated selection handler and advisor heading assertion now cover each order. Initial failure screenshot included separately. |
| Save and grid | PASS | python qa.py checks 441/100 cells, reload, cancellation, unavailable settler and JSON import after a new charge. This shorter test also inspects engine state. |
| Language | PASS for tested screens | python languages.py checks EN/AZ startup, advisor, map, reports, persistence and return to RU. Reviewed English city and Azerbaijani map screenshots. Text-node translation keeps the saved model unchanged. Native proofreading and every possible report variant remain open. |
| Simulation | PASS | node campaign.cjs. Seeds 1–10 × three modes. Active strategy wins at 54 with identical per-tick JSON replay. Idle player still safe at 150 on Peaceful, loses at 102 on Balanced and 64 on Aggressive. The two armed modes send a plunder party to the new fort. Both factions use the same pricing. |
| Economy | PASS for bounds and forecast | Reduced base output from 100 to 40 per level. Seed 2312 optimized wood rate falls from 245 to 107 per hour including town hall. Full stocks flagged. Storage still fills quickly with optimized placement. The identical win timings describe a scripted route, not diverse player behavior. |

Human review remains open for pacing, visual preferences and language quality. No deployment, PR, Windows hardware test or multiplayer claim. To apply the packaged incremental patch, run git apply amber-011.patch from a clean checkout of the base above.
