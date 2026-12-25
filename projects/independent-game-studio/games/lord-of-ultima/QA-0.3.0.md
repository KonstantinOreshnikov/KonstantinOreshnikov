# Amber Frontier 0.3.0 · 25 December 2026

Base 274b98343e025aa9d6e4123cc6d36516b06e335d. Standalone HTML SHA-256 0f00c159820b18386099b4603f4bbd8ccb8ab03ef22bee994f17f48ec4311527.

## Browser evidence

Linux Chromium 133.0.6943.0, offline file URLs, Python Playwright. Set CHROME to the browser executable and AMBER_021 to the absolute path of amber021.html in the archive. Run in this directory. The UI tests use the normal buttons and 10× clock. No state injection or mocked timers. The full-page mobile screenshots extend beyond the physical viewport.

| Reproduction | Outcome |
| --- | --- |
| python league_ui.py 1280 | PASS at 1280×900, Russian, seed 2312, Balanced. Imported a 0.2.1 woodcutter queue, checked old fields and the four new neutral relationships. Reloaded while a gift was travelling. Chartered Lind and Weir, formed the league at hour 35. Export after reload showed 472 gold and 2/0/2/0 trust. |
| python league_ui.py 375 | PASS for the same path at 375×812 touch emulation. Checked horizontal body overflow at each screenshot. Both tests verify the human player's orders. An initial assertion incorrectly counted the bot's raid against the player’s nonviolent route because cleared dens are shared. Corrected the test and reran both. |
| python league_locales.py | PASS for EN and AZ. Used the short sale path and checked trust returned to zero. Checked visible council text for untranslated Cyrillic and English browser title. |
| RELOAD_TAB=1 python playthrough.py | PASS for original Russian 1366×768 siege campaign with a tab reload and matching exported save during a raid. Capital captured at 54. Separate persistent browser relaunch stalled before completion, so full process restart remains unverified. |

## Deterministic checks

- node league.cjs passed 30 combinations (seeds 1–10, three difficulties) with an identical replay after JSON round trips every hour. Checked resource bounds, blocked double dispatch, same-city caravan exclusion, costs, termination, sale, loss of a source and one-time ratification.
- node campaign.cjs passed the same 30 combinations on the siege path. Idle losses at 102 on Balanced and 65–67 on Aggressive. Peaceful stayed safe through 150.
- node trade.cjs passed previous ferry, cargo, overflow, delivery, AI and settlement conflict checks.

The fixed trade route finished at 35 in all 30 cases. It can outpace the military route substantially. These are reproducible paths, not a balance study. Native proofreading, long-run balance, physical phones and non-Chromium browsers remain open. Legacy v1/v2 migration code remains, with fresh browser migration evidence for 0.2.1 only. Apply amber-030.patch at the base above. For gameplay open index.html alone.
