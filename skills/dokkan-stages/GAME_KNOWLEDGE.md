# Dokkan Battle: what the team has learned (game system, teams, stages)

One page to read before any Dokkan job. Sources: the stage notes in `stages/`, the playbooks in
`skills/dokkan-*`, run logs and screenshots in `tools/`. Lines marked **(general)** are standard
game rules, not measured on this account. Everything else was observed on this account.
Live counters (STA, Dragon Stones, medals) always beat the numbers written here.

## 1. Game system

### Resources
| Resource | What it is | Rule here |
|---|---|---|
| STA (stamina) | Paid per stage run. ~1100 on 2026-12-10 | Never refill with Dragon Stones |
| Dragon Stones | Premium currency. 1 per first clear of each difficulty; 257 on 2026-12-10 | Never spend without the user's OK (no Continue, no summon) |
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
- Leader skill: buffs by category/type (Ki +3, HP/ATK/DEF +%). Team 2/4 leader LR PHY Goku has
  an "all Types Ki +3, HP/ATK/DEF +70%" fallback, so it works with any team.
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
| Team tabs on prep screen | team 1 x78, team 4 x258 (2 and 3 not verified) |
| Start! | (385,688) |
| Auto Map / Auto Battle | (245,700) / (297,700), stays on once set |

## 2. Teams per stage

Team List read live on 2026-12-10 (`tools/claude_k8.png`, `claude_k9.png`). Team 4 is the
selected team.

| Team | Leader | Members (type, Lv) | Cost / Links |
|---|---|---|---|
| 1 | LR Vegeta STR Lv1/150 ("...Vegeta's Family" Ki +3, HP +200%, ATK/DEF +170%) | SSR PHY 46, Frieza INT 100, SS Gohan AGL 100, Vegeta AGL 100, Piccolo & Gohan AGL 96 | 228 / 6 |
| 2 | LR PHY Goku Lv150 ("...Saga" Ki +4, +130%; or all Types Ki +3, +70%) | Chiaotzu PHY 93, Krillin INT 93, Vegeta AGL 100, Tien STR 100, Piccolo & Gohan AGL 96 | 251 / 9 |
| 3 | empty | | |
| 4 (selected) | LR PHY Goku Lv150 (same leader skill) | Chiaotzu PHY 93, Krillin INT 93, Piccolo & Gohan AGL 96, Tien STR 100, Vegeta AGL 100 | 251 / 9 |
| 5 | empty | | |

Character names are read from the portraits, types and levels from the badges.
Teams 2 and 4 hold the same six cards in a different order. Team 1 is weak right now because its
leader (LR Vegeta) is Lv1.

| Stage | Team used | Result | Lesson |
|---|---|---|---|
| Beginner boards 1-6, Saiyan/Namek saga | 1 | cleared | Fine for easy stages |
| Terrifying Supervillain SUPER | 1 | 4/4 wins | OK while Vegeta was Lv120 |
| Super Saiyan God SUPER | 1 | **lost** phase 2/4 | Lv1 leader + Lv46 SSR + first supporter = too weak |
| Super Saiyan God SUPER (medal farm to 35/35) | 4 | wins | LR Goku leader carries the hard event |
| Turtle School Z-HARD | 4 | win, 2 stars | |
| Quest Dokkan Story Ch1 Area 4 | 4 | all cleared so far | |

How to pick a team:
1. Default to **team 4** (LR Goku Lv150 leader). It has won every stage it was used on.
2. Do not lead with a card that was just awakened (Lv1). Train it with Turtle School items first.
3. Check the boss type and pick the type that beats it when a stage is lost once.
4. Pick a supporter with a strong leader skill, not only the first row (scripts take the first row).
5. Two losses on the same phase: stop and report the screen, do not keep retrying.

## 3. Stages played (status 2026-12-10)

| Stage | What it gives | Cost | Status | Notes |
|---|---|---|---|---|
| Beginner boards 1-6 + GOAL | Dragon Stones, dupes | various | done up to GOAL | `../dokkan-beginner-quests/SKILL.md` |
| Saiyan / Namek saga | story, GOAL missions | Normal / Z-Hard | Saiyan 1-12, Namek 1, 3 Z-Hard | [story-sagas](stages/story-sagas.md) |
| The Genius Bulma's Battle Prep | board 6 mission, Support Memory | Hard 25 | cleared | [notes](stages/bulma-battle-prep.md) |
| Big Bucks Hercule Challenge | board 6 mission | - | cleared | [notes](stages/hercule-challenge.md) |
| Terrifying Supervillain! (Evil-Stained) | Medal A | Z-HARD 20, SUPER 25 | farmed, 38 owned | [notes](stages/terrifying-supervillain.md) |
| Legendary Savior! Super Saiyan God | Medal B | Z-HARD 20, SUPER 25 | farmed to 39 | [notes](stages/super-saiyan-god.md) |
| Turtle School's Intensive Training | training items, Link Skills | HARD 10, Z-HARD 30 | Z-HARD cleared; **once per day** | [notes](stages/turtle-school-training.md) |
| Quest Dokkan Story Ch1 Area 4 "The Emperor's Wrath" | 1 Dragon Stone per first clear | 8 / 9 / 12 STA | stages 1, 2, 5 all 3/3; stage 3 1/3; stage 4 2/3; stage 6 new | [notes](stages/quest-dokkan-story.md) |

Result of the medal farm: Vegeta is **LR "Super Saiyan God of Successive Mutations" Lv1/150**
(35 + 35 regular medals, no EX medals). Next for him: level up with Turtle School items.

## 4. Which script for which job (run from `tools/`)

| Job | Command |
|---|---|
| One event stage from its difficulty screen | `py -3.13 play_stage.py DIFF_Y TEAM` |
| Farm an event stage N times | `py -3.13 ts_farm.py RUNS DIFF_Y 250 4` (TEAM defaults to 1, pass 4) |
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
