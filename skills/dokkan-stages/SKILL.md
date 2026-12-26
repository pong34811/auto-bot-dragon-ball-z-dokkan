---
name: dokkan-stages
description: Read the right Dokkan stage guide and the main play loop before controlling the game.
version: 0.5.0
author: Warit (pong34811), Claude, Hermes Agent
license: MIT
platforms: [windows]
metadata:
  hermes:
    tags: [Dokkan, WSA, Android, Stage Guide]
    related_skills:
      - dokkan-medal-farm-awaken
      - dokkan-terrifying-supervillain-z-hard
      - dokkan-terrifying-supervillain-super
      - dokkan-super-saiyan-god-medal-b
      - dokkan-game-update
---

# Dokkan stage guides

Use this index for the shared safety rules, then open the matching stage record and (when listed) the difficulty-specific playbook before playing. Stage records contain observed routes and history; difficulty playbooks contain the pre-run checklist. Do not treat old screenshots or medal counts as live state.

## Stage guides

| Stage | Observed stage record | Read before playing |
|---|---|---|
| Terrifying Supervillain! / Evil-Stained Divine Power | [Stage notes](stages/terrifying-supervillain.md) | [Z-HARD](../dokkan-terrifying-supervillain-z-hard/SKILL.md) · [SUPER](../dokkan-terrifying-supervillain-super/SKILL.md) |
| Super Saiyan God event | [Stage notes](stages/super-saiyan-god.md) | [Medal B playbook](../dokkan-super-saiyan-god-medal-b/SKILL.md) |
| Pride-Staked Awakening (Prime Battle / Vegeta) | [Stage notes](stages/pride-staked-awakening.md) | Historical medal route; check the current Vegeta card record before farming or awakening. |
| The Immortal Bio-Warrior (Prime Battle / Bio-Broly) | [Stage notes](stages/bio-broly-prime-battle.md) | Check the current owned-card and medal counts live; do not assume an SSR/LR copy is present. |
| Return of the Sinister Scientist (Prime Battle / Dr. Wheelo) | [Stage notes](stages/sinister-scientist.md) | LR route completed; current card state is in the character catalog. |
| The Genius Bulma’s Battle Prep | [Stage notes](stages/bulma-battle-prep.md) | Read this record before selecting the event |
| Big Bucks Hercule Challenge | [Stage notes](stages/hercule-challenge.md) | Read this record before selecting the event |
| Turtle School's Intensive Training (daily, training items) | [Stage notes](stages/turtle-school-training.md) | Daily stage. Check the lineup on the prep screen; old `play_stage.py 298 4` commands refer to the prior Team 4 slot. |
| Quest Dokkan Story (main story, Auto Map) | [Stage notes](stages/quest-dokkan-story.md) | Verify the active team first; old `story_loop.py 4 ...` examples refer to the prior Team 4 slot. |
| Saiyan Saga / Namek Saga story stages | [Stage notes](stages/story-sagas.md) | Check the requested saga, stage number, and difficulty first |
| Pan's Secret Adventure (Growth, Rank EXP) | [Stage notes](stages/pans-secret-adventure.md) | Limited attempts; HARD cleared |
| God-Level Intensive Training (Growth, Skill Orbs) | [Stage notes](stages/god-level-intensive-training.md) | Limited attempts; HARD cleared (`1/9` missions) |
| Venture into the Snowfield! Goku's Gratitude | [Stage notes](stages/snowfield-gokus-gratitude.md) | Special Story; drops `Snowman 2026` (`0/9` missions) |
| Tale of Super Warriors [GT Edition] | [Stage notes](stages/tale-of-super-warriors-gt.md) | Stage 1 `2/2`, Stage 2 `1/2`; Z-HARD & Stage 3+ open |
| Tale of Super Warriors [DBS Edition] | [Stage notes](stages/tale-of-super-warriors-dbs.md) | Stages 1–2 `2/2`, Stage 3 `0/2` unlocked |
| Awakened Power! A Trial Towards New Horizons | [Stage notes](stages/awakened-power-trial.md) | Once per day (Bonus, HARD 40 STA) |
| Vanguard of the Space Pirate | [Stage notes](stages/vanguard-space-pirate.md) | 3/day, HARD 40 STA. `Low-Class Warrior` restriction was controller-reported; it is not visible in the saved difficulty screenshot, so verify on-screen before changing teams. |
| Battle-Smart Brawlers! Team Bardock (Growth) | [Stage notes](stages/team-bardock.md) | [dokkan-team-bardock](../dokkan-team-bardock/SKILL.md) · Check medal/orb requirements before farming |

Create new stage records from [the template](stages/_template.md). After a run, record only observed results: difficulty, STA, team, result, medal counter, and any unfamiliar dialog.

## Control the game (main play loop)

Every action: **screenshot -> OCR -> decide -> tap -> verify**. No screenshot = no tap. Never tap blind, never move/resize the window (480x720 templates).

### One stage, end to end
1. Read the stage list: title, difficulty rows, Clear Reward `x/3`. Pick by title/number, never a fixed row after an unlock.
2. Tap the stage, then the difficulty row: story `166 / 298 / 430`, events `168 / 298 / 430 / 562`.
3. Pick the team by enemy type first ([type-counter rule](../dokkan-teams/SKILL.md)): stage type log, else `Stage Details`, else the type icon in the first battle capture. Log the type after the run.
4. Prep screen: check the 5-card lineup, the supporter, and the `Start!` button. Team tabs (y 180): 1 x78, 2 x139, 3 x200, 4 x260, 5 x320; `List of Teams` x395. Slot 4 is the counter slot, Team 5 holds Goku + Team Bardock; an empty team gives a disabled Start!.
5. `Start!` is at `(385,688)` on the normal prep screen; on some board layouts the same action is a `START` label around `(240,370)`. If the tap lands on a card, back out first (keyevent 4) and retry the visible button.
6. Board/Auto Battle runs itself. Handle: Battle Results, `Link Skill LEVEL UP` / `You are now RANK xx` (tap centre 240,400), `Clear Reward` (tap 240,400 or run `band.py`), `Mission Completed` OK (240,597), friend request Cancel (150,470), then the stage result OK (328,677 or 240,677) - never `Attempt Again`.
7. Re-read the stage list and confirm the counter went up. A win icon is not proof.

### Scripts (run from `tools/`)
| Job | Command |
|---|---|
| One event stage from its difficulty screen | `py -3.13 play_stage.py DIFF_Y TEAM` |
| Farm an event stage N times | `py -3.13 ts_farm.py RUNS DIFF_Y 250 TEAM` (TEAM 2/3 for LR PHY Goku) |
| Story stage, one run | `py -3.13 story_auto.py STAGE_Y DIFF_Y TEAM` |
| Story stages back to back, stop at first loss | `py -3.13 story_loop.py TEAM STAGE_Y:DIFF_Y ...` |
| Continue an already-running stage | `py -3.13 auto.py 250 3.0 15` |
| Screenshot | `py -3.13 dk.py shot` |

`auto.py`, `play_stage.py`, `ts_farm.py` stop on unknown screens and never tap an unrecognized state. Other helpers (fixed taps) are not unattended-safe.

### Relaunch / recovery
- `adb -s 127.0.0.1:58526 shell monkey -p com.bandainamcogames.dbzdokkanww -c android.intent.category.LAUNCHER 1`
- If `Suspended game found. Resume previously suspended game?` appears: tap `OK` (330,456). If `Link Your Data`: Cancel (150,547). Close News (240,670).
- Still frozen: close only `WsaClient.exe`; never kill `vmmemWSA` or use admin. If Android still does not answer, stop and ask the lead (only the user can approve a full WSA shutdown).
- Taps swallowed by an invisible `PlaceholderActivity` task: `adb shell am stack remove <RootTask id>` (never remove the Home task or the Dokkan task).

### Known stuck screens (2026-12-25)
- `God of Destruction Awakens` (Battle of Gods saga): `2 More tiles` with grey buttons and two blue arrows is a fork, not a frozen game. Tap an arrow (lower right `(314,396)` = item tile) or run `auto.py`. See TROUBLESHOOTING #25.
- Any screen that shows only a board/fork with no readable buttons: stop, screenshot, and ask the lead rather than guessing an arrow.

### Prior status (2026-12-25 evening; superseded by the 2026-12-26 live run below)
Rank 196, Power Level 108,098, Dragon Stones 696 (last confirmed 16:02, 0 spent), Zeni 93,771,874, STA 702 (max 112). Story through Area 23-7; 23-8 and Area 24 pending. Prime Battle PHY: all 3 events done. The game is waiting at a fork in `God of Destruction Awakens` (NORMAL).

## Start here

Read [GAME_KNOWLEDGE.md](GAME_KNOWLEDGE.md) first: game system, team per stage, current account status, and scripts. Current per-card facts: [character catalog](../dokkan-characters/SKILL.md). Current team slots and strategy: [team guide](../dokkan-teams/SKILL.md). When a run stops, open [TROUBLESHOOTING.md](TROUBLESHOOTING.md): every problem seen so far with its fix. Planned battle upgrades (Link order, Ki spheres): [BATTLE_IMPROVEMENTS.md](BATTLE_IMPROVEMENTS.md). Latest full-day session summary (Thai): [DAILY_SESSION_2026-12-19.md](DAILY_SESSION_2026-12-19.md).

## Vegeta status

- Current catalog (2026-12-16): LR STR **"Super Saiyan God of Successive Mutations"** Lv150 (35 Evil-Stained + 35 Super Saiyan God medals, no EX medals). Do not confuse this with the separate LR INT **"Awakened Saiyan Blood"** Super Saiyan Vegeta (Lv58). Do not infer any new Awakening action from these records.

## Rules for every stage

- antigravity is the sole game controller (ROLES.md, 2026-12-11); it asks claude on problems. Everyone else works offline.
- Never use EX Awakening Medals. Do not spend Dragon Stones (including Continue or STA refill), summon, buy with any currency (including Trade Points), or sell characters without the user’s explicit approval for that specific action. A mission objective or a general “continue” is not approval.
- After a loss, choose No / Give Up; never confirm a Dragon Stone Continue. For an unfamiliar two-button dialog choose Cancel. `auto.py`, `play_stage.py`, and `ts_farm.py` use known-screen templates and stop without tapping an unrecognized state. Other navigation helpers may still have fixed taps: the human operator must stop and capture any unfamiliar screen, and never run helpers unattended.
- A battle win or reward icon is not proof that a mission or medal count changed. Finish the result flow, reopen the board/card, and read the exact counter.
- Use the lowest difficulty that is safe for the current team; only try a harder difficulty after a verified clean clear and a fresh team check.

## Team basics

- **Leader skill:** choose a leader whose skill applies to the team; a newly awakened Lv1 unit is not automatically a strong leader.
- **Type advantage:** AGL > STR > PHY > INT > TEQ > AGL. Check the boss type before selecting the team.
- **Ki:** 12 Ki triggers a Super Attack. Same-colour spheres give more Ki; keep rotations and types in mind.
- **Training:** inspect the selected character and partners first. Prefer Training Items; never use a character or limited item unless the user approved it.
- **Friend supporter:** choose a strong leader skill, not simply the first row.
- **Verification:** report the stage result, medal counters, STA spent, items used, and anything not verified. Do not report LR until the card itself displays LR.

### Live verification and Prime Battle prompt (2026-12-26)
- The `God of Destruction Awakens` NORMAL board with `2 More tiles` and two blue arrows was a usable fork, not a freeze. One lower-right arrow tap `(314,396)` moved the character; the board then cleared and stage 1 read `1/2` (`tools/ag_live_20261226_start.png`, `tools/ag_live_20261226_fork_cleared.png`).
- Area 23-8 `Fighting Runs in the Family` already read `3/3`. Areas 24, 25, and 26 were cleared 8/8 each on SUPER, Team 2, Boost OFF.
- On the first Area 24 stage `story_auto.py` waited more than 3 minutes on a popup. Cause (lead check 2026-12-26, seven saved captures): this is the stage-mission popup `Completed 1/1` with one `OK`, not the Clear Reward band. On 480x721 captures it sits one row lower, so the old check in `story_loop.py` missed it, and `story_auto.py` / `play_stage.py` had no check at all. `screen.safe_action()` now returns `ok_popup` at `(240,597)`; offline tests pass, live run still to confirm.
- During Prime Battle Extreme, the temporary `tools/shot.png` capture showed an overlay `Check the Stage Clear Info!` with `Cancel` / `To Stage Clear Info`. Cancel returned to stage details; the saved `...cancelled*.png` files show the post-Cancel details. On Bringer of Destruction and Nightmares stage 4, the stage counter remained `0/1` after three 25-STA runs; no result screen was captured. Looming Menace stage 4 consumed 25 STA with Team 5 and stopped on the same overlay; a later try with Team 3 cleared it `1/1`. Do not report those as wins or confirmed losses. The trigger is not confirmed; stop and consult the lead before resuming.
- Final home screenshot `tools/ag_live_20261226_home.png`: Rank 208, Power Level 118,298, Dragon Stones 792, Zeni 96,452,530, STA 876/119. The session stopped above the planned ~200 STA because Prime Battle had no verified result and automation reached the unrecognized prompt.
