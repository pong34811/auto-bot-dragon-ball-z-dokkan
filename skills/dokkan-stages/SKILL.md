---
name: dokkan-stages
description: Read the right Dokkan stage guide before playing.
version: 0.2.0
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
| The Genius Bulma’s Battle Prep | [Stage notes](stages/bulma-battle-prep.md) | Read this record before selecting the event |
| Big Bucks Hercule Challenge | [Stage notes](stages/hercule-challenge.md) | Read this record before selecting the event |
| Turtle School's Intensive Training (daily, training items) | [Stage notes](stages/turtle-school-training.md) | Once per day; Z-HARD `play_stage.py 298 4` |
| Quest Dokkan Story (main story, Auto Map) | [Stage notes](stages/quest-dokkan-story.md) | `story_loop.py 4 STAGE_Y:DIFF_Y ...` |
| Saiyan Saga / Namek Saga story stages | [Stage notes](stages/story-sagas.md) | Check the requested saga, stage number, and difficulty first |

Create new stage records from [the template](stages/_template.md). After a run, record only observed results: difficulty, STA, team, result, medal counter, and any unfamiliar dialog.

## Start here

Read [GAME_KNOWLEDGE.md](GAME_KNOWLEDGE.md) first: game system, team per stage, all stages played and which script runs each. When a run stops, open [TROUBLESHOOTING.md](TROUBLESHOOTING.md): every problem seen so far with its fix. Planned battle upgrades (Link order, Ki spheres): [BATTLE_IMPROVEMENTS.md](BATTLE_IMPROVEMENTS.md).

## Vegeta status

- Done: LR **"Super Saiyan God of Successive Mutations"** Lv1/150 (35 Evil-Stained + 35 Super Saiyan God medals, no EX medals). Next: level him up with Turtle School training items.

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