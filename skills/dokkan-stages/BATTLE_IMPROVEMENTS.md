# Battle improvement plan (not built yet)

Today every stage runs with the game's own Auto Map + Auto Battle. Team 4 has not lost a
Quest Dokkan Story stage through Ch2 Area 12-2, so the plan below is for when Auto starts losing.

## 1. Team order for Link Skills
- Battle rotation: slots 1+2 attack together, then 3+4, slots 5+6 float. Cards that share
  Link Skills only buff each other when they stand next to each other in the same turn.
- Step 1 (read only): open each team-4 card's detail page, record its Link Skills
  (name + level) in `team4_links.json`. Do not guess link names from memory.
- Step 2: score every pair = number of shared links; pick the order with the best
  rotation pairs (leader LR PHY Goku should sit with his best partner).
- Step 3: test by clearing the same stage with the old and new order; compare turns and HP left.
- Teams 2 and 4 already hold the same six cards in different orders: use them as A/B.

## 2. Know every card before collecting Ki spheres
- Per card record: type (AGL/TEQ/INT/STR/PHY), class, Ki needed for Super Attack
  (12, LR 12 and 18), passive conditions.
- Sphere rule: same-type spheres give the most Ki, rainbow = 1, opposite type = 0.
- Manual mode idea: screenshot the sphere board, detect colours, choose the swipe path that
  gives the active attacker the most same-type spheres (aim: reach 12 Ki, or 18 for LR).
- Keep Auto for easy stages; switch to manual only on stages Auto loses, because manual
  play is slower and needs new screen detection.

## 3. Other quick wins
- Level LR Vegeta (Lv1/150) with Training items from Turtle School so team 1 becomes usable.
- Teach `screen.py` the Chapter list, Area list, Link Skill LEVEL UP and RANK screens so the
  bot stops less often.
