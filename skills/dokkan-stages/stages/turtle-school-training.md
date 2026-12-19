# Turtle School's Intensive Training ("Study Hard, Play Hard!")

## Purpose

- Daily event for **training items, Zeni and Link Skill levels** (banner: "Get Training Items and Zeni to strengthen allies! There is a greater chance of leveling up Link Skills!").
- No medals. Good for leveling a newly awakened or low-level card (on 2026-12-16: LR INT SS Vegeta Lv58, LR AGL SS Trunks (Future) Lv28, LR STR Gohan (Kid) Lv52, LR AGL Dr. Wheelo Lv52, per [dokkan-characters](../../dokkan-characters/SKILL.md)).

## Before starting

- Event card: "Study Hard, Play Hard! Turtle School's Intensive Training", tag **LIMITED ATTEMPTS / Once per day**. After a clear the stage list shows "Available in: Nh" until the daily reset.
- Event stage list has **one** stage: "Turtle School's Intensive Training" (stage row ~y 250).
- Difficulty screen (480x720 game coords):

| Difficulty | Row y (tap) | STA | Clear reward (first time) | Status 2026-12-16 |
|---|---|---|---|---|
| HARD | ~168 | 10 | Clear reward x1 | CLEARED, 2 stars |
| Z-HARD | ~298 | 30 | 1 Dragon Stone (first clear only, taken 2026-12-10) | CLEARED, 3 stars |

  Evidence: [ag_today_turtle_diff.png](../../../tools/ag_today_turtle_diff.png). Stage card after the 2026-12-16 run shows CLEARED, Clear Reward **2/2**: [ag_today_after_turtle.png](../../../tools/ag_today_after_turtle.png). Repeat runs give no more Dragon Stones.

- Team: an **LR PHY Goku Lv150 leader** lineup + first supporter. Won comfortably both times.
  - Team slot numbers changed after 2026-12-10: the old "team 4" Goku lineup is now in Teams 2/3 and Team 4 is **empty** (controller-reported, see [dokkan-teams](../../dokkan-teams/SKILL.md)). Check the lineup on the prep screen, not only the slot number.

## Procedure

1. Event list → "Study Hard, Play Hard!" card → stage "Turtle School's Intensive Training".
2. On the difficulty screen check the label, the STA and the "Available in" timer, then pick Z-HARD (row y 298) or HARD (168).
3. On the prep screen select an LR PHY Goku leader team (tab y 180: 1 x78, 2 x~139, 3 x~200, 4 x~260, 5 x~320, measured on `ag_today_prep.png`) and confirm the lineup before Start!.
   - **Do not run `play_stage.py 298 4` any more:** Team 4 is empty, so Start! is disabled and the script reports "out of STA".
   - **Do not pass TEAM 2 or 3 to `play_stage.py` until `TEAM_X` is fixed:** it has 2: 240 (lands on tab 4) and 3: 402 (lands on "List of Teams").
   - On 2026-12-16 the prep screen showed "TEAM FROM PREVIOUS CLEAR" with LR PHY Goku leader + Chiaotzu, Krillin, Piccolo & Gohan, Tien, LR SSG Vegeta Lv150 ([ag_today_prep.png](../../../tools/ag_today_prep.png)).
4. The stage has **mid-stage Battle Results with many "Link Skill LEVEL UP" popups** (one per character). `screen.py` does not know this popup yet, so `play_stage.py`/`auto.py` stop with "unknown screen". Tap the centre `(240, 400)` once per popup (about 5-10 taps, 3 s apart) until the board returns, then resume with `py -3.13 auto.py 250 3.0 15`.
5. The final result screen may show **"You are now RANK xx"** (and "Clear Reward: 1 Dragon Stone(s) acquired" only on the first Z-HARD clear). Both are dismissed by tapping the centre `(240, 400)`.
6. Then friend request → Cancel, result → OK. You land back on the event stage list.
   Note: `ts_farm.on_stage_list()` returns False here (this list has the orange `{}` button at x≈280, not 405), so `ts_farm.settle()` reports STOP even though the screen is correct. Check the screenshot.

## Observed results

- 2026-12-10, Z-HARD, team 4 (old slot, LR PHY Goku Lv150 leader), claude via adb: **win**, 2 stars, 1 attempt.
  - STA 30 (1132 → ~1102). Rank 65 → 70.
  - Rewards: 1 Dragon Stone (first clear, 243 → 244), 2 SSR training cards Lv60 (Obtained Character), 2 purple training items x7, 5 colored training items x6.
  - Link Skills leveled up on several team members (Goku, Tien, Chiaotzu...).
  - Evidence: `tools/claude_p61.png` (difficulty screen), `claude_p62-64.png` (Link Skill popups), `claude_zh_1.png` (result + Clear Reward), `claude_p66.png` (stage list, "Available in 8 h").
- 2026-12-16, Z-HARD (30 STA), antigravity via adb: **win**, stage now 3 stars.
  - Team: controller reported "Team 4 / LR PHY Goku Lv150". The saved prep screen shows an LR PHY Goku leader lineup (see Procedure step 3), but the slot number is not independently verified, and Team 4 was reported empty later the same day.
  - Checked on screenshots: Rank 128 → **130**, Zeni 101,983,162 → **102,003,162 (+20,000)**, Dragon Stones 647 → 647 (no first-clear stone). Before: `ag_today_turtle_diff.png`; after: `ag_today_after_turtle.png` ("Available in: 17 h").
  - Controller-reported only: training items as drops. The exact STA after the run is not readable with confidence on the saved image.

- 2026-12-19, Z-HARD (30 STA), claude via adb, Team 3: **win**. Rank 143 -> 145, +20,000 Zeni, 3 SSR training cards and training items. No Dragon Stone.

## Known limits and safety

- Once per day: do not loop it with `ts_farm.py`; one run per day.
- Never use EX Awakening Medals. No Dragon Stone Continue/refill. If a loss shows Continue, answer **No → Give Up**.
- Summons, purchases, sales, Exchange and limited resources require explicit user approval. If the SUMMON screen opens, go HOME.
- Do not edit team slots without the user's instruction.
- TODO (screen recognition): add templates for "Link Skill LEVEL UP" and "You are now RANK xx" (tap centre) so the run needs no manual taps.
- TODO (scripts): fix `play_stage.TEAM_X` for teams 2/3/5 (measured centres above).
