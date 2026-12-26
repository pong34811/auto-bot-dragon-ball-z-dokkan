---
name: dokkan-team-bardock
description: Clear Team Bardock Growth event, farm medals, Dokkan Awaken, Hidden Potential 100%.
version: 0.6.0
author: Warit (pong34811), antigravity, claude, Hermes Agent
license: MIT
platforms: [windows]
metadata:
  hermes:
    tags: [Dokkan, Event, Growth, Medal Farming, Hidden Potential]
    related_skills: [dokkan-medal-farm-awaken, dokkan-stages, dokkan-beginner-quests]
  claude:
    notes: All six stages cleared. Check completion before spending STA.
  antigravity:
    notes: sole game controller (adb 127.0.0.1:58526); all taps go through this client
---

# Dokkan: Battle-Smart Brawlers! Team Bardock (Growth tab)

Status: All five members reached 100% and Trial shows CLEARED 1/1. Stop here on this account unless a new goal is requested. The current completion state and counters are in [stage log](../dokkan-stages/stages/team-bardock.md). Re-check the live screen and counts before continuing; play Stage 6 after all five members reach 100% Hidden Potential.

> **Role division (per ROLES.md):** antigravity is the sole game controller. Claude verifies and divides work. Hermes handles repo/release. Opencode documents gaps. Users: do not tap the game unless you are antigravity.

## Event facts (from screenshots + agent debrief)
- Location: Adventure/Event > **Growth** tab > banner "Battle-Smart Brawlers! Team Bardock" (row shows 0/53).
- Stage list (shown newest first, rows shift: **always pick by TITLE, never by fixed y**):
  1. [AGL] Battle-Smart Brawler! Borgos
  2. [TEQ] Battle-Smart Brawler! Tora
  3. [INT] Battle-Smart Brawler! Fasha
  4. [STR] Battle-Smart Brawler! Bardock
  5. [PHY] Battle-Smart Brawler! Shugesh
  6. Team Bardock's Trial (appears after stages 1-5; Skill Orb reward per notice, verify on clear)
- Defeating the bosses of Stages 1-5 **recruits those characters**. Their Dokkan Awakening needs
  medals from this event, and the exclusive Potential Orbs strengthen the Team Bardock members.
- Difficulty shown in the info panel: **Z-HARD**. Check the live difficulty screen and STA cost.
- Each stage row's Featured Reward (screenshot 3) shows: the character card itself (a dupe can drop on
  replays), Potential Orbs of that stage's type color (AGL blue, TEQ green, INT purple), and a
  medal icon. So one stage supplies its own character's dupes, orbs and medals. Verify live.
- Recruited cards are **SSR**. Expected chain: SSR -> UR (Z-Awaken) -> Dokkan Awaken
  ("transcend the UR limit"). Read the Character Growth strip live; do not assume the step count.
- **Live-confirmed on Z-HARD for Borgos and Tora:** each matching stage run cost 12 STA and dropped
  2 matching SSR Lv 1 copies, 1 medal, and `1308 S / 707 M / 70 L` type-exclusive orbs. Re-check
  rewards and STA for Fasha, Bardock, Shugesh, and Stage 6 before relying on those exact counts.

## Researched facts (official notice, dokkan.fyi/news/105865, checked 2026-12-20)
- Permanent Beginner's event. Stages 1-5 recruit SSR Borgos/Tora/Fasha/Bardock/Shugesh; their maps
  drop each character's exclusive Potential Orbs AND their Awakening Medals ("Borgos", "Tora", ...).
- Dokkan Awakened forms (UR): [Infinite Power] Borgos, [Total Invasion] Tora, [Cunning Moves] Fasha,
  [Battle-Hardened Hero] Bardock, [Ruffian's Strike] Shugesh.
- **Stage 6 is NOT next after Stage 5.** It drops Skill Orbs and needs the Team Bardock members on the
  team with Hidden Potential FULLY activated. So Stage 6 comes LAST (after Phase 3).
- First Z-HARD clear of each stage 1-6 gives 1 Dragon Stone (reward only, nothing spent).
- Event missions (0/53): recruiting all members and 100% HiPo give up to 5 LR [Grand Opening] Team Bardock.
  Collect mission rewards via MISSION button after each phase (free, no spending).
- Each member required 5 matching regular medals in this run. Verify in the Awaken dialog.

## Team per stage (account teams, see skills/dokkan-teams)
Type wheel (attacker wins): AGL>STR>PHY>INT>TEQ>AGL. Beginner 3-star Z-HARD is easy for our LR Lv150 teams.
| Stage | Boss | Team | Why |
|---|---|---|---|
| 1 Borgos | AGL | Team 3 (tab x=200) | strongest hybrid, LR PHY Goku all-types lead |
| 2 Tora | TEQ | Team 3 | same |
| 3 Fasha | INT | Team 3 | same |
| 4 Bardock | STR | Team 3 | same |
| 5 Shugesh | PHY | Team 3 (LR STR SSG Vegeta has advantage) | same |
| 6 Trial | - | Team 4 = the 5 Team Bardock members (+ LR Grand Opening as leader if owned) | stage requirement |
Fallback after a loss: Team 2 (tab x=139), then BATTLE_IMPROVEMENTS.md section 0.
Build Team 4 only after Phase 3 (needs the awakened, trained, 100% HiPo members).

## Rules
- Verify the active display layout and Dokkan target before input. With one display,
  continue on the existing display. With multiple displays, use the right display.
  Do not move the window. If the target is ambiguous, stop input and verify again.
- Only antigravity taps the game (adb 127.0.0.1:58526). Others ask claude for permission/guidance.
- **NEVER use EX Awakening Medals.** No Dragon Stones, no summon, no purchase, no selling.
  A lost battle: Continue? -> No, Give Up -> OK. Friend request popup -> Cancel.
- Do not use Reward Boost Energy or Scenario items without approval.
- After a loss, choose **No / Give Up**; never confirm a Dragon Stone Continue.
- For an unfamiliar two-button dialog choose **Cancel**.
- Scripts use known-screen templates and stop without tapping an unrecognized state.
- The human operator must stop and capture any unfamiliar screen, and never run helpers unattended.

## Phase 1: clear every stage, recruit every character
1. Home > Adventure > Event > Growth. Select "Battle-Smart Brawlers! Team Bardock".
   When the upper artwork already shows Team Bardock and the lower row is highlighted
   (tools/bardock_event_wait.png), tap the highlighted row once to enter. Wait for
   numbered stages. If still selected with TAP visible, use the TAP prompt once
   after verifying the same banner. Do not select the dimmed events above or below.
   Compare tools/bardock_stages.png for layout only. With Trial visible above
   Shugesh, look directly below Shugesh for "4. [STR] Battle-Smart Brawler! Bardock".
   Verify the live title before selecting. Do not use ag_bd_run.sh for navigation
   because it taps through results even if stage selection fails.
2. For N in 1..5 (order 1 to 5, **by title**). The stage list lists the NEXT stage unlocked, so
   after each clear scroll to top and require the title of the next stage:
   - Open the stage, pick difficulty (Z-HARD if offered, else the highest available), confirm STA.
   - Team: **LR PHY Goku Lv150 teams are tabs 2/3** (tab x: 1=78, 2=139, 3=200, 4=260, 5=320, y=180).
     Check the lineup visually; type-advantage teams are an improvement, not required.
   - Run with `py -3.13 play_stage.py DIFF_Y TEAM` from the difficulty screen, or
     `py -3.13 ts_farm.py 1 DIFF_Y STAGE_Y TEAM` from the stage list. Result page: OK, never
     "Attempt Again". Dokkan Pass popup: its OK. Friend request: Cancel.
   - Verify the stage shows a clear mark (0/1 -> 1/1) and a "recruited character" dialog.
3. Skip Stage 6 for now (locked behind 100% HiPo, see Researched facts). Collect MISSION rewards.
4. Check Team > the 5 characters exist (Borgos, Tora, Fasha, Bardock, Shugesh). Record in
   [stage log](../dokkan-stages/stages/team-bardock.md). If a character is missing, replay that stage.

## Phase 2: prepare each card for Dokkan Awaken
0. If the card is still **SSR**: Z-Awaken first with `py -3.13 zawaken.py step1 X Y`, check the
   Training Partners screenshot (items only, never feed cards), then `zawaken.py step2`.
1. Confirm identity per `dokkan-medal-farm-awaken` §1a before opening Awaken. Read the live
   Required Medals dialog and record owned/required. Re-read after every clear; do not estimate runs.
2. Farm the matching character stage for both its regular medals and spare duplicates. Use the
   clear-reward icon and stage info panel to confirm the stage. Prefer the cheapest-STA difficulty
   that clears reliably; run `py -3.13 ts_farm.py RUNS DIFF_Y STAGE_Y TEAM` under supervision,
   **1-3 runs at a time**. Re-check the live medal and duplicate counts after every run.
3. **Before Dokkan Awakening, unlock all 4 Hidden Potential routes** with 4 spare matching Lv 1
   copies one route at a time. Confirm the selected copies are spares of the right
   name/type, never the main card. If duplicates are short, farm more first. Do not feed them for
   training or Super Attack before all four routes are unlocked.
4. When all required regular medals are owned and the four routes are open, train the main card to
   the required level using Training Items only (no cards, Kais, or partners), then Dokkan Awaken
   manually after checking the regular medal and Zeni totals. If the dialog offers EX medals, **Cancel** and farm
   regular medals instead. Verify the awakened form on the card itself.
5. Raise Super Attack to 10 with matching spare cards farmed from that character's stage, never
   Kais. If copies are short, farm more and re-check that the selected cards are spares.
6. If STA runs out: stop and report. **Never refill with stones.** Wait for natural recovery.

## Phase 3: finish Hidden Potential to 100% per character (after the awaken)
1. Team > Hidden Potential > Pick a Character > the character; read the current %.
2. Confirm all 4 routes were opened before Dokkan Awakening. If any route is still locked, stop and
   ask the lead for review rather than consuming a card or awakening another copy.
3. Confirm SA is 10/10 so every Hidden Potential node is available. If short, follow Phase 2, step 5 to
   farm matching spare copies; do not use Kais.
4. **Activate All:** Open the preview manually only if bulk nodes remain. Read the exclusive orb cost before OK. Avoid hipo_activate.py because it can confirm immediately after saving a screenshot.
   On resume, capture a new screen. If the portrait is ambiguous, use Pick a Character and inspect card details. For Fasha compare the portrait and Super INT badge to [Cunning Moves] Fasha in tools/ag_fasha_dk.png. Ignore the old inventory in that image.
   For a choice node, inspect its preview without committing. Cancel if reset, stones, unclear cost or wrong orbs appear. If unresolved, record the open node and move on to another independently verified member.
   Needed orbs are the exclusive Potential Orbs that drop on that character's own stage map.
   If orbs are short, farm the stage that drops that orb color, then repeat Activate All.
5. Activate any remaining choice nodes manually; `Activate All` can leave progress below 100%.
   At 97–99%, zoom out to inspect all four branches, including the outermost lower-left star. Zoom back in and verify an empty choice node, character and exclusive orb cost before confirming. Never reset an assigned skill. A disabled Activate All button alone does not prove completion.
   Verify the screen itself reads **100%** before reporting completion. Repeat for all five.
6. The character grid reorders after awakening: **re-identify each unit from a fresh screenshot.**

## Phase 4: Stage 6 and missions
1. Build Team 4 from the 5 members, clear Stage 6 once (Z-HARD), note the Skill Orb.
2. MISSION: claim all rewards (LR Grand Opening Team Bardock copies). Claiming is free.

## Verification and report
- Per character: recruited yes/no, medals owned/required, awakened yes/no, Hidden Potential %.
- Report STA used, **Dragon Stones spent and earned separately**, **EX medals unused**.
- Update `skills/dokkan-stages/stages/team-bardock.md` and TROUBLESHOOTING.md with anything new.

## Completion checks (2026-12-20)
- Skip completed characters. If all five show Activation 100% and Trial shows CLEARED 1/1, stop without replaying.
- Shugesh reached 97% after Activate All. Finish individual stars manually. For Fasha at 99%, pan the lower-left branch away from the edge to inspect the final star. Verify the current preview before spending orbs.
- Claim eligible free missions before building Team 4. The successful lineup used LR INT [Grand Opening] Team Bardock as leader plus all five members. Inspect the existing lineup first.
- Trial cost 12 STA on Z-HARD and awarded Bronze Skill Orbs. Check current costs and rewards on future runs.
