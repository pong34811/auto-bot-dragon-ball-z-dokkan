# Dokkan daily session playbook (from the 2026-12-19 session)

Distilled from `skills/dokkan-stages/DAILY_SESSION_2026-12-19.md` plus the stage guides it cites
(`stages/tale-of-super-warriors-*.md`, `TROUBLESHOOTING.md`). Load this when asked to
"play today", "run the daily session", or to plan/report a full day of Dokkan play.

## Benchmark: what one good day looked like
| Item | Start | End | Delta |
|---|---|---|---|
| Rank | 143 | 153 | +10 |
| Dragon Stones | 650 | 813 | +163 |
| STA (cur/max) | 868/94 | 564/101 | -304 (max rose to 101) |
| Zeni | 94,401,275 | 97,699,327 | +3.3 M |
- 57+ stages cleared, 0 losses, 0 Dragon Stones spent. Use this as the yardstick: a day that
  spends ~300 STA on first clears should return >100 DS from first-clear rewards + missions.
- STA current above max (868/94) is normal: stored STA from rewards; it is spent first and does
  not regenerate past max. Spend it on first clears, not on re-farming.

## Day order that worked (highest DS per STA first)
1. Baseline: screenshot HOME, record Rank, DS, STA, Zeni, gift count, daily quests x/4.
2. Gift Box + completed Missions: claim (free DS; gifts had +2 DS).
3. Daily quests to 4/4 and claim, starting with the once-per-day Turtle School (Z-HARD).
4. Story Events with first-clear DS, e.g. Tale of Super Warriors (4 sagas: GT, Super, Z,
   Dragon Ball; 15 stages each, NORMAL + Z-HARD = 1 DS each; stage 15 is Z-HARD only, 15 STA).
   Each event also has Event Missions (+1 DS each); one may need a "special condition" clear —
   tap the mission to read it before running.
5. Quest Dokkan Story: continue the open Area by counter (0/3 NORMAL, 1/3 HARD, 2/3 Z-HARD;
   newer Areas also show SUPER as the 3rd step, e.g. Area 22-3: HARD 1/3, Z-HARD 2/3, SUPER 3/3).
6. Claim Missions again after the runs (MISSION button with a red "!" = unclaimed rewards).
7. Final HOME screenshot (`tools/ag_final_home.png` style) and the delta table above.

## Speed techniques
- **Scenario OFF**: toggle on the difficulty-select page; skips story cutscenes for every run.
  It can be turned back on from the same page. Big time saver for event chains.
- **Event chain runner**: with the event stage list open, invoke through the `terminal` tool from
  `tools/`: `py -3.13 claude19\chain.py 20 PREFIX` (`chain.py MAX PREFIX`). It re-runs the NEW top
  stage on Z-HARD and stops on any dialog, unknown screen, timeout, or a stage that did not clear.
  Observed ~75-110 s per Z-HARD stage with a LR Lv150 leader.
- Proven team: the one led by `LR PHY Goku Lv150` (slot number changed between runs: Team 3 vs
  Team 4) — identify it by leader on the prep screen, not by slot.
- Right-monitor shots are 721 px high: match top templates at crop offset 0, bottom ones at 1
  (`tools/claude19/w.py`). Otherwise popups read as "unknown screen".

## Known script bugs (still open after this session)
- `story_auto.py` stalls on the dark "Clear Reward" band: tap centre (240,400) manually or run
  `band.py` (TROUBLESHOOTING #5). Watch for it after every first clear.
- Team tab is tapped at x=197, not 258: verify the visible team tab/leader before Start!, and
  fix the script's x only when authorized to edit code.

## Chapter/Area progress learned
- Area 18: 18-3 Z-HARD clear unlocks 18-4 "Frieza's Final Transformation" (NORMAL, HARD, Z-HARD).
- Area 22: "The Nightmare Begins" gave +2 DS; stage 3 "Destroyer of the Universe - 1" 3/3;
  stage 4 "Destroyer of the Universe - 2" unlocked at 0/3 (next target).

## Leftover-task checklist (carry into the next day)
- MISSION red "!" — claim pending rewards.
- Character-drop stages for cards not owned: Event, Pan's Secret Adventure, Frieza 1st Form.
- Story Area 22 stage 4+.
- Snowfield (0/9); weekly stages; Vanguard of the Space Pirate needs a Low-Class Warrior
  category team (not owned) — blocked, do not attempt with a generic team.
- New SSR mission cards (e.g. Trunks PHY/AGL/INT): check for duplicates before any use; never
  sell or use as fodder without user approval.

## Day rules (unchanged, always)
- Play only on the designated (right) screen; one controller only.
- No Dragon Stones (Continue or STA refill), no EX medals, no Summon/Shop/Exchange/trades,
  no awakening without the user's instruction.

## Reporting the day
- Multi-agent reports get superseded mid-session; take final numbers only from the latest
  confirmed report (by message number) or a screenshot, and say which.
- Report in Thai: done list per controller, the start->end resource table, pending/blocked
  list, then offer the next step (e.g. Area 22-4 or claiming Missions/Gift Box).
