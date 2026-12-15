# Changelog

All notable changes to this project are documented here. Versions follow git tags `vX.Y.Z`.

## 0.3.0 - 2026-12-16

- Added the [stage index](skills/dokkan-stages/SKILL.md), event records, medal-farming guide, and difficulty playbooks for Terrifying Supervillain and Super Saiyan God.
- Documented the bot-recorded LR Vegeta medal chain. Card and medal counts are historical snapshots, not live status; recheck them before acting. EX Awakening Medals remain forbidden.
- Added supervised stage, event-farming, story, and GOAL-board helpers. Team 4 is supported where verified; unknown screens, defeats, and Age Restriction dialogs fail closed, with offline regression coverage.
- Improved `dk.py` WSA screenshot handling with bounded retries and an exact-game-window fallback, failing closed if no reliable capture is available.
- Added the `dokkan-game-update` skill and `tools/update_game.py` for Play Store checks and a single safe retry after a Play Protect verification timeout. The already-up-to-date path was exercised on WSA; the actual upgrade path is not covered by automated tests.
- Validation: `py -3.13 -m py_compile tools/*.py` and `py -3.13 tools/test_fail_closed.py` (26 tests). The tests use synthetic screenshots and saved templates; live actions still require the assigned controller and visual supervision.

## 0.2.1 - 2026-12-10

- Skill `dokkan-beginner-quests` updated to 0.2.1: require action-specific user approval for summons, purchases, sales, and Dragon Stone spending; verify panel counters after event clears; warn against unattended `auto.py` operation on unknown screens.
- README: clarify that a general continuation request or in-game mission does not authorize a restricted action.

## 0.2.0 - 2026-12-10

- Skill `dokkan-beginner-quests` updated to 0.2.0: boards 5-6 workflows (Dokkan Awaken to LR, Extreme Z-Awaken, Hidden Potential route unlock then activation, mission stages), helper-script preconditions, and new pitfalls.
- `dk.py`: display detection now falls back to the `mDisplayId` window format and picks the screencap HWC display from the game window's `displayId`, so screenshots and taps stay on the same display.
- README: version line.

## 0.1.0 - 2026-12-09

- Initial bot: adb helpers (`dk.py`), stage autoplay (`auto.py`), WIP campaign runner (`campaign.py`), image templates.
- Beginner-board helpers: `zawaken.py`, `sa_up.py`, `hipo_routes.py`, `hipo_all.py`, `hipo_activate.py`, `dokkan_awaken.py`.
- Skill `dokkan-beginner-quests` 0.1.0 and `ROLES.md`.
