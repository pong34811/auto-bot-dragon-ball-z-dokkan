# Battle improvement plan (not built yet)

Historical note: the old Team 4 LR PHY Goku lineup had no reported Quest Dokkan Story losses
through Ch2 Area 12-2. The 2026-12-16 live scan reports the current LR PHY Goku lineups in Teams 2/3
and Team 4 empty; later Team 2 runs of 12-5/12-6 were controller-reported wins. This plan remains
unbuilt and is for when Auto starts losing.

## 0. After a loss: check the control first (2026-12-19)
Before changing the team, rule out a bot mistake. Check in this order and stop at the first hit:
1. **Wrong team picked.** `play_stage.TEAM_X` had 2: 240 (= tab 4, empty) and 3: 402
   (= "List of Teams"). Measured tab centres on `ag_today_prep.png` (y 180): 1 x78, 2 x139,
   3 x200, 4 x260, 5 x320. `story_auto.py` also defaulted to TEAM 4 (empty). So "TEAM 2/3"
   never selected the LR PHY Goku lineup. Read the prep screenshot: leader must be LR PHY Goku.
2. **Wrong stage/difficulty row** (fixed `stage_y`/`diff_y`, rows shift on unlock): compare the
   stage title and STA cost on the difficulty screen with what was asked.
3. **Weak supporter**: scripts take the first supporter row. A bad friend leader halves the team.
4. **Bot stopped, not lost**: unknown screen / dialog stop. Read the last log line + screenshot.
Only when 1-4 are clean is it a real team-strength loss: then note boss type + phase and go on.

## 0b. Team building and order (general Dokkan rules, not measured in this account)
- Leader: the leader skill must cover all 6 members (category or type). LR PHY Goku's
  "all Types Ki +3, +70%" fallback covers anyone; a "Pure Saiyans" lead does not.
- Type: bring units whose type beats the boss (AGL > STR > PHY > INT > TEQ > AGL) and avoid
  the type the boss beats.
- Order = rotation: slots 1+2 attack on turn 1, 3+4 on turn 2, then repeat; slots 5-6 and the
  friend float. Put the two strongest/tankiest (leader + best partner) in 1+2, the next pair in
  3+4, support/situational cards in 5-6.
- Pairs in the same rotation should share Link Skills (Ki and ATK links only work for units on
  the field together). Put Ki-support units before the unit they support in the same turn.
- Test a new order on a stage already cleared, compare turns and HP left, then keep the better one.

## 1. Team order for Link Skills
- Battle rotation: slots 1+2 attack together, then 3+4, slots 5+6 float. Cards that share
  Link Skills only buff each other when they stand next to each other in the same turn.
- Step 1 (read only): open the currently selected LR PHY Goku lineup in Team 2 or 3, record each
  card's Link Skills (name + level) in `team_links.json`. Do not assume the old Team 4 slot or guess
  link names from memory.
- Step 2: score every pair = number of shared links; pick the order with the best
  rotation pairs (leader LR PHY Goku should sit with his best partner).
- Step 3: test by clearing the same stage with the old and new order; compare turns and HP left.
- Historical only: old Teams 2 and 4 held the same six cards in different orders. Current Teams 2/3
  are different lineups; do not use the old A/B comparison without a fresh team-list check.

## 2. Know every card before collecting Ki spheres
- Per card record: type (AGL/TEQ/INT/STR/PHY), class, Ki needed for Super Attack
  (12, LR 12 and 18), passive conditions.
- Sphere rule: same-type spheres give the most Ki, rainbow = 1, opposite type = 0.
- Manual mode idea: screenshot the sphere board, detect colours, choose the swipe path that
  gives the active attacker the most same-type spheres (aim: reach 12 Ki, or 18 for LR).
- Keep Auto for easy stages; switch to manual only on stages Auto loses, because manual
  play is slower and needs new screen detection.

## 3. Other quick wins
- The SSG Vegeta LR is now listed at Lv150. For hard stages, prefer the current LR PHY Goku Team 2/3
  lineup; Team 1's LR INT SS Vegeta Lv58 lead does not cover its other five members.
- Teach `screen.py` the Chapter list, Area list, Link Skill LEVEL UP and RANK screens so the
  bot stops less often.
