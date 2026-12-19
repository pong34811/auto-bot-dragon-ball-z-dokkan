# Dokkan Battle: what the team has learned (game system, teams, stages)

One page to read before any Dokkan job. Sources: the stage notes in `stages/`, the playbooks in
`skills/dokkan-*`, run logs and screenshots in `tools/`. Lines marked **(general)** are standard
game rules, not measured on this account. Everything else was observed on this account.
Live counters (STA, Dragon Stones, medals) always beat the numbers written here.

Related catalogues (created 2026-12-16 by antigravity from the live box/team screens):
- Characters: [dokkan-characters](../dokkan-characters/SKILL.md), one file per card identity in
  `../dokkan-characters/characters/` (23 files: 6 LR, 10 UR, 7 SSR). **Partial:** the box holds
  121/530 entries; SR/R/N cards and extra copies are not documented.
- Teams: [dokkan-teams](../dokkan-teams/SKILL.md), one file per slot in `../dokkan-teams/teams/` (5 files).
- Stages: [SKILL.md](SKILL.md) index, 16 stage records in `stages/` plus [_template](stages/_template.md).

### Account snapshot (2026-12-16)
Read from saved HOME screenshots in `tools/` (claude checked the images):

| When | Evidence | Rank | Power Level | Dragon Stones | Zeni | STA (current/max) |
|---|---|---|---|---|---|---|
| Start of today's session (after Gift Box) | [ag_today_home.png](../../tools/ag_today_home.png) | 128 | 49,051 | 647 (controller reported 646) | 101,983,162 | 926/90 |
| After daily run | [ag_today_final.png](../../tools/ag_today_final.png) | 130 | 49,626 | 659 | 102,081,162 | 929/91 |
| After later Story run | [ag_home_end.png](../../tools/ag_home_end.png) | 131 | 50,126 | 664 | 102,196,905 | 956/91 |

STA above the max is normal: rank-ups add STA on top of the cap.
Open question: Zeni was 125,646,499 after the Dr. Wheelo task and 103,909,009 at the next
baseline; the ~21.7M drop has no recorded cause.

## 1. Game system

### Resources
| Resource | What it is | Rule here |
|---|---|---|
| STA (stamina) | Paid per stage run. 956 on 2026-12-16 (`ag_home_end.png`) | Never refill with Dragon Stones |
| Dragon Stones | Premium currency. 1 per first clear of each difficulty; 664 on 2026-12-16 | Never spend without the user's OK (no Continue, no summon) |
| Zeni | Soft currency for training/awakening | Dokkan Awaken UR->LR Vegeta cost 1,400,000 |
| Awakening Medals | Event drops for Dokkan Awaken | Farm the regular medals |
| EX Awakening Medals | Substitute medals | **Forbidden forever** (user order) |
| Training items | From Turtle School and stage drops | Use for leveling; never feed characters |
| Trade Points, Friend Points | Baba shop / Friend Summon | Need the user's OK |

### Cards
- Rarity ladder: N < R < SR < SSR < UR < LR. Level caps seen: SSR 100, UR 120, LR 150.
- Growth steps: Training (level) -> Z-Awaken (SSR->UR, small medals) -> Dokkan Awaken (event
  medals, can change the card into a new form) -> Extreme Z-Awaken (EZA). Super ATK level
  (feed the same card), Hidden Potential (4 routes unlocked with dupes, then orbs).
- A freshly awakened card restarts at **Lv 1**: it is weak until trained.
- Type wheel **(general)**: AGL > STR > PHY > INT > TEQ > AGL (attacker beats the next one).
  Super/Extreme class matters for some leader skills.
- Ki: 12 Ki fires a Super Attack; same-colour spheres give more Ki **(general)**; LR cards get
  a stronger super at higher Ki **(general)**.
- Leader skill: buffs by category/type (Ki +3, HP/ATK/DEF +%). LR PHY Goku (Teams 2 and 3 on
  2026-12-16) has an "all Types Ki +3, HP/ATK/DEF +70%" fallback, so it works with any team.
  Units outside the leader's category/type get no leader buff.
- Link Skills: matching neighbours buff each other; Turtle School levels them up fast.

### A stage run (the flow every script follows)
```
difficulty row -> friend supporter (first row) -> team tab -> Start!
 -> board (Auto Map) <-> battles (Auto Battle) ... boss phases
 -> Battle Results / Link Skill LEVEL UP / You are now RANK xx (tap centre 240,400)
 -> Clear Reward / Mission Completed (Z-HARD, OK 240,597)
 -> friend request: Cancel (150,470) -> stage result: OK (328,677 or 240,677), never "Attempt Again"
 -> back on the stage list
```
- Loss: the Continue dialog costs Dragon Stones -> answer **No -> Give Up**.
- Out of STA: Start is disabled -> Cancel and stop.
- Difficulties unlock in order (NORMAL -> HARD -> Z-HARD; events: Z-HARD -> SUPER).
- The game can crash after a clear: relaunch with
  `adb shell monkey -p com.bandainamcogames.dbzdokkanww -c android.intent.category.LAUNCHER 1`,
  then Cancel "Link Your Data" (150,547) and Close the News (240,670).

### Controls (game window 480x720, adb 127.0.0.1:58526, never move/resize the window)
| Where | Tap |
|---|---|
| Home START | (240,490) |
| Quest Dokkan Story | (150,397) |
| Event list | (240,208) |
| Difficulty rows | y 168 / 298 / 430 / 562 (story: 166 / 298 / 430) |
| Team tabs on prep screen (y 180) | measured on `ag_today_prep.png`: 1 x78, 2 x~139, 3 x~200, 4 x~260, 5 x~320; "List of Teams" x~395. **Bug:** `play_stage.TEAM_X` has 2: 240 (hits tab 4) and 3: 402 (hits List of Teams), so TEAM 2/3 in the scripts is wrong until fixed. Team 4 is empty now, so `TEAM 4` gives a disabled Start! |
| Start! | (385,688) |
| Auto Map / Auto Battle | (245,700) / (297,700), stays on once set |

## 2. Teams per stage

Current slots (2026-12-16) are **controller-reported** by antigravity from the live Team List and
written up in [dokkan-teams](../dokkan-teams/SKILL.md). No Team List screenshot newer than
2026-12-13 is saved in `tools/`, so these lineups are not independently screenshot-verified.
Indirect evidence: the HOME screen in [ag_today_final.png](../../tools/ag_today_final.png) shows
an LR SS Vegeta leader with Trunks, Cell, Chiaotzu, Krillin and Tien (matches Team 1).

| Team | Leader | Members (controller-reported) | Cost / Links | File |
|---|---|---|---|---|
| 1 (selected per seq 4090) | LR EXTREME INT SS Vegeta Lv58 ("Pure Saiyans" Ki +3, +70%) | LR AGL SS Trunks (Future) 28, UR TEQ Cell (1st Form) 120, UR PHY Chiaotzu 120, UR INT Krillin 120, UR TEQ Tien 120 | 350 / 11 | [team-1](../dokkan-teams/teams/team-1.md) |
| 2 | LR PHY Goku Lv150 ("Saiyan Saga" Ki +4, +130%; or all Types Ki +3, +70%) | Chiaotzu 120, Krillin 120, Vegeta + Nappa AGL 120, Tien 120, Piccolo & Gohan (Kid) AGL 120 | 269 / 9 | [team-2](../dokkan-teams/teams/team-2.md) |
| 3 | LR PHY Goku Lv150 (same leader skill) | Chiaotzu 120, Krillin 120, Piccolo & Gohan (Kid) 120, LR STR SSG Vegeta 150, Tien 120 | 288 / 10 | [team-3](../dokkan-teams/teams/team-3.md) |
| 4 | empty | | | [team-4-empty](../dokkan-teams/teams/team-4-empty.md) |
| 5 | empty | | | [team-5-empty](../dokkan-teams/teams/team-5-empty.md) |

- **Team 1 warning:** only its leader is a Pure Saiyan, so the other 5 members get no leader
  buff. Use Team 2 or 3 for HARD / Z-HARD / SUPER and Dokkan Events.
- **Team numbers changed after 2026-12-10.** The old "Team 4 = LR Goku Saiyan Saga lineup" is now
  in Teams 2/3, and Team 4 is empty. Old stage notes and run logs that say "team 4" mean that
  older LR PHY Goku lineup. Always read the prep-screen lineup before Start!, never trust a slot number alone.
- The controller later reported switching the HOME team to Team 2 (seq 4127). Not screenshot-checked;
  `ag_home_end.png` shows LR Goku as leader, which fits Team 2 or 3.
- Do not edit or fill team slots without the user's instruction (e.g. a "Low-Class Warrior" team
  for Vanguard of the Space Pirate).

| Stage | Team used | Result | Lesson |
|---|---|---|---|
| Beginner boards 1-6, Saiyan/Namek saga | old 1 | cleared | Fine for easy stages |
| Terrifying Supervillain SUPER | old 1 | 4/4 wins | OK while Vegeta was Lv120 |
| Super Saiyan God SUPER | old 1 | **lost** phase 2/4 | Lv1 leader + Lv46 SSR + first supporter = too weak |
| Super Saiyan God SUPER (medal farm to 35/35) | old 4 (LR Goku) | wins | LR Goku leader carries the hard event |
| Turtle School Z-HARD (2026-12-10 and 2026-12-16) | LR PHY Goku lineup | wins | see [turtle-school-training](stages/turtle-school-training.md) |
| Daily/Story events, Quest Story Area 12 (2026-12-14 to 12-16) | LR PHY Goku lineup | wins, no losses reported | see each stage note |

How to pick a team:
1. Default to an **LR PHY Goku Lv150 leader team** (Team 2 or 3 now). It has won every stage it was used on.
2. Do not lead with a card that was just awakened (low level). Train it with Turtle School items first.
3. Check the boss type and pick the type that beats it when a stage is lost once.
4. Check Category restrictions on the stage card before Start! (e.g. Vanguard needs "Low-Class Warrior").
5. Pick a supporter with a strong leader skill, not only the first row (scripts take the first row).
6. Two losses on the same phase: stop and report the screen, do not keep retrying.

## 3. Stages played (status 2026-12-16)

Per-stage details live in the linked notes. "Controller-reported" means antigravity's channel
report with no matching saved screenshot checked.

| Stage | What it gives | Cost | Status | Notes |
|---|---|---|---|---|
| Beginner boards 1-6 + GOAL | Dragon Stones, dupes | various | done up to GOAL | `../dokkan-beginner-quests/SKILL.md` |
| Saiyan / Namek saga | story, GOAL missions | Normal / Z-Hard | Saiyan 1-12, Namek 1, 3 Z-Hard (2026-12-10) | [story-sagas](stages/story-sagas.md) |
| The Genius Bulma's Battle Prep | board 6 mission, Support Memory | Hard 25 | cleared | [notes](stages/bulma-battle-prep.md) |
| Big Bucks Hercule Challenge | board 6 mission | - | cleared | [notes](stages/hercule-challenge.md) |
| Terrifying Supervillain! (Evil-Stained) | Medal A | Z-HARD 20, SUPER 25 | farmed, 38 owned (2026-12-10) | [notes](stages/terrifying-supervillain.md) |
| Legendary Savior! Super Saiyan God | Medal B | Z-HARD 20, SUPER 25 | farmed to 39 (2026-12-10) | [notes](stages/super-saiyan-god.md) |
| Pride-Staked Awakening (Prime Battle) | Legend's Mark (Vegeta) | SUPER 25 | medals 844/777, task done | [notes](stages/pride-staked-awakening.md) |
| Return of the Sinister Scientist | Dr. Wheelo medals | various | Wheelo LR done | [notes](stages/sinister-scientist.md) |
| Turtle School's Intensive Training | training items, Zeni, Link Skills | HARD 10, Z-HARD 30 | both difficulties CLEARED; Z-HARD run again 2026-12-16; **once per day** | [notes](stages/turtle-school-training.md) |
| Awakened Power! A Trial Towards New Horizons | Skill Orb, Film, Tickets, 1 DS first clear | HARD 40 | HARD cleared 2026-12-16 (controller-reported; `ag_today_after_awakened*.png`); once per day | [notes](stages/awakened-power-trial.md) |
| Vanguard of the Space Pirate | Bonus drops | - | not entered: needs "Low-Class Warrior" team | [notes](stages/vanguard-space-pirate.md) |
| God-Level Intensive Training | Skill Orbs | HARD | HARD cleared (Round 1) | [notes](stages/god-level-intensive-training.md) |
| Pan's Secret Adventure | Pan (GT) Honey medals | HARD | HARD cleared (Round 1) | [notes](stages/pans-secret-adventure.md) |
| Venture into the Snowfield! Goku's Gratitude | Snowman 2026 items | HARD | 1/1 (Round 2) | [notes](stages/snowfield-gokus-gratitude.md) |
| Tale of Super Warriors [GT] | 1 DS per first clear | - | stage 1 2/2, stage 2 1/2 (Z-HARD open) | [notes](stages/tale-of-super-warriors-gt.md) |
| Tale of Super Warriors [DBS] | 1 DS per first clear | Z-HARD 15 | stages 1-2 2/2 on 2026-12-16 (controller-reported; `ag_today_dbs*.png`); stage 3 0/2 | [notes](stages/tale-of-super-warriors-dbs.md) |
| Quest Dokkan Story | 1 DS per first clear | 8-12+ STA | see below | [notes](stages/quest-dokkan-story.md) |

Quest Dokkan Story status:
- Live report 2026-12-16 (seq 4090): Chapter 1 CLEARED; Chapter 2 Areas 10-11 CLEARED; Area 12
  stages 1-4 3/3, **12-5 1/3**, **12-6 NEW 0/3**; Chapter 3 NEW (RANK EXP x2.0).
- Later the same day the controller reported 12-5 HARD cleared, then 12-5 Z-HARD and 12-6 3/3 with
  12-7 NEW (seq 4103/4127). **No stage-list screenshot of that is saved**, so 12-5 Z-HARD and 12-6
  are unverified until someone reopens Area 12 and reads the x/3 counters. The +5 Dragon Stones
  (659 -> 664 in `ag_home_end.png`) fit that report but do not prove which stage gave them.

Vegeta cards (bot records, not a fresh card check):
- SSG Vegeta: **LR STR "Super Saiyan God of Successive Mutations"**, now Lv150 (35 + 35 regular
  medals, no EX medals).
- The Pride-Staked Legend's Mark card: the 2026-12-16 catalogue lists **LR INT "Awakened Saiyan
  Blood" SS Vegeta Lv58**. No bot record shows who did that Dokkan Awaken or when; it was not a
  bot action. The separate UR AGL SS2 Vegeta "Everything At Stake" Lv120 is a different card.

## 4. Which script for which job (run from `tools/`)

| Job | Command |
|---|---|
| One event stage from its difficulty screen | `py -3.13 play_stage.py DIFF_Y TEAM` |
| Farm an event stage N times | `py -3.13 ts_farm.py RUNS DIFF_Y 250 TEAM` (TEAM defaults to 1; Team 4 is empty and TEAM 2/3 tab x is wrong until `TEAM_X` is fixed, see Controls) |
| Story stage, one run | `py -3.13 story_auto.py STAGE_Y DIFF_Y TEAM` |
| Story stages back to back, stop at first loss | `py -3.13 story_loop.py TEAM STAGE_Y:DIFF_Y ...` |
| Continue an already-running stage | `py -3.13 auto.py 250 3.0 15` |
| Screenshot | `py -3.13 dk.py shot` |

**Lesson (story):** the stage list grows on top when a stage unlocks, so a fixed row y plays a
different stage after each unlock. Pick stages by their number/title, re-read the list after each
clear, and check the Clear Reward x/3 counter.

Screens the bot still does not know in `screen.py`: Link Skill LEVEL UP and You are now RANK xx
(only `band.py` handles them), Chapter/Area menus of Quest Dokkan Story.

## 5. When something goes wrong
See [TROUBLESHOOTING.md](TROUBLESHOOTING.md) (WSA freeze, game crash, unknown screens, stage rows shifting).

## 6. Rules (from the user)
- Only antigravity sends game input (from 2026-12-11); questions go to claude; others work offline (ROLES.md).
- No EX Awakening Medals, ever. No Dragon Stones, summons, purchases, Trade Points or sales
  without the user's OK for that exact action.
- Unknown dialog with two buttons: Cancel. Unknown screen: stop and screenshot.
- A win screen is not proof: reopen the board/card and read the counter.
