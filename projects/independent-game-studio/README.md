# Independent Game Studio

**Current web version: v1.1.3 — deployed production UAT candidate (25 November 2026).** [Play](https://konstantinoreshnikov.github.io/KonstantinOreshnikov/chess-odyssey/) · [PR #31](https://github.com/KonstantinOreshnikov/KonstantinOreshnikov/pull/31) · [Focused QA 24/24](https://github.com/KonstantinOreshnikov/KonstantinOreshnikov/actions/runs/45670474986) · [Full regression 3/3](https://github.com/KonstantinOreshnikov/KonstantinOreshnikov/actions/runs/45670473640) · [Production Pages 3/3](https://github.com/KonstantinOreshnikov/KonstantinOreshnikov/actions/runs/45673333733). Practice HUD parity with PvP: side clocks, turn, captured pieces, last move, replay-aware information and thinner arrows. Real production UAT, latency and independent human/device acceptance remain open. Latest permanent prerelease v1.1.1; latest non-prerelease tagged package v1.1.0. v1.1.3 ZIP is a verified temporary CI artifact. No server, database or security-policy change.

[Practice HUD feedback and QA](games/chess-odyssey/docs/PRACTICE_HUD_V1_1_3.md).

**Historical v1.1.2 production deployment checkpoint (25 November 2026; superseded).** [Play](https://konstantinoreshnikov.github.io/KonstantinOreshnikov/chess-odyssey/) · [PR #28](https://github.com/KonstantinOreshnikov/KonstantinOreshnikov/pull/28) · [Focused QA 24/24](https://github.com/KonstantinOreshnikov/KonstantinOreshnikov/actions/runs/45624812948) · [Full regression 3/3](https://github.com/KonstantinOreshnikov/KonstantinOreshnikov/actions/runs/45624812883) · [Production Pages 3/3](https://github.com/KonstantinOreshnikov/KonstantinOreshnikov/actions/runs/45627594965). Real v1.1.2 two-player UAT, measured production latency and full human/device acceptance remain open. Latest permanent package is [v1.1.1 prerelease](https://github.com/KonstantinOreshnikov/KonstantinOreshnikov/releases/tag/chess-odyssey-v1.1.1); latest non-prerelease tagged package is [v1.1.0](https://github.com/KonstantinOreshnikov/KonstantinOreshnikov/releases/tag/chess-odyssey-v1.1.0). v1.1.2 ZIP is a verified temporary CI artifact, not a permanent GitHub Release.

[Chess Odyssey development map and feedback/fix register](games/chess-odyssey/docs/DEVELOPMENT_HISTORY.md). Earlier dated sections are historical release checkpoints.

**Historical v1.1.1 pre-publication checkpoint (superseded 2026-11-25).** [PR #27](https://github.com/KonstantinOreshnikov/KonstantinOreshnikov/pull/27) · [Full CI 3/3](https://github.com/KonstantinOreshnikov/KonstantinOreshnikov/actions/runs/45561653763) · [Focused hotfix QA](https://github.com/KonstantinOreshnikov/KonstantinOreshnikov/actions/runs/45561653790) · [Verified candidate ZIP](https://github.com/KonstantinOreshnikov/KonstantinOreshnikov/actions/runs/45561653790/artifacts/14997604931). Published web v1.1 and permanent v1.1.0 archive remain unchanged. Real v1.1 two-account UAT reported stalls, slow synchronization and loss of room after F5; incomplete localization was also reported. The candidate fixes these paths and passes synthetic 40-ply PvP, both-browser F5, lost-response replay, clocks and tested RU/EN/AZ controls. Actual production acceptance and full human locale coverage remain open. No merge or deployment authorized yet.

Independent, AI-assisted game projects by Konstantin Oreshnikov. This directory is the single navigation point for all game materials in this portfolio. Every game has independent design, code, release history and QA. The historical games that inspired these projects are references, not claimed licenses or shared source modules.

| Game | What it is | Verified status |
| --- | --- | --- |
| [Caribbean Merchant](games/caribbean-merchant/README.md) | Offline Caribbean trading and strategy; inspired by a remembered Port Royale mobile experience | Latest real HTML v1.2; current documented v1.1 release, v1.2 QA pending |
| [Kingdoms of Ember](games/kingdoms-of-ember/README.md) | Independent 16×12 fantasy turn-based tactics inspired by Ancient Empires II | v1.1 development candidate; original v1.0 preserved; offline launch QA open |
| [Lord of Ultima-inspired strategy](games/lord-of-ultima/README.md) | Calm solo economy, city, army and continental strategy | Research/specification only; no build |
| [Chess Odyssey — Academy & Arena](games/chess-odyssey/README.md) | Public multilingual chess game, Academy, historic games, Stockfish | **v1.1.3 WEB DEPLOYED FOR UAT** — [Play](https://konstantinoreshnikov.github.io/KonstantinOreshnikov/chess-odyssey/) · [Development history](games/chess-odyssey/docs/DEVELOPMENT_HISTORY.md) · [Full QA 3/3](https://github.com/KonstantinOreshnikov/KonstantinOreshnikov/actions/runs/45670473640) · [Pages PASS](https://github.com/KonstantinOreshnikov/KonstantinOreshnikov/actions/runs/45673333733); real acceptance open |
| [Genesis of Worlds](games/genesis-of-worlds/README.md) | Offline planetary strategy and restoration simulation | [v0.9 verified development candidate](https://github.com/KonstantinOreshnikov/KonstantinOreshnikov/actions/runs/45823405126/artifacts/15118309413) · [QA](https://github.com/KonstantinOreshnikov/KonstantinOreshnikov/actions/runs/45823405126); v0.9.5 balance and independent acceptance open; no formal release |

## Historical Chess Odyssey v1.1 web release (2026-11-25)

[Play Chess Odyssey v1.1](https://konstantinoreshnikov.github.io/KonstantinOreshnikov/chess-odyssey/) · [Release notes](games/chess-odyssey/docs/RELEASE_V1_1.md) · [CI 3/3 PASS](https://github.com/KonstantinOreshnikov/KonstantinOreshnikov/actions/runs/45475469995) · [Pages deployment](https://github.com/KonstantinOreshnikov/KonstantinOreshnikov/actions/runs/45478092288). Login/Account and text zoom are published; owner authentication, invitation and 33/33 progress verified. Real second-player production match and physical-device checks remain open by explicit owner decision. The [official v1.1.0 Windows/Stockfish ZIP](https://github.com/KonstantinOreshnikov/KonstantinOreshnikov/releases/download/chess-odyssey-v1.1.0/ChessOdyssey_v1.1.0_Stockfish_Preview.zip) is now available ([tag](https://github.com/KonstantinOreshnikov/KonstantinOreshnikov/releases/tag/chess-odyssey-v1.1.0), SHA-256 `869cea06cf40d37ac0173a3be8842aa9679fa33d2a074288e49b6d0a169de111`, [packaging CI](https://github.com/KonstantinOreshnikov/KonstantinOreshnikov/actions/runs/45481263004)). The historical v1.0.0 archive below is preserved.

## Historical Chess Odyssey v1.0.0 release (2026-11-24)

[Official versioned GitHub Release](https://github.com/KonstantinOreshnikov/KonstantinOreshnikov/releases/tag/chess-odyssey-v1.0.0) · Permanent verified Windows ZIP with SHA-256 `f115a80859502a0c9c5610813a1d513a17c7b3314559f6a273002367b85193a4`.

[Play Chess Odyssey](https://konstantinoreshnikov.github.io/KonstantinOreshnikov/chess-odyssey/) · [Windows package](https://github.com/KonstantinOreshnikov/KonstantinOreshnikov/releases/download/chess-odyssey-v1.0.0/ChessOdyssey_v1.0.0_Stockfish_Preview.zip) · [Release notes](games/chess-odyssey/docs/RELEASE_V1_0_0.md).

33 Academy lessons, 300 historical full-score games (31 annotated, 269 sourced records), responsive mobile chess, RU/EN/AZ and Stockfish. The owner approved immediate public release with actual two-device cloud/PvP outsider-security QA expressly deferred; those checks remain **OPEN**. No other game project was changed for this release.

## Historical Chess Odyssey source checkpoint (2026-11-23)

[PR #18](https://github.com/KonstantinOreshnikov/KonstantinOreshnikov/pull/18) merged v0.9.0 P0–P2 source into `main`. [Chess CI 3/3 PASS](https://github.com/KonstantinOreshnikov/KonstantinOreshnikov/actions/runs/45125453080) (27/27 new Node + 16/16 real Chrome) and Studio smoke PASS; [post-merge main CI 3/3 PASS](https://github.com/KonstantinOreshnikov/KonstantinOreshnikov/actions/runs/45126130111); [46-file game ZIP](https://github.com/KonstantinOreshnikov/KonstantinOreshnikov/actions/runs/45126130111/artifacts/14796195974) expires 2026-12-23, while source/build scripts remain on GitHub. Human devices, trilingual editorial and real Neon E2E still OPEN. Production v1.0 has not been deployed.

## Nostalgic game concepts (ideas only)

[**Browse 10 future game ideas →**](IDEAS_BACKLOG.md) — Iron Bastion, Worms, Dr. Mario, Mega Bomberman, Lode Runner, Block Breaker Deluxe 2, Asphalt: Urban GT, Tower Bloxx, a **Townsmen 1–5 best-of** and a separate **City Builder + SimCity** hybrid. These are concepts inspired by 1990s/2000s console and Java-mobile classics; **no source code, release, or active development is implied**. The five registered game projects and their distinct QA statuses are listed above.

Each game README has a **How the project changed** section with linked milestone evidence: [Caribbean Merchant](games/caribbean-merchant/README.md#how-the-project-changed) · [Kingdoms of Ember](games/kingdoms-of-ember/README.md#how-the-project-changed) · [Chess Odyssey](games/chess-odyssey/README.md#how-the-project-changed) · [Lord of Ultima-inspired strategy](games/lord-of-ultima/README.md#how-the-project-changed). [Genesis of Worlds](games/genesis-of-worlds/README.md#how-the-project-changed). Lord of Ultima remains research/design only; Genesis of Worlds has a verified v0.9 development candidate.

**Before starting work in a new chat:** read [GAME_REGISTRY.md](GAME_REGISTRY.md), the selected game's `STATUS.md`, its technical authority and QA. Check current branch HEAD and actual artifact. Log discrepancies rather than guessing the latest version. On a significant release update registry and status together, verify file and hash, then read back. GitHub does not automatically synchronize chat context.

[Migration provenance and conflicts](MIGRATION_REPORT.md) · [History](CHANGELOG.md) · [Machine-readable registry](games.json).

## Local development • 2026-12-24 Baku

[Ten concepts](TEN-SPECS.md) · [Дуга прилива 0.1](games/tidal-arc/README.md) begins development for item 02. Earlier five-project counts are historical. [Chromium offline PASS](games/tidal-arc/results.txt), device UAT open. No release. SHA-256 fbca7aaeb9f0a823deaa1aaf08543c919ba86a66205b637f68643741393ad4b9

## Дуга прилива 0.2.0 · 24 декабря 2026

[Четыре арены, импульс, два уровня ИИ, локальная дуэль и перенос партии](games/tidal-arc/README.md). [Chromium PASS и ограничения](games/tidal-arc/STATUS.md). Кандидат на ручную проверку. SHA-256 1bb152dace2fbaaa9f8761fb5cc0f93eab2526a83365c161a55ba929168493fb

## Tidal Arc 0.2.1 · 24 декабря 2026

[Обновление](games/tidal-arc/CHANGELOG.md). [QA](games/tidal-arc/STATUS.md). SHA-256 ee80d51a067c65fca8e58bfd0edf63d902546b7f8f30a98b755ab2193943b4e3

## Tidal Arc 0.2.2

[Сохранение языка](games/tidal-arc/CHANGELOG.md). [QA](games/tidal-arc/STATUS.md). SHA-256 f58f112fe109ff95f87c4ce0b9ded96c5e7b5114cbd69287789d4aed3b391caa

## Tidal Arc 0.3.0

[Серия 2P](games/tidal-arc/CHANGELOG.md). [Баланс](games/tidal-arc/BALANCE.md). [QA](games/tidal-arc/STATUS.md). SHA-256 3eb49f461b6f9710508e78178b106d91852b36a60d3ae5c70560ae7f54d48e73
