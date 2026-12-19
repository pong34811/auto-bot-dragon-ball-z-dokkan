# Quest Dokkan Story (main story)

Observed 2026-12-10 by claude (adb). Team 4 (leader LR PHY Goku Lv150).

## Navigation
- Home → START (240,490) → "Quest Dokkan Story" (150,397) → chapter list.
- Chapter list: Chapter 2 card on top (NEW, locked until Chapter 1 is done), Chapter 1 at (240,400).
- Chapter 1 area list (rows from top): Area 4 "The Emperor's Wrath" y≈362, then Areas 3, 2, 1 (CLEARED).
- Area stage list: newest stage on top. Area 4: stage 3 y≈187, stage 2 y≈313, stage 1 y≈440. Back (98,610).
- Difficulty screen: NORMAL y166 (8 STA), HARD y298 (9 STA), Z-HARD y430 (12 STA). Each unlocks after the one before; each first clear gives 1 Dragon Stone ("Clear Reward x/3").

## How to play (tools/)
- Turn on the in-game **Auto Map** (≈245,700) and **Auto Battle** (≈297,700) once on the board; the setting stays on.
- One run: `py -3.13 story_auto.py STAGE_Y DIFF_Y [TEAM]` → prints CLEARED / LOST / STOP.
- Many runs back to back, stop at the first loss:
  `py -3.13 story_loop.py 4 313:166 313:298 313:430 187:166 187:298 187:430`
- Defeat: the Continue dialog is answered No → Give Up (never a Dragon Stone). Out of STA: Cancel, STOP.

## Screens the scripts handle beyond screen.py
- Dark "band" popups (Link Skill LEVEL UP, You are now RANK xx, Clear Reward): `band.py`, tap centre (240,400).
- Z-HARD "Completed x/3" mission popup: `tpl_mission_ok.png` + `tpl_mission_completed.png`, tap OK (240,597).
- Login popups after a restart: "Link Your Data" → Cancel (150,547); News → Close (240,670).

## Known issues
- The game crashed once by itself (native crash) right after a Z-HARD clear. Relaunch:
  `adb shell monkey -p com.bandainamcogames.dbzdokkanww -c android.intent.category.LAUNCHER 1`, tap through the title screen, then navigate back.
- **WSA freeze:** `adb shell echo` ตอบแต่ `screencap` ค้าง 60s - หยุด ไม่แตะจอ แจ้ง lead
- Stage rows move when new stages unlock: before each run, pick the stage by number and title, then check its Clear Reward counter. Z-HARD missions ("Completed x/3") are separate from stage clears.

## Chapter 1 results (2026-12-11)

Source: antigravity's channel reports and saved screenshots. Team 4 (LR PHY Goku Lv150 leader) had no reported losses. The Area 8 stage 9 HARD run stopped during a WSA freeze; that is not a confirmed loss. The **Clear Reward** counter counts first clears across the three difficulties.

### Area 4: The Emperor's Wrath

| Stage | NORMAL | HARD | Z-HARD | Counter |
|---|---|---|---|---|
| 1. Alien Warrior Encounter 1 | ✓ | ✓ | ✓ | 3/3 |
| 2. Alien Warrior Encounter 2 | ✓ | ✓ | ✓ | 3/3 |
| 3. Alien Warrior Encounter 3 | ✓ | ✓ | ✓ | 3/3 |
| 4. Pursuer Who Summons Death | ✓ | ✓ | ✓ | 3/3 |
| 5. Alien Warrior Encounter 4 | ✓ | ✓ | ✓ | 3/3 |
| 6. Alien Warrior Encounter 5 | ✓ | ✓ | ✓ | 3/3 |

### Area 5: The Dreaded Ginyu Force

All stages cleared on NORMAL, HARD, and Z-HARD (3/3 each), per the earlier channel summary.

### Area 6: The Androids Attack!

| Stage | NORMAL | HARD | Z-HARD | Counter |
|---|---|---|---|---|
| 1. Android Appearance | ✓ | ✓ | ✓ | 3/3 |
| 2. Android #18's Games Part 1 | ✓ | ✓ | ✓ | 3/3 |
| 3. Android #18's Games Part 2 | ✓ | ✓ | ✓ | 3/3 |
| 4. Android #18's Games Part 3 | ✓ | ✓ | ✓ | 3/3 |
| 5. Android #18's Super Power | ✓ | ✓ | ✓ | 3/3 |
| 6. Enter Android #17! | ✓ | ✓ | ✓ | 3/3 |
| 7. Unending Energy of Terror | ✓ | ✓ | ✓ | 3/3 |
| 8. Nightmare Team Assault | ✓ | ✓ | ✓ | 3/3 |
| 9. Cell Approaches | ✓ | ✓ | ✓ | 3/3 |
| 10. Cell's Ambition | ✓ | ✓ | ✓ | 3/3 |

Stage 6's saved screenshot (`tools/ag_a6_s6_hz_end.png`) shows 3/3 despite the script logging `STOP`.

### Area 7: Assault of the Saiyans!

| Stage | NORMAL | HARD | Z-HARD | Counter |
|---|---|---|---|---|
| 1. Find Goku! Part 1 | ✓ | ✓ | ✓ | 3/3 |
| 2. Find Goku! Part 2 | ✓ | ✓ | ✓ | 3/3 |
| 3. Find Goku! Part 3 | ✓ | ✓ | ✓ | 3/3 |
| 4. Find Goku! Part 4 | ✓ | ✓ | ✓ | 3/3 |
| 5. Enter Goku! | ✓ | ✓ | ✓ | 3/3 |
| 6. Saiyan Attack | ✓ | ✓ | ✓ | 3/3 |
| 7. Let the Games Begin | ✓ | ✓ | ✓ | 3/3 |
| 8. Elite Warrior | ✓ | ✓ | ✓ | 3/3 |
| 9. Saiyan Tagteam | ✓ | ✓ | ✓ | 3/3 |
| 10. Saiyan’s Pride | ✓ | ✓ | ✓ | 3/3 |

### Area 8: Merciless Frieza

| Stage | NORMAL | HARD | Z-HARD | Last confirmed counter |
|---|---|---|---|---|
| 1. Offense and Defense Part 1 | ✓ | ✓ | ✓ | 3/3 |
| 2. Offense and Defense Part 2 | ✓ | ✓ | ✓ | 3/3 |
| 3. Offense and Defense Part 3 | ✓ | ✓ | ✓ | 3/3 |
| 4. Offense and Defense Part 4 | ✓ | ✓ | ✓ | 3/3 |
| 5. Offense and Defense Part 5 | ✓ | ✓ | ✓ | 3/3 |
| 6. Offense and Defense Part 6 | ✓ | ✓ | ✓ | 3/3 |
| 7. Offense and Defense Part 7 | ✓ | ✓ | ✓ | 3/3 |
| 8. Captain Ginyu Arrives! | ✓ | ✓ | ✓ | 3/3 |
| 9. Raging Battle | ✓ | Unknown (WSA froze) | Not attempted | 1/3 |
| 10. Galactic Overlord Frieza | NEW (not attempted) | Not attempted | Not attempted | 0/3 |

The earlier summary listed stage 10 as locked, but `tools/ag_a8_s9_norm_end.png` shows it marked **NEW** at 0/3 after stage 9 NORMAL. No stage 10 run was reported.

## Chapter 1–3 Live Status (verified 2026-12-16)

- **Chapter 1:** `CLEARED!` (all Areas 1–9 completed).
- **Chapter 2:**
  - `Area 10: Red Ribbon Machinations` — `CLEARED!`
  - `Area 11: Unknown Saiyans` — `CLEARED!`
  - `Area 12: Terror Returns`:
    - `1.`–`4.` `CLEARED!` (`3/3`)
    - `5. Exquisite Team-Up`: `1/3` (HARD & Z-HARD remaining = +2 Dragon Stones)
    - `6. Explosive Power`: `0/3` `NEW` (NORMAL, HARD, Z-HARD remaining = +3 Dragon Stones)
- **Chapter 3:** `NEW` (unlocked and ready to play; `RANK EXP x2.0` active).
