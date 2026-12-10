# auto-bot-dragon-ball-z-dokkan

Auto-play helper for Dragon Ball Z Dokkan Battle running on WSA-Next (Android 15 for Windows), driven through adb.

Current version: **v0.2.1** (see [`CHANGELOG.md`](CHANGELOG.md)).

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
| `auto.py` | plays the stage that is open now: closes popups, picks fork arrows, attacks; stops when out of a stage |
| `campaign.py` | opens the next story stage and runs `auto.py` (WIP: Start button detection not working yet) |
| `tpl_item.png`, `tpl_phase.png` | image templates for "in stage" and "battle" detection |
| `zawaken.py` | trains a unit to max and Z-Awakens |
| `sa_up.py` | levels Super ATK with duplicate cards |
| `hipo_routes.py`, `hipo_all.py` | unlock Hidden Potential routes |
| `hipo_activate.py` | activates available Hidden Potential nodes |
| `dokkan_awaken.py` | Dokkan Awakening helper |

## Skill guide

See [`skills/dokkan-beginner-quests/SKILL.md`](skills/dokkan-beginner-quests/SKILL.md) for the safe Beginner-mission workflow, prerequisites, commands, and verification steps.

See [`skills/wsa-android-game-bot/SKILL.md`](skills/wsa-android-game-bot/SKILL.md) for the general WSA + adb game-automation procedure (window mapping, screencap, state detection, safety rules). Dokkan UI coordinates and flows are in [`skills/wsa-android-game-bot/references/dokkan-battle.md`](skills/wsa-android-game-bot/references/dokkan-battle.md).

Examples:
```
cd tools
py -3.13 dk.py shot
py -3.13 auto.py 200 3
```

## Safety rules
The bot never makes a Summon, buys with any currency, sells characters, or spends Dragon Stones unless the user explicitly approves that specific action. A general "continue" or a mission requirement is not approval.

Team roles: see `ROLES.md`.
