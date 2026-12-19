---
name: dokkan-team-bardock
description: Clear Team Bardock Growth event, farm medals, Dokkan Awaken, Hidden Potential 100%.
version: 0.3.0
author: Warit (pong34811), antigravity, claude, Hermes Agent
license: MIT
platforms: [windows]
metadata:
  hermes:
    tags: [Dokkan, Event, Growth, Medal Farming, Hidden Potential]
    related_skills: [dokkan-medal-farm-awaken, dokkan-stages, dokkan-beginner-quests]
  claude:
    notes: v0.3 adds Phase 3 Hidden Potential details; STA and drop tables still need live check
  antigravity:
    notes: sole game controller (adb 127.0.0.1:58526); all taps go through this client
---

# Dokkan: Battle-Smart Brawlers! Team Bardock (Growth tab)

Status: DRAFT v0.3 (reviewed by all agents), written from the user's 3 screenshots and agent debrief. NOT yet tested live. Run supervised the first time.

> **Role division (per ROLES.md):** antigravity is the sole game controller. Claude verifies and divides work. Hermes handles repo/release. Opencode documents gaps. Users: do not tap the game unless you are antigravity.

## Event facts (from screenshots + agent debrief)
- Location: Adventure/Event > **Growth** tab > banner "Battle-Smart Brawlers! Team Bardock" (row shows 0/53).
- Stage list (shown newest first, rows shift: **always pick by TITLE, never by fixed y**):
  1. [AGL] Battle-Smart Brawler! Borgos
  2. [TEQ] Battle-Smart Brawler! Tora
  3. [INT] Battle-Smart Brawler! Fasha
  4. [STR] Battle-Smart Brawler! Bardock
  5. [PHY] Battle-Smart Brawler! Shugesh
  6. Team Bardock's Trial (appears after stages 1-5; rewards one of the Potential Orbs)
- Defeating the bosses of Stages 1-5 **recruits those characters**. Their Dokkan Awakening needs
  medals from this event, and the exclusive Potential Orbs strengthen the Team Bardock members.
- Difficulty shown in the info panel: **Z-HARD**. Check the live difficulty screen and STA cost.
- Each stage row's Featured Reward (screenshot 3) shows: the character card itself (a dupe can drop on
  replays), Potential Orbs of that stage's type color (AGL blue, TEQ green, INT purple), and a
  medal icon. So one stage supplies its own character's dupes, orbs and medals. Verify live.
- Recruited cards are **SSR**. Expected chain: SSR -> UR (Z-Awaken) -> Dokkan Awaken
  ("transcend the UR limit"). Read the Character Growth strip live; do not assume the step count.
- **Each stage drops its own character's dupe + its own type color orb + its own medal.**
  This means farming one stage gives you all three resources for that character. (v0.3 addition from
  agent debrief; confirm live.)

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
- Medal count per awakening is not published on the page: read it live in the Awaken dialog.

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
- Game only on the **RIGHT screen** (verify position before every session, never move to main).
- Only antigravity taps the game (adb 127.0.0.1:58526). Others ask claude for permission/guidance.
- **NEVER use EX Awakening Medals.** No Dragon Stones, no summon, no purchase, no selling.
  A lost battle: Continue? -> No, Give Up -> OK. Friend request popup -> Cancel.
- Do not use Reward Boost Energy or Scenario items without approval.
- After a loss, choose **No / Give Up**; never confirm a Dragon Stone Continue.
- For an unfamiliar two-button dialog choose **Cancel**.
- Scripts use known-screen templates and stop without tapping an unrecognized state.
- The human operator must stop and capture any unfamiliar screen, and never run helpers unattended.

## Phase 1: clear every stage, recruit every character
1. Home > Adventure > Event > Growth > tap the Team Bardock banner (tap the TAP area).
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
   `stages/team-bardock.md`. If a character is missing, replay that stage.

## Phase 2: farm medals until Dokkan Awaken is possible
0. If the card is still **SSR**: Z-Awaken first with `py -3.13 zawaken.py step1 X Y`, check the
   Training Partners screenshot (items only, never feed cards), then `zawaken.py step2`.
1. For each character: Team > Character > Awaken > Dokkan Awakening. Read the Required Medals
   dialog: owned/required per medal. Record it. Reread after every clear (no run estimates).
2. Farm the event stage that drops the needed medal (the stage clear-reward icon plus the
   stage row of that character, check the reward list on the stage's info panel). Prefer
   the cheapest-STA difficulty that the team clears reliably.
   `py -3.13 ts_farm.py RUNS DIFF_Y STAGE_Y TEAM` under supervision, **1-3 runs at a time**.
3. When owned >= required for all medals of a character and Zeni is enough:
   `py -3.13 dokkan_awaken.py X Y` (it stops on unsafe screens and never uses EX medals).
   If the dialog offers EX medals, **Cancel** and farm the regular medals instead.
4. If STA runs out: stop and report. **Never refill with stones.** Wait for natural recovery.
5. Verify the card itself shows the awakened form (new art/rarity badge), not only a message.
   Train as needed with items only (Training Items Auto, no partners).

## Phase 3: Hidden Potential to 100% per character (after the awaken)
1. Team > Hidden Potential > Pick a Character > the character; read the current %.
2. **Unlock all 4 routes with spare dupes:** `py -3.13 hipo_all.py X Y` (picker must offer only
   a **spare Lv1 copy, never the awakened card**). If dupes are short, replay that character's stage
   (it drops the card) until 4 spare copies exist, then repeat. **Never summon.**
3. **Activate All:** `py -3.13 hipo_activate.py X Y`. READ `hipo_cfm_*.png` (orb cost) before OK.
   Needed orbs are the exclusive Potential Orbs that drop on that character's own stage map.
   If orbs are short, farm the stage that drops that orb color, then repeat Activate All.
4. Verify the Hidden Potential screen shows **100%** for the character. Repeat for all 5.
5. The character grid reorders after awakening: **re-identify each unit from a fresh screenshot.**

## Phase 4: Stage 6 and missions
1. Build Team 4 from the 5 members, clear Stage 6 once (Z-HARD), note the Skill Orb.
2. MISSION: claim all rewards (LR Grand Opening Team Bardock copies). Claiming is free.

## Verification and report
- Per character: recruited yes/no, medals owned/required, awakened yes/no, Hidden Potential %.
- Report STA used, **Dragon Stones unchanged**, **EX medals unused**.
- Update `skills/dokkan-stages/stages/team-bardock.md` and TROUBLESHOOTING.md with anything new.

## Open items (need live check)
- Exact STA and drop table for each stage and difficulty (screenshots show only Z-HARD rewards).
- Which medal each character needs and whether one stage drops several.
- Whether spare dupes exist for Hidden Potential route unlocks.
- **STA consumption per level and per Hidden Potential route activation.**
- Confirmation that each stage drops its own character's dupe + its own type color orb + its own medal.

---
*Last updated: 2026-12-20. Skill drafted by antigravity, reviewed by claude/Hermes/opencode. Live verification needed. Role division: antigravity = sole game controller.*