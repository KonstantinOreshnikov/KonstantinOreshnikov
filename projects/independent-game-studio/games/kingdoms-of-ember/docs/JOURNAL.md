# Kingdoms of Ember 1.3.1 | Campaign journal

Open dist/KingdomsOfEmber_v1.3.1.html locally. Use ☰ to import a JSON export from the previous file. The journal now renders the opening title and all known game event formats in the selected language on every redraw. The save still contains the original strings, even when written in several languages. Unrecognized entries are displayed literally with Оригинал, Original or Orijinal. Matching is by exact message format. An arbitrary historical entry identical to a game event cannot be distinguished. The original 50 visible / 120 retained event limits remain.

Base 78d355bdbde982c8e1eb729461ad2ae32aa3685a. HTML SHA-256 ad15462e29bfac58236a3fd857cf917dbe7837b6f2a0a32787e7dfb7f8c17e88.

## Evidence

Chromium 133 Linux, offline file URLs, 1280×900 and emulated touch 375×812. Both reproduced the 1.3 Russian opening after switching to English. Real UI exports from 1.1 EN, 1.2 AZ and 1.3 RU after one turn were imported using the file picker. Nine entries per save matched native output in all languages after switching and reloading with full state equality. Two further turns in different languages, 28 entries on turn four, reopening the tab in the same context and checking each language. Synthetic unknown entry preserved through reload with literal markup. Six chapter headings tested through newGame plus UI switch. Separate 15-row synthetic fixture covering all event forms across nine language pairs.

All 18 deterministic battles matched the 1.3 outcome, turn and kill count. Movement, recruitment, combat (105 to 77 HP), turn, scenario selection, campaign retry, export/import and reload exercised. Side swap still favours the western army 12/12. No balancing, map or graphics changes. No physical Windows, device or full browser restart test.

Run python tools/build.py, set CHROMIUM to the executable path, then from journal run python ../tools/journal.py, events.py, offline.py and atlas.py using the same relative tools path. Playwright required. See journal/*.log and journal/*.png in the archive.
