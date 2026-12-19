# Battle improvement plan (not built yet)

Historical note: the old Team 4 LR PHY Goku lineup had no reported Quest Dokkan Story losses
through Ch2 Area 12-2. The 2026-12-16 live scan reports the current LR PHY Goku lineups in Teams 2/3
and Team 4 empty; later Team 2 runs of 12-5/12-6 were controller-reported wins. This plan remains
unbuilt and is for when Auto starts losing.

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
