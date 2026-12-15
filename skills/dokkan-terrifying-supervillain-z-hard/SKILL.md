---
name: dokkan-terrifying-supervillain-z-hard
description: Farm Vegeta medal A on Terrifying Supervillain Z-HARD.
version: 0.1.0
author: Warit (pong34811), Hermes Agent
license: MIT
platforms: [windows]
metadata:
  hermes:
    tags: [Dokkan, Dragon Ball, Event, Z-HARD, Medal Farming]
    related_skills: [dokkan-medal-farm-awaken]
---

# Dokkan: Terrifying Supervillain! — Z-HARD

Use this file only for the Z-HARD difficulty of Stage 1, “Terrifying Supervillain!”, in the “Evil-Stained Divine Power” Dokkan Event. This stage farms Medal A for Super Saiyan God Vegeta (Ultra Supervillain). It does not provide the second medal type needed for the later LR step.

For shared stage history and run notes, see [Terrifying Supervillain stage record](../dokkan-stages/stages/terrifying-supervillain.md).

## When to Use
- The target card's Awaken screen says Medal A is needed.
- Z-HARD is the intended lower-cost option, or SUPER is not safe for the current team.

## Before Starting
1. Open the target card's Awaken screen and record Medal A owned/required, Medal B owned/required, STA, and Zeni. The latest checked snapshot showed A 31/35 and B 0/35; always reread the live counter.
2. Confirm the event, stage name, Z-HARD label, and 20 STA cost on screen. Do not trust the last click or a remembered row coordinate.
3. Review the selected team and supporter. Check selected Support Memory, items, Scenario, and Reward Boost Energy. Do not activate or consume optional boosts without explicit approval.
4. Only the assigned game controller may send game input. Stop if another agent is controlling the game.

## Procedure
1. Navigate Home → Adventure/Start → Event → Challenge → “Evil-Stained Divine Power” → Stage 1 “Terrifying Supervillain!”. Confirm the title before selecting difficulty.
2. Select Z-HARD and confirm the team screen still says Z-HARD and STA 20. If the header disagrees, back out and reselect by the visible label.
3. Use the previously tested team and supporter only after visually checking the lineup. Start the stage and use the game's Auto Battle/Auto Map only when those controls are visibly present and the stage is recognized.
4. At every fork, wait for the board to settle and inspect the route before choosing. In battle, select Ki spheres or use Auto Battle; never tap through an unknown screen.
5. On the result page, visually choose “OK”, not “Attempt Again”. Clear a known Dokkan Pass reward with its visible OK button. On friend-request dialogs choose Cancel. If a dialog is unfamiliar, stop and inspect it.
6. Return to the event list, then reopen the target Awaken screen. Record the exact Medal A/B counts; result icons and “Clear Reward” badges are not inventory proof.

## Observed Results
- The difficulty screen shows STA 20 and a clear-reward medal icon x1; an earlier run report said the counter increased by 2. Treat actual drops as variable and verify the owned count after each clear.
- Do not estimate the number of runs from the reward icon. Continue only after rereading the live owned/required count.

## Pitfalls
- A battle win is not a cleared stage: finish the map, result page, and reward popups before checking the counter.
- `tools/ts_farm.py` has a fallback action for screens it does not recognize. Do not leave it unattended; stop on an unknown screen until that fallback is removed or safely verified.
- Never use EX Awakening Medals; the user explicitly prohibited them. Never refill STA with Dragon Stones. Do not activate paid or limited boosts without the user's explicit approval.
- If a loss prompt appears, do not spend Dragon Stones to continue. Give up, confirm, and reassess the team.

## Verification
- The event list shows this stage cleared after the result flow.
- The target card's Awaken screen shows the updated Medal A count. Report the run as partial until the card itself visibly reaches the requested rarity.
