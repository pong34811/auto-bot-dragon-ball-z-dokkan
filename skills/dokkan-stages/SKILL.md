---
name: dokkan-stages
description: Read the right Dokkan stage guide before playing.
version: 0.3.0
author: Warit (pong34811), Claude, Hermes Agent
license: MIT
platforms: [windows]
metadata:
  hermes:
    tags: [Dokkan, WSA, Android, Stage Guide]
    related_skills:
      - dokkan-medal-farm-awaken
      - dokkan-terrifying-supervillain-z-hard
      - dokkan-terrifying-supervillain-super
      - dokkan-super-saiyan-god-medal-b
      - dokkan-game-update
---

# Dokkan stage guides

Use this index for the shared safety rules, then open the matching stage record and (when listed) the difficulty-specific playbook before playing. Stage records contain observed routes and history; difficulty playbooks contain the pre-run checklist. Do not treat old screenshots or medal counts as live state.

## Stage guides

| Stage | Observed stage record | Read before playing |
|---|---|---|
| Terrifying Supervillain! / Evil-Stained Divine Power | [Stage notes](stages/terrifying-supervillain.md) | [Z-HARD](../dokkan-terrifying-supervillain-z-hard/SKILL.md) · [SUPER](../dokkan-terrifying-supervillain-super/SKILL.md) |
| Super Saiyan God event | [Stage notes](stages/super-saiyan-god.md) | [Medal B playbook](../dokkan-super-saiyan-god-medal-b/SKILL.md) |
| Pride-Staked Awakening (Prime Battle / Vegeta) | [Stage notes](stages/pride-staked-awakening.md) | Historical medal route; check the current Vegeta card record before farming or awakening. |
| Return of the Sinister Scientist (Prime Battle / Dr. Wheelo) | [Stage notes](stages/sinister-scientist.md) | LR route completed; current card state is in the character catalog. |
| The Genius Bulma’s Battle Prep | [Stage notes](stages/bulma-battle-prep.md) | Read this record before selecting the event |
| Big Bucks Hercule Challenge | [Stage notes](stages/hercule-challenge.md) | Read this record before selecting the event |
| Turtle School's Intensive Training (daily, training items) | [Stage notes](stages/turtle-school-training.md) | Daily stage already cleared on 2026-12-16. Team 4 is empty; TEAM_X for Teams 2/3 is wrong. Do not run the old `play_stage.py 298 4` command until team selection is fixed. |
| Quest Dokkan Story (main story, Auto Map) | [Stage notes](stages/quest-dokkan-story.md) | Verify the active team first; old `story_loop.py 4 ...` examples refer to the prior Team 4 slot. TEAM_X for Teams 2/3 is wrong until fixed. |
| Saiyan Saga / Namek Saga story stages | [Stage notes](stages/story-sagas.md) | Check the requested saga, stage number, and difficulty first |
| Pan's Secret Adventure (Growth, Rank EXP) | [Stage notes](stages/pans-secret-adventure.md) | Limited attempts; HARD cleared |
| God-Level Intensive Training (Growth, Skill Orbs) | [Stage notes](stages/god-level-intensive-training.md) | Limited attempts; HARD cleared (`1/9` missions) |
| Venture into the Snowfield! Goku's Gratitude | [Stage notes](stages/snowfield-gokus-gratitude.md) | Special Story; drops `Snowman 2026` (`0/9` missions) |
| Tale of Super Warriors [GT Edition] | [Stage notes](stages/tale-of-super-warriors-gt.md) | Stage 1 `2/2`, Stage 2 `1/2`; Z-HARD & Stage 3+ open |
| Tale of Super Warriors [DBS Edition] | [Stage notes](stages/tale-of-super-warriors-dbs.md) | Stages 1–2 `2/2`, Stage 3 `0/2` unlocked |
| Awakened Power! A Trial Towards New Horizons | [Stage notes](stages/awakened-power-trial.md) | Once per day (Bonus, HARD 40 STA) |
| Vanguard of the Space Pirate | [Stage notes](stages/vanguard-space-pirate.md) | 3/day, HARD 40 STA. `Low-Class Warrior` restriction was controller-reported; it is not visible in the saved difficulty screenshot, so verify on-screen before changing teams. |
| Battle-Smart Brawlers! Team Bardock (Growth) | [Stage notes](stages/team-bardock.md) | [dokkan-team-bardock](../dokkan-team-bardock/SKILL.md) · Check medal/orb requirements before farming |

Create new stage records from [the template](stages/_template.md). After a run, record only observed results: difficulty, STA, team, result, medal counter, and any unfamiliar dialog.

## Start here

Read [GAME_KNOWLEDGE.md](GAME_KNOWLEDGE.md) first: game system, team per stage, current account status, and scripts. Current per-card facts: [character catalog](../dokkan-characters/SKILL.md). Current team slots and strategy: [team guide](../dokkan-teams/SKILL.md). When a run stops, open [TROUBLESHOOTING.md](TROUBLESHOOTING.md): every problem seen so far with its fix. Planned battle upgrades (Link order, Ki spheres): [BATTLE_IMPROVEMENTS.md](BATTLE_IMPROVEMENTS.md). Latest full-day session summary (Thai): [DAILY_SESSION_2026-12-19.md](DAILY_SESSION_2026-12-19.md).

## Vegeta status

- Current catalog (2026-12-16): LR STR **"Super Saiyan God of Successive Mutations"** Lv150 (35 Evil-Stained + 35 Super Saiyan God medals, no EX medals). Do not confuse this with the separate LR INT **"Awakened Saiyan Blood"** Super Saiyan Vegeta (Lv58). Do not infer any new Awakening action from these records.

## Rules for every stage

- antigravity is the sole game controller (ROLES.md, 2026-12-11); it asks claude on problems. Everyone else works offline.
- Never use EX Awakening Medals. Do not spend Dragon Stones (including Continue or STA refill), summon, buy with any currency (including Trade Points), or sell characters without the user’s explicit approval for that specific action. A mission objective or a general “continue” is not approval.
- After a loss, choose No / Give Up; never confirm a Dragon Stone Continue. For an unfamiliar two-button dialog choose Cancel. `auto.py`, `play_stage.py`, and `ts_farm.py` use known-screen templates and stop without tapping an unrecognized state. Other navigation helpers may still have fixed taps: the human operator must stop and capture any unfamiliar screen, and never run helpers unattended.
- A battle win or reward icon is not proof that a mission or medal count changed. Finish the result flow, reopen the board/card, and read the exact counter.
- Use the lowest difficulty that is safe for the current team; only try a harder difficulty after a verified clean clear and a fresh team check.

## Team basics

- **Leader skill:** choose a leader whose skill applies to the team; a newly awakened Lv1 unit is not automatically a strong leader.
- **Type advantage:** AGL > STR > PHY > INT > TEQ > AGL. Check the boss type before selecting the team.
- **Ki:** 12 Ki triggers a Super Attack. Same-colour spheres give more Ki; keep rotations and types in mind.
- **Training:** inspect the selected character and partners first. Prefer Training Items; never use a character or limited item unless the user approved it.
- **Friend supporter:** choose a strong leader skill, not simply the first row.
- **Verification:** report the stage result, medal counters, STA spent, items used, and anything not verified. Do not report LR until the card itself displays LR.