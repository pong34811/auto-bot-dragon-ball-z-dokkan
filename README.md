# auto-bot-dragon-ball-z-dokkan

Auto-play helper for Dragon Ball Z Dokkan Battle running on WSA-Next (Android 15 for Windows), driven through adb.

Current version: **v0.3.0** (see [`CHANGELOG.md`](CHANGELOG.md)).

## Setup
1. Turn on adb (localhost only): `"C:\Program Files\WSA-Next\WSA-Next.exe" developer-mode on`
   - Do not open `WsaSettings.exe` directly: it fails with a `VCRUNTIME140_APP.dll` error.
2. Download Android SDK Platform-Tools and unzip to `tools/platform-tools/` (not in git).
3. `tools/platform-tools/adb.exe connect 127.0.0.1:58526`
4. Python 3.13 with Pillow (`py -3.13 -m pip install pillow`).
5. Start Dokkan in WSA (window must be open; it renders at 480x720).

## Scripts (`tools/`)
| File | What it does |
|---|---|
| `dk.py` | tap / swipe / screenshot in game-local coordinates (0..480 x 0..720) |
| `auto.py` | plays a visible in-stage run; unknown screens stop without tapping; keep live supervision |
| `campaign.py` | opens the next story stage and runs `auto.py` (WIP: Start button detection not working yet) |
| `tpl_item.png`, `tpl_phase.png` | image templates for "in stage" and "battle" detection |
| `zawaken.py` | trains a unit to max and Z-Awakens |
| `sa_up.py` | levels Super ATK with duplicate cards |
| `hipo_routes.py`, `hipo_all.py` | unlock Hidden Potential routes |
| `hipo_activate.py` | activates available Hidden Potential nodes |
| `dokkan_awaken.py` | Dokkan Awakening helper |
| `play_stage.py` | runs one stage from the visible difficulty screen; teams 1 and 4 have been verified |
| `ts_farm.py` | repeats a selected event stage; supervise and inspect each result |
| `story_run.py`, `story_auto.py`, `story_loop.py`, `saga_stages.py`, `goal_run.py` | story unlocks, selected saga stages, and GOAL-board attempts |
| `update_game.py` | checks and safely updates Dokkan through Play Store on WSA; never uninstalls or disables Play Protect |
| `screen.py`, `tpl_*.png` | known-screen classifier and safe actions used by stage helpers; unknown screens return no action |
| `test_fail_closed.py` | offline regression tests for unknown-screen stop behavior and known safe taps |

## Skill guide

See [`skills/dokkan-beginner-quests/SKILL.md`](skills/dokkan-beginner-quests/SKILL.md) for the safe Beginner-mission workflow, prerequisites, commands, and verification steps.

See [`skills/wsa-android-game-bot/SKILL.md`](skills/wsa-android-game-bot/SKILL.md) for the general WSA + adb game-automation procedure (window mapping, screencap, state detection, safety rules). Dokkan UI coordinates and flows are in [`skills/wsa-android-game-bot/references/dokkan-battle.md`](skills/wsa-android-game-bot/references/dokkan-battle.md).

See [`skills/dokkan-game-update/SKILL.md`](skills/dokkan-game-update/SKILL.md) for the safe Play Store update workflow. Age verification is a user-only step; automation must stop without tapping its dialog.

## Stage and medal playbooks

- [Dokkan stage index and shared rules](skills/dokkan-stages/SKILL.md) — read this first, then the linked event record.
- [Medal farming and Vegeta LR awakening](skills/dokkan-medal-farm-awaken/SKILL.md) — recorded medal chain and safe farming procedure; verify live card/counts before acting.
- [Terrifying Supervillain Z-HARD](skills/dokkan-terrifying-supervillain-z-hard/SKILL.md) and [SUPER](skills/dokkan-terrifying-supervillain-super/SKILL.md) — Medal A.
- [Super Saiyan God Medal B](skills/dokkan-super-saiyan-god-medal-b/SKILL.md) — separate event for the LR step.

## Examples
```
cd tools
py -3.13 dk.py shot
py -3.13 auto.py 200 3
```

## Safety rules
The bot never makes a Summon, buys with any currency, sells characters, or spends Dragon Stones unless the user explicitly approves that specific action. A general "continue" or a mission requirement is not approval. Run autoplay only under live visual supervision; stop on unfamiliar screens.

Team roles: see `ROLES.md`.
