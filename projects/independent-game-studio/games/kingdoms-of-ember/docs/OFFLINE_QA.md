# v1.1 offline candidate · 23 December 2026

Base 770f19a9f56553e257fce46fc57c40a5278d9adb. Original HTML 7fb760eafdc23c5ce21eb80fb1fea529822e25bc66b3d6f90fc586aaeb33887e.
Rebuilt HTML 8268e9f1cc4bbf9fd2edbac0c64a07bf30cface94ccf77072b5373ff5c8fc504.

From this directory's parent run `python tools/build.py` then `CHROMIUM=/path/to/chromium python tools/offline.py` with Playwright Python. Tested headless Chromium 138.0.7204.0, Linux, persistent temporary profile, file URLs, offline.

Original FAIL after capturing enemy keep and restarting Chromium. Victory persisted but campaign navigation disappeared. Restoring or importing now shows the outcome again. Escape allows board inspection and the turn button reopens the dialog. A snapshot during AI now completes that turn instead of skipping it.

PASS v1.0 startup and dimensions only. PASS v1.1 16×12, canvas movement and capture, recruitment, turn confirmation, AI response, JSON download/import and exact game state after browser restart. Controlled positions for combat and retaliation via canvas, victory by capture, loss by ownership change, retry, next mission and AI snapshot reload. No page errors or HTTP(S) requests.

AI vs AI via game functions, easy / normal / hard, player outcome and turn before and after identical.

|Scenario|Easy|Normal|Hard|
|---|---|---|---|
|1|L20|L25|L28|
|2|L44|W42|W14|
|3|L22|L27|L24|
|4|L32|W29|L34|

Human playtest pending. Open the same HTML locally, move the soldier from (4,5) to (6,6) counting from one, move the king off the keep and hire a unit there. End turn and reopen the same path with the same profile. Assess readability, pacing and difficulty. Other engines and mobile untested.
