---
name: dokkan-terrifying-supervillain-super
description: Farm Vegeta medal A on Terrifying Supervillain SUPER.
version: 0.1.0
author: Warit (pong34811), Hermes Agent
license: MIT
platforms: [windows]
metadata:
  hermes:
    tags: [Dokkan, Dragon Ball, Event, SUPER, Medal Farming]
    related_skills: [dokkan-medal-farm-awaken]
---

# Dokkan: Terrifying Supervillain! — SUPER

Use this file for the SUPER difficulty of Stage 1, “Terrifying Supervillain!”, in the “Evil-Stained Divine Power” Dokkan Event. It farms Medal A for Super Saiyan God Vegeta (Ultra Supervillain). This is separate from the “Super Saiyan God” event that supplies Medal B.

For shared stage history and run notes, see [Terrifying Supervillain stage record](../dokkan-stages/stages/terrifying-supervillain.md).

## When to Use
- The card's Awaken screen confirms Medal A is still needed.
- The current team has already cleared this SUPER stage reliably; if not, validate a safer difficulty/team first.

## Before Starting
1. Reopen the target card's Awaken screen and write down Medal A and Medal B owned/required counts. The latest inspected state was A 31/35 and B 0/35, but this is only a snapshot and may now be stale.
2. Navigate to the event stage list and visually confirm “Terrifying Supervillain!” before selecting SUPER.
3. Confirm SUPER and the 25 STA cost on the team screen. A click on the difficulty row is not proof that it selected the intended difficulty.
4. Check the full team, friend supporter, and optional Support Memory/Scenario/Reward Boost selections. Do not consume optional or limited items without explicit approval.

## Procedure
1. Navigate Home → Adventure/Start → Event → Challenge → “Evil-Stained Divine Power” → Stage 1 “Terrifying Supervillain!”.
2. Select SUPER. Verify the team-screen header and STA 25 before starting.
3. Use the validated lineup from previous successful clears. If the lineup changed, inspect levels and leader skill first; do not blindly reuse the default team.
4. Play one clear at a time while monitoring the stage. Use Auto Battle/Auto Map only when visible on a recognized battle/board screen. Wait for transitions and read the screen after every uncertain input.
5. On the result page choose the visible “OK”, never “Attempt Again”. Resolve known Dokkan Pass popups using their visible OK and friend-request dialogs with Cancel. Stop on unfamiliar dialogs.
6. Reopen the target Awaken screen after the full result flow and record A/B counts before deciding whether another run is needed.

## Observed Results
- SUPER costs 25 STA. The stage screen shows a clear-reward medal icon x1, but this does not prove how many medals reached inventory.
- A prior report described one SUPER clear as yielding 7 Medal A, while the cumulative snapshot after four clears was A 31/35 and B 0/35. These figures do not establish a fixed drop per run. Treat the actual Awaken-screen counter as the source of truth.
- The target has not been verified as LR by those counts. Do not report LR based on a battle win, result icon, or card art alone.

## Pitfalls
- `tools/ts_farm.py` can recognize a finished run and return to the stage list, but its current unknown-screen fallback taps a fixed point. Do not run it unattended; supervise every unknown state until that fallback is made fail-closed.
- Never use EX Awakening Medals; the user explicitly prohibited them. Do not use Dragon Stones to continue or refill STA. Do not activate Support Memory, Scenario, Reward Boost Energy, or other limited consumables without explicit approval.
- A different event, “Super Saiyan God”, is needed for Medal B. Repeating this stage cannot satisfy that requirement.

## Verification
- Confirm the event stage is marked clear and the full results screen has been dismissed.
- Read the target card's live Medal A/B counts. Continue farming only for the remaining requirements.
- The goal is complete only when the card itself visibly shows LR.
