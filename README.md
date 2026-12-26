# auto-bot-dragon-ball-z-dokkan

Auto-play helper for Dragon Ball Z Dokkan Battle running on WSA-Next (Android 15 for Windows), driven through adb.

Current version: **v0.8.0** (see [`CHANGELOG.md`](CHANGELOG.md)).

## Setup
1. Turn on adb (localhost only): `"C:\Program Files\WSA-Next\WSA-Next.exe" developer-mode on`
   - Do not open `WsaSettings.exe` directly: it fails with a `VCRUNTIME140_APP.dll` error.
2. Download Android SDK Platform-Tools and unzip to `tools/platform-tools/` (not in git).
3. `tools/platform-tools/adb.exe connect 127.0.0.1:58526`
4. Python 3.13 with Pillow (`py -3.13 -m pip install pillow`).
   - Optional (only for the scripts below):
     - `py -3.13 -m pip install opencv-python numpy` (`ag_prime_farm.py`, `ag_wheelo_farm.py` via `lead_farm.find_text_y`)
     - `py -3.13 -m pip install rapidocr-onnxruntime` (`ag_farm_loop.py`, imported as `rapidocr_onnxruntime`)
5. Start Dokkan in WSA (window must be open; it renders at 480x720).

## Scripts (`tools/`)
| File | What it does |
|---|---|
| `dk.py` | tap / swipe / screenshot in game-local coordinates (0..480 x 0..720) |
| `auto.py` | plays a visible in-stage run; unknown screens stop without tapping; keep live supervision |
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
| `claude19/chain.py`, `claude19/w.py` | `chain.py MAX PREFIX` clears the NEW top event stage on Z-HARD repeatedly and stops on any dialog or failed clear; `w.py` reads 721 px right-monitor screenshots at two crop offsets |
| `claude19/run1.py`, `claude19/scan.py`, `claude19/seq.sh` | `run1.py`: tap a path to the team screen, press Start!, and watch until done (stops on dialogs); `scan.py`: swipe the event list and save a contact sheet; `seq.sh LOG "out stageY diffY" ...`: run several stages in sequence with a log |
| `ag_farm_loop.py`, `ag_farm_once.py`, `ag_prime_farm.py`, `ag_wheelo_farm.py`, `ag_scan_box.py` | controller farm loops (event / Prime Battle / Dr. Wheelo) and character-box scan. Note: `ag_prime_farm.py` and `ag_wheelo_farm.py` rely on local reference PNGs not tracked in Git (`ag_stage_list_check.png`, `ag_event_stages.png`, `dw156_event_list.png`, `dw155_stage2_select.png`) until converted to `tpl_*.png` |

## Skills (`skills/`)

All 13 skills in this repo with their current versions (repo release **v0.8.0**). Start with `dokkan-stages`, then open the matching record for the stage you want to play.

### Core / environment
| Skill | Version | What it covers |
|---|---:|---|
| [`wsa-android-game-bot`](skills/wsa-android-game-bot/SKILL.md) | 0.3.0 | General WSA + adb game automation: window mapping, screencap, state detection, safety rules, freeze recovery. References: [`dokkan-battle.md`](skills/wsa-android-game-bot/references/dokkan-battle.md) (UI coordinates, battle/Z-Awaken flows), [`dokkan-story-campaign.md`](skills/wsa-android-game-bot/references/dokkan-story-campaign.md) (Quest Dokkan Story loop), [`daily-session-playbook.md`](skills/wsa-android-game-bot/references/daily-session-playbook.md) (full-day order, Scenario OFF, `chain.py`), [`account-status-plan.md`](skills/wsa-android-game-bot/references/account-status-plan.md) (account check + daily plan). |
| [`dokkan-game-update`](skills/dokkan-game-update/SKILL.md) | 0.1.0 | Safe Play Store update when Dokkan forces an update or shows "Can't install". Age verification is a user-only step. |

### Stages and progression
| Skill | Version | What it covers |
|---|---:|---|
| [`dokkan-stages`](skills/dokkan-stages/SKILL.md) | 0.5.0 | Stage index, main play loop and shared rules. Also has [GAME_KNOWLEDGE](skills/dokkan-stages/GAME_KNOWLEDGE.md), [TROUBLESHOOTING](skills/dokkan-stages/TROUBLESHOOTING.md), [BATTLE_IMPROVEMENTS](skills/dokkan-stages/BATTLE_IMPROVEMENTS.md), the [2026-12-19 daily session summary](skills/dokkan-stages/DAILY_SESSION_2026-12-19.md), and one record per event under `stages/`. |
| [`dokkan-team-bardock`](skills/dokkan-team-bardock/SKILL.md) | 0.6.0 | Growth event "Battle-Smart Brawlers! Team Bardock": clear stages 1-6, farm medals/orbs, Dokkan Awaken, Hidden Potential 100%. Completed live on 2026-12-20. |
| [`dokkan-protector-of-future-peace-z-hard`](skills/dokkan-protector-of-future-peace-z-hard/SKILL.md) | - | Prime Battle (Trunks): board and fork checks, and when to stop farming copies. |
| [`dokkan-transcended-warrior-super`](skills/dokkan-transcended-warrior-super/SKILL.md) | - | Prime Battle (Goku): resume the event and verify Extreme Stage on SUPER. |
| [`dokkan-beginner-quests`](skills/dokkan-beginner-quests/SKILL.md) | 0.3.0 | Beginner/GOAL-board missions done safely under supervision. |

### Characters and teams
| Skill | Version | What it covers |
|---|---:|---|
| [`dokkan-characters`](skills/dokkan-characters/SKILL.md) | 0.1.0 | Notes on some high-rarity cards, one file per card under `characters/`. The full box is not catalogued yet. |
| [`dokkan-teams`](skills/dokkan-teams/SKILL.md) | 0.2.0 | Type-counter rule for every stage, team-building rules, how to win stages, and one file per team slot under `teams/`. |

### Medal farming and awakening
| Skill | Version | What it covers |
|---|---:|---|
| [`dokkan-medal-farm-awaken`](skills/dokkan-medal-farm-awaken/SKILL.md) | 0.3.0 | Farming medals to Dokkan Awaken a UR toward LR (recorded Vegeta LR chain). Check live card and medal counts before acting. |
| [`dokkan-terrifying-supervillain-z-hard`](skills/dokkan-terrifying-supervillain-z-hard/SKILL.md) | 0.1.0 | Farming Vegeta Medal A on Terrifying Supervillain Z-HARD. |
| [`dokkan-terrifying-supervillain-super`](skills/dokkan-terrifying-supervillain-super/SKILL.md) | 0.1.0 | Farming Vegeta Medal A on Terrifying Supervillain SUPER. |
| [`dokkan-super-saiyan-god-medal-b`](skills/dokkan-super-saiyan-god-medal-b/SKILL.md) | 0.1.0 | Farming Medal B from the Super Saiyan God event (LR step). |

## Examples
```
cd tools
py -3.13 dk.py shot
py -3.13 auto.py 200 3
```

## Safety rules
The bot never makes a Summon, buys with any currency, sells characters, or spends Dragon Stones unless the user explicitly approves that specific action. A general "continue" or a mission requirement is not approval. Run autoplay only under live visual supervision; stop on unfamiliar screens.

Team roles: see `ROLES.md`.
