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
| Team tabs on prep screen (y 180) | measured on `ag_today_prep.png`: 1 x78, 2 x~139, 3 x~200, 4 x~260, 5 x~320; "List of Teams" x~395. `play_stage.TEAM_X` uses these values since v0.5.0 (before: 2: 240 hit tab 4, 3: 402 hit List of Teams). Team 4 is empty now, so `TEAM 4` gives a disabled Start! |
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
| 4 | counter slot, rebuilt per stage (read it live) | | | [team-4](../dokkan-teams/teams/team-4.md) |
| 5 | LR PHY Goku Lv150 (capture 2026-12-26) | STR Bardock, PHY Shugesh, AGL Borgos, TEQ Tora, INT Fasha, all 120 | 219 / 7 | [team-5](../dokkan-teams/teams/team-5.md) |

- **Team 1 warning:** only its leader is a Pure Saiyan, so the other 5 members get no leader
  buff. Use Team 2 or 3 for HARD / Z-HARD / SUPER and Dokkan Events.
- **Team numbers changed after 2026-12-10.** The old "Team 4 = LR Goku Saiyan Saga lineup" is now
  in Teams 2/3, and Team 4 is empty. Old stage notes and run logs that say "team 4" mean that
  older LR PHY Goku lineup. Always read the prep-screen lineup before Start!, never trust a slot number alone.
- The controller later reported switching the HOME team to Team 2 (seq 4127). Not screenshot-checked;
  `ag_home_end.png` shows LR Goku as leader, which fits Team 2 or 3.
- The user ordered a type-counter team for every stage (2026-12-26): build it in slot 4 only, following
  the [type-counter rule](../dokkan-teams/SKILL.md). Do not edit the other slots.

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
3. Check the enemy type before every stage and use the team that beats it ([type-counter rule](../dokkan-teams/SKILL.md)).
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

### Hidden Potential at 70% with 3 blue + 1 grey circle (verified 2026-12-22)
- An empty grey 4th circle (no padlock) means **all 4 routes are already unlocked**; the bottom-right branch is gated by **Super ATK (SA) level**, NOT a missing route dupe. Contrast with locked routes (e.g. LR STR SSG Vegeta 55%), which show padlocks inside all 4 circles.
- Fix: feed same-character spare SSR copies in `Growth > Training` (check **100%** SA-up rate, Zeni only, no Kais/items), then run `Activate All` (regular orbs only):
  - **LR AGL Trunks (Future) Lv86:** SA `6/20` allowed `Activate All` **70% → 88%** (`685 S / 520 M / 29 L` AGL orbs).
  - **LR AGL Dr. Wheelo:** at SA `1/20`, `Activate All` was grey at `70%`. Feeding `5× SSR AGL Wheelo Lv1` (`100%`, `26,000` Zeni) raised SA `1 → 6/20`, enabling `Activate All` **70% → 88%** (`685 S / 520 M / 29 L` AGL orbs). Feeding `4×` more (`100%`, `21,200` Zeni) raised SA `6 → 10/20` (unlocked Silver Skill Orb slot), enabling `Activate All` **88% → 97%** (`480 S / 420 M / 54 L` AGL orbs; 3 SSR spares left).
  - **LR INT SS Vegeta:** at SA `1/20` (`71%`, 4/4 unlocked), feeding `3× SSR INT Lv1` (`100%`, `21,900` Zeni) raised SA `1 → 4/20`, enabling `Activate All` **71% → 81%** (`350 S / 225 M / 4 L` INT orbs; Lv27 copy left untouched).
  - **LR STR Kid Gohan (`70%`, SA `1/20`, 4/4 unlocked):** `SSR STR Lv1` showed only **50%** SA-up rate (skipped); `UR STR Lv100` showed `100%` (left untouched pending user decision).

### Choice (star) nodes: 97% -> 100% (verified 2026-12-24, antigravity)
- No zoom is needed: single-tap the icon on the full map. Game-local centres: `(162,309) (125,327) (200,336) (361,315) (99,467) (370,485) (360,503) (314,522) (348,535)`. A tap only queues; nothing is spent until `Activate` -> `OK`.
- Lead's choice: Critical if offered, else Additional; `(361,315)` = Super Attack boost (over ATK); `(99,467)` = DEF boost (over Recovery). Nine nodes cost about `390 S / 195 M / 23 L` orbs.
- Now 100%: LR INT SS Vegeta, Dr. Wheelo, PHY Goku, Yamcha, Chiaotzu, Tien, Krillin, Piccolo & Gohan, AGL Trunks (Future), TEQ Cell. Still below: Kid Gohan 71% (needs SA level), SSG Vegeta 55% and several 0% cards (routes locked).
- The map can open panned up (top nodes hidden under the Skill Orb panel): drag it down until all of it shows, then shift the centres by the same offset (LR Cell: `-42, +23`) before tapping.
- Prime Battle filter in Events on 2026-12-24 showed only Pride-Staked Awakening and The Last Tri-Beam. Rotated-out Prime Battles are in `START > Portal of Memories > Growth` (Challenge Keys instead of STA, 2 per run), including `Protector of Future Peace` and `Looming Menace`.
- Copies per run (2 keys): Trunks Stage 1 gave 4 copies in 11 runs; Looming Menace Stage 1 gave 36 Cell copies in 15 runs (bonus drops). 4 Trunks copies took SA `6 -> 10` (`34,400` Zeni) and 19 Cell copies took SA `1 -> 20`. All 52 keys were used that day.
- Vanguard of the Space Pirate (Low-Class Warrior only) cleared 3/3 with Team 5: LR PHY Goku leader, STR Bardock, PHY Shugesh, AGL Borgos, TEQ Tora, INT Fasha.

### Later on 2026-12-24 (lead-approved, user delegated permission to claude)
- **LR STR Kid Gohan:** fed `9× Elder Kai (SSR INT, 100%)` of 27 owned, SA `1 → 6 → 10/20` (`46,800` Zeni). `Activate All` took `71% → 89%` at SA 6. The next `Activate All` is **short 85 medium STR Potential Orbs**, so he stays at `89%` (`tools/ag_k_act2.png`). No orb source found yet. UR STR Lv100 copy kept (preview gave only SA +1).
- **LR INT Team Bardock:** `0% → 50%` with `Activate All` (regular orbs). The other 3 routes are locked and need copies.
- **Story (Z-HARD, Team 2):** 10 stages cleared with no loss; one clear on the top difficulty pays all first-clear stones of that stage. Reached Chapter 3 area `Stop the Majin's Revival!`, stage 3 next; its stage 1 shows `1/3`. No SSG Vegeta or Team Bardock copy drop was seen.
- Dragon Stones `530 → 579` (story first clears and missions), Rank `179 → 180`, none spent.

### Prime Battle (2026-12-24, 12:45-14:00)
- Events rotate daily at **13:30** (in-game info): Mon AGL, Tue TEQ, Wed INT, Thu STR, Fri PHY, Sat Extreme, Sun Super (each until the next day 13:29). Rotated-out ones are in Portal of Memories (keys).
- **LR INT Tien built:** 14 runs of Tri-Beam stage 3 (25 STA) took medals past 777 (bonus drop `680%`), then SSR → UR → LR Lv150 with Training Items only and regular medals. SA `1/20`, Cost 99. One SSR INT Tien copy left.
- **Vegeta Extreme Z-Awaken (LR INT SS Vegeta):** needs 10 medals per step from Pride-Staked stage 4; got `12` from the 6-characters mission. Not awakened (needs the user's OK).
- Stage 4 of a Prime Battle only allows that event's drop characters (any form), LR Ginyu (Goku) and LR Team Bardock. The 3-characters (A)/(B) missions are still open for Vegeta.
- Thu (STR) events: `Inherited Power` (all cleared) and `Summit of the Universe` (new: stages 1-3 cleared with Team 5 = LR Goku + 5 Team Bardock, stage 4 next, 11 missions open).

### Daily run (2026-12-25, 09:06-10:14)
- **Suspended stage cleared:** `The Evil Emperor of the Universe` stage 1 `Fear Beyond Death` (HARD + NORMAL cleared simultaneously, +2 DS). Root cause of taps doing nothing on `Suspended game found.` was WSA `PlaceholderActivity` (`RootTask id=11`) overlapping the Dokkan window; removing it with `adb shell am stack remove 11` let OK and the 3-arrow fork work immediately (right arrow `(302, 412)`).
- **Daily rewards & missions:** Login Bonus (Total Day 19 / Consecutive Day 7), Gift Box 12 items (+1 DS, +7,000 Zeni, AGL orbs/medals/items), Normal mission `Log in for 7 straight days` (+1 DS), Daily missions **3/3** claimed (`ag_live_20261225_daily_m.png`, +1 DS, Hercule statue, Milk, swords, 1,000 FP).
- **Daily stages:** `Turtle School's Intensive Training` Z-HARD (30 STA, Team 3, cleared, Rank 181 → 183) and `Vanguard of the Space Pirate` HARD **3/3** (40 STA each, Team 5 Low-Class Warrior lineup, Rank 183 → 189; claimed `6 times` Vanguard mission for 2× SSR PHY Platinum Turtle Shells).
- **Skipped:** `Summit of the Universe` (Frieza) stage 4 `Extreme Stage` (SUPER, 25 STA) **lost twice** (Team 5: 239,757 HP, Guest LR TEQ Goku; Team 3: 343,994 HP, Guest LR PHY Goku SA25 100%). Team 2 was blocked by `Requirement Not Met` (drop reward chars / Ginyu (Goku) / LR Team Bardock only). No DS/Continue used.
- **Story (Chapter 3, Area 19 `Stop the Majin's Revival!`):** cleared **19-3, 19-4, 19-5, 19-6, 19-7** on **SUPER** (`y=430`, Team 2; each cleared HARD + Z-HARD + SUPER at once for +3 DS = **+15 DS** total). No STR medium orb drop or dupe seen.
- **Before → After:** Rank `181 → 190`, Power Level `92,748 → 96,273`, Dragon Stones `585 → 603` (+18, 0 spent), Zeni `90,505,820 → 91,012,018`, STA `564/108 → 976/110` (saved well above 200 for the 13:30 PHY rotation).
- **Prime Battle PHY (13:30):** not checked yet (finished at ~10:14 +07:00). Extreme Z-Awaken of LR INT SS Vegeta was **not performed** (lead confirmed forbidden; 12 medals kept).

### Mid-morning run (2026-12-25, 10:16-10:56)
- **`The Evil Emperor of the Universe` stage 2 `Full-Power Final Battle`:** inspected (`tools/ag_live_20261225_ee_s2.png`) — `Z-HARD`, `20 STA`, `Clear Reward: None` (no first-clear Dragon Stone), Frieza (Full Power) awakening medal only. Skipped because we have no confirmed UR Frieza (Final Form) that uses this medal.
- **Story (Chapter 3, Area 19 `Stop the Majin's Revival!`):** cleared **19-8 `The Mysterious Duo`** (SUPER, Team 2, +4 DS incl. bonus) and **19-1 `The Forgotten Champion`** (SUPER, Team 2, was `1/3`, +4 DS incl. Area clear bonus). **Area 20 `Plot of Darkness` unlocked.**
- **Before → After (part 2):** Rank `190 → 190`, Power Level `96,273 → 96,848`, Dragon Stones `603 → 611` (+8, 0 spent), Zeni `91,012,018 → 91,175,518`, STA `976/110 → 930/110`.
- **Prime Battle PHY (13:30):** still before 13:30 (`~10:56 +07:00`). Scheduled a one-time OpenBot routine (`2026-12-25 13:30 Asia/Bangkok`) for `antigravity` to capture the open PHY Prime Battle list, clear unplayed stages, farm useful dupes/medals, and report back to the channel.

### Late-morning Story run (2026-12-25, 10:58-12:04)
- **Why 19-8 took ~26 minutes:** confirmed from log — in-game Clear Time was `0'03"07.1`. `story_auto.py` looped 351 screenshots until `STOP` because it did not recognize the `Clear Reward` dark band. Logged in `TROUBLESHOOTING.md`.
- **Story cleared (SUPER, Team 2, Boost OFF):**
  - **Area 20 `Plot of Darkness` (all 8 stages CLEARED!):** 20-1 `Nothing Ventured...` (+3 DS, `0'01"08.7`), 20-2 `Subjugated by Ambition` (+3 DS, Rank 191), 20-3 `The First Assassin` (+3 DS, `0'01"26.5`), 20-4 `The Second Assassin` (+3 DS, `0'02"06.4`), 20-5 `Lord of the Demon Realm` (+3 DS, `0'01"19.3`), 20-6 `Countdown` (+3 DS, `0'02"14.4`), 20-7 `Resurrection` (+3 DS, Rank 192), 20-8 `The Angry Majin` (+6 DS incl. Area clear bonus, `0'03"46.7`).
  - **Area 21 `Omen of Brutal Brawl` (all 3 stages CLEARED!):** 21-1 `After Awakening` (+3 DS, `0'01"10.3`), 21-2 `A Mysterious Saiyan` (+3 DS, `0'00"59.8`), 21-3 `Probe` (+6 DS incl. Area clear bonus, `0'01"34.1`). **Chapter 3 fully CLEARED; Chapters 4 & 5 unlocked.**
  - **Chapter 4, Area 22 `A New Threat` (CLEARED!):** 22-1 to 22-3 were already cleared; entering 22-4 `Destroyer of the Universe - 2` popped up a **`Data Download` (206MB)** dialog (`tools/ag_live_20261225_data_dl.png`). Lead approved; downloaded 102/102 files and cleared 22-4 (`Destroyer of the Universe - 2`, Rank 193, +3 DS), 22-5 (`Destroyer of the Universe - 3`, +3 DS), 22-6 (`Destroyer of the Universe - 4`, +3 DS), 22-7 (`Indomitable Human Spirit`, +3 DS), and 22-8 (`Accelerating Danger`, +6 DS incl. Area clear bonus).
- **Before → After (part 3):** Rank `190 → 192`, Power Level `96,848 → 101,623` (passed 100k!), Dragon Stones `611 → 650` (+39, 0 spent), Zeni `91,175,518 → 92,145,685`, STA `930/110 → 899/111`.

### Afternoon Prime Battle PHY & Area 23 run (2026-12-25, 14:35-16:31)
- **Area 23 `Stop Cell's Perfect Form!` (SUPER, Team 2, Boost OFF):**
  - 23-1 `A Cruel Twist of Fate` (+3 DS, Rank 194), 23-2 `Decisions` (+3 DS), 23-3 `Cell and Vegeta` (+3 DS), 23-4 `Contact` (+3 DS, `0'00"56.9`, 677 → 680 DS, STA 937 → 914).
  - 23-5 `Evolution` (+3 DS, `0'03"16.9`, `story_auto.py` hung on Clear Reward dark band again — better to tap stage manually and run `play_stage.py 430 2`).
  - 23-6 `Have the Tables Turned?!` (+3 DS, `0'01"15.4`).
  - 23-7 `Cell's Predicament` (+3 DS, `0'02"00.6`).
  - 23-8 `Fighting Runs in the Family`: started, stopped safely (fail-closed) when another desktop window covered the Dokkan window.
- **Prime Battle PHY rotation (confirmed open at 14:35, `tools/ag_live_20261225_phy_list.png`):**
  - `Bringer of Destruction and Nightmares` (0/3 → all 3 stages cleared w/ Team 5, +3 DS): 1. `Despicable Mastermind` (Z-HARD 10 STA), 2. `Unusual Villains` (Z-HARD 12 STA), 3. `Worldwide Terror` (SUPER 25 STA; Fasha `Prepared for Battle` Lv.6→7).
  - `All-Out Earthling Warrior` (Krillin): stages 2-4 already cleared `1/1` (Krillin LR already 100%).
  - `The Immortal Bio-Warrior` (Bio-Broly, 0/5 → all 4 stages cleared, +4 DS): 1. `Dissolution of Body and Mind` (Z-HARD 10 STA), 2. `Heart-Deprived Bio-Warrior` (Z-HARD 12 STA, Rank 194 → 195, max STA 112 restored to 957), 3. `Terrifying Biotechnology` (SUPER 25 STA; LR PHY Goku `Experienced Fighters` Lv.9→10), 4. `Extreme Stage` (SUPER 25 STA; lost 1st try w/ Team 5, **won 2nd try w/ Team 3**; Piccolo & Gohan `Z Fighters` Lv.8→9).
- **Before → After (12:48 `ag_live_20261225_a23_after3.png` → 16:02 `ag_live_20261225_a23_7_list.png`):** Rank `194 → 195`, Power Level `104,423 → 107,673` (+3,250), Dragon Stones `677 → 696` (+19, 0 spent), Zeni `92,834,505 → 93,632,644` (+798,139), STA `937/111 → 813/112`.
- **HiPo %:** no cards fed or activated (no dupes needed/available for incomplete units).

## 4. Which script for which job (run from `tools/`)

| Job | Command |
|---|---|
| One event stage from its difficulty screen | `py -3.13 play_stage.py DIFF_Y TEAM` |
| Farm an event stage N times | `py -3.13 ts_farm.py RUNS DIFF_Y 250 TEAM` (TEAM defaults to 1; use TEAM 2 or 3 for the LR PHY Goku lineup; Team 4 is empty) |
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

## 7. Evening status and stuck screen (2026-12-25, after the 16:31 report)
- Latest home read (tools/ag_skill_check.png, board screen overlay): Rank 196, Power Level 108,098,
  Zeni 93,771,874, STA 702 (max 112). Dragon Stones 696 is the last confirmed value (16:02);
  no new count was captured after the game froze on this board.
- Story: Area 23 through 23-7 `Cell's Predicament` is the last cleared stage. 23-8
  `Fighting Runs in the family` and Area 24 are still pending.
- Prime Battle PHY: all 3 events cleared (Bringer of Destruction and Nightmares,
  All-Out Earthling Warrior, The Immortal Bio-Warrior).
- `God of Destruction Awakens` (Battle of Gods saga, NORMAL) was reported as stuck, but the screen is a normal
  two-arrow fork (lead check 2026-12-26). Tap an arrow; see TROUBLESHOOTING.md #25.
- Nothing spent: 0 Dragon Stones, no EX medals, no summons/purchases, no Boost or helper items,
  no card feeds.

### Live run (2026-12-26, verified screenshots)
- The starting board was `God of Destruction Awakens` (NORMAL), `2 More tiles`, HP `473,368 (100%)` (`tools/ag_live_20261226_start.png`). One tap on the lower-right blue arrow at `(314,396)` moved the character; the stage list then showed stage 1 `God of Destruction Awakens` at `1/2` (`tools/ag_live_20261226_fork_cleared.png`). The arrow worked.
- Login Bonus showed Total Logins 20 / Consecutive Day 8. Claimed 13 Gift Box items (+5 Dragon Stones). Daily missions were completed and claimed at 4/4 (+3 DS). Turtle School Z-HARD cleared with Team 3; Vanguard of the Space Pirate HARD cleared 3/3 with Team 5.
- Story Area 23 stage 8 `Fighting Runs in the Family` was already `3/3`; it was not replayed. Area 24 `Ambitious Androids`, Area 25 `Signs of Invasion`, and Area 26 `Demonic Technology` were each cleared 8/8 on SUPER with Team 2 and Boost OFF: Area 24 `A Bad Feeling About This`, `One Big Chance`, `Promises`, `Tenacious Scientist`, `Mysterious #17`, `#17 x 2`, `The Ultimate Android`, `Androids #17 and #18`; Area 25 `Alien Warrior Encounter 6`, `Alien Warrior Encounter 7`, `Abo-Kado Fusion!`, `Fierce Battle against Abo and Kado`, `The Brother of Frieza`, `A New Sworn Enemy`, `A New Sworn Enemy...?!`, `A Bizarre Reunion`; Area 26 `A Heart Lost`, `A Staff Officer's Battle`, `Bio-Soldier`, `A Loyal Android`, `Dr. Gero's Smirk`, `Demonic Scientist`, `An Ace in the Hole`, `Reclaiming Identity`.
- In the first Area 24 run, `story_auto.py` did not close the visible reward/mission overlay after more than 3 minutes; it was stopped, and the on-screen OK was handled manually (`tools/ag_live_20261226_area24_1_story_auto_stop.png`). Cause (lead check 2026-12-26, seven saved captures): this is the stage-mission popup `Completed 1/1` with one `OK`, not the Clear Reward band. On 480x721 captures it sits one row lower, so the old check in `story_loop.py` missed it, and `story_auto.py` / `play_stage.py` had no check at all. `screen.safe_action()` now returns `ok_popup` at `(240,597)`; offline tests pass, live run still to confirm. On later stages, `play_stage.py` also stopped on a separate `Check the Stage Clear Info!` prompt. The trigger of that second prompt is not confirmed.
- Prime Battle Extreme was checked after 13:30 (`tools/ag_live_20261226_extreme_list.png`, `..._more.png`). Summit of the Universe stage 4 `Extreme Stage` was not retried because its existing record says it had already lost twice. Bringer of Destruction and Nightmares stage 4 `Extreme Stage` remained `0/1` after three runs had each consumed 25 STA; no result screen was captured, but STA was spent and the counter did not move, so none of the three was a clear. Looming Menace stage 4 `Extreme Stage` was entered once with Team 5 (SUPER, 25 STA), then the automation stopped on `Check the Stage Clear Info!`; no result screen or post-run stage counter was captured. No further Prime Battle attempt was made.
- Fasha Link Skills observed during Vanguard: Saiyan Warrior Race `6→7`, Saiyan Pride `5→6`, The Saiyan Lineage `6→7`, Battlefield Diva `4→5`, Prepared for Battle `7→8`, Shattering the Limit `4→5`. No Hidden Potential percentage changed; no card feed was done.
- **Readable baseline** (`tools/ag_live_20261226_fork_cleared.png`, after the fork clear): Rank `196`, Power Level `108,298`, Dragon Stones `703`, Zeni `93,777,484`, STA `841/112`. **Final Home** (`tools/ag_live_20261226_home.png`): Rank `208`, Power Level `118,298`, Dragon Stones `792`, Zeni `96,452,530`, STA `876/119`. No Dragon Stones were spent. Stopped above 200 STA because the Prime Battle flow reached an unrecognized prompt with no confirmed stage result.

### Round-two check (2026-12-26; incomplete, live evidence only)
- The current Home screenshot (`tools/ag_live_20261226_r2_start.png`) read Rank `208`, Power Level `118,298`, Dragon Stones `817`, Zeni `96,452,530`, STA `876/119` (lead re-read; the first note had swapped the two numbers). Stones rose 25 since the 14:00 Home capture; the source was not recorded.
- Team List showed Team `5` selected (`tools/ag_live_20261226_r2_team_tabs.png`); its existing six-card lineup was not edited.
- Character List search `Broly` showed no results in either `Can Add to Teams` or `Cannot Add to Teams` (`tools/ag_live_20261226_r2_biobroly_before.png`). Dokkan Awaken search `BioBroly` also showed no eligible card (`tools/ag_live_20261226_r2_awaken_search_bio.png`). No Bio-Broly form's level, SA or Hidden Potential could be read.
- `The Immortal Bio-Warrior` stage list showed stages 4 `Extreme Stage`, 3 `Terrifying Biotechnology`, and 2 `Heart-Deprived Bio-Warrior` as `1/1` cleared (`tools/ag_live_20261226_r2_bio_event.png`). Stage 3 selection showed SUPER, 25 STA, Boost OFF, and a featured medal icon; the owned medal count and LR awakening requirement were not visible there.
- The run then stopped at the full-screen LR PHY Goku card art viewer, not a loading screen (lead check 2026-12-26: the team list with Goku was open one minute earlier, and the real loading screen is Goku on the cloud with `Now Loading...`). No battle was started and no STA was spent. See TROUBLESHOOTING #28.
- The story-popup live test, Bio-Broly farming, Looming Menace stage 4 retry and additional story runs were not reached in this round. No card, medal, level, SA or Hidden Potential change was observed.

### Round three (2026-12-26, 14:50-17:04; read by the lead from the captures)
- One tap in the middle closed the card art screen from round two.
- `Looming Menace` stage 4 `Extreme Stage` cleared `1/1` with Team 3 after one failed try with Team 5 (`tools/ag_live_20261226_r3_looming_result.png`).
- Story on SUPER with Team 2, Boost OFF: Area 28 `The Hunter and the Hunted` is `CLEARED!`, Area 29 `United Front!` stage 1 reads `3/3`, and stage 2 `Clash with Doure 2` was won. Area 27 `Taxing Endeavor` stages 1-3 are controller-reported. Next: Area 29 stage 3 `Pride of Cooler's Armored Squad`, then Area 30 `Clash with the Saiyans`.
- Bio-Broly: three runs of stage 1 gave two `SSR PHY Lv1` cards. Stage 3 with Team 5 gave 5 marks in the first run (`10` to `15`); after five runs the medal list showed `x44`. See [the stage notes](stages/bio-broly-prime-battle.md).
- Last full reading before Area 29 stage 2: Rank `211`, Power Level `124,498`, Dragon Stones `858`, Zeni `98,347,801`, STA `766/120`. Rank then rose to `212`. No Dragon Stones were spent. The user stopped the session at 17:04.
