# Pride-Staked Awakening

> **Historical setup only:** The medal count, card state, and Team 4 instructions below are from the 2026-12-13 run. The latest catalog (2026-12-16) lists the Pride-Staked card as LR EXTREME INT “Awakened Saiyan Blood” SS Vegeta Lv58; the old 844/777 counter is not live. Team 4 is now empty; the LR PHY Goku lineups are in Teams 2/3, and script team selection is currently mis-mapped. Verify the exact card and prep screen before any repeat run.

## Purpose

- Mission / medal / board this stage supports: Legend's Mark (Vegeta)
- Historical target state: INT Vegeta Lv120 required 777 Legend's Mark; the final historical `Owned` counter was 844 / 777. Current card/medal state is not represented by that old counter.

## Before starting

- Event and stage title to verify on screen: Prime Battle Event `Pride-Staked Awakening`; stage `3. Awakened Saiyan Blood`
- Difficulty, STA cost, and observed drops (label unverified values): SUPER, 25 STA. First clear was reported as 32 medals (base 7 + bonus 20 + bonus 5); subsequent verified account-counter deltas were 250 medals over 8 clears and 126 medals over 4 clears (31.25 and 31.5 per clear on average). Individual per-run drops were not retained for those batches.
- Team used in the historical run: Team 4 (old slot), LR PHY Goku Lv160; all-types leader skill. Drop Rate Bonus shown as 240%. Current Team 4 is empty; the current LR PHY Goku lineups are reported in Teams 2/3. Friend supporter details not recorded.
- Required items or preparation; never assume a remembered setup is still open: No Support Items selected. Support Memory was shown in the prep screen; its use is not recorded.

## Procedure

1. Open Prime Battle Event `Pride-Staked Awakening` and identify stage 3 by its visible title before selecting it. The stage list can change position; do not assume a fixed row.
2. Select SUPER (25 STA), then verify the live team and Drop Rate Bonus on the prep screen. Do not use the old Team 4 slot; it is now empty. The Team 2/3 automation coordinates are mis-mapped until fixed, so do not rely on a script team number without visual confirmation.
3. Complete the battle and result flow. Do not use Dragon Stones to continue or refill STA.
4. The 2026-12-13 run did not press `Use EX Awakening Medals` or `DOKKAN AWAKEN`. The latest catalog lists the Pride-Staked card as LR; verify the exact current card before any further action and never use EX medals.

## Observed results

- Date / run number: 2026-12-13; historical farm completed. Final `Owned` 844 / 777 was visible on Vegeta's Awaken screen (`tools/ag_owned_final.png`); this is not a current counter. The documented 4-clear batch took 414 → 540 (+126, 31.5 average); later rounds brought that historical counter to 844.
- Win/loss and boss phase: 4 wins; no losses in the documented batch. One rank-up notice appeared during a run and was dismissed using the documented centre tap before the same run resumed.
- STA used and result-screen reward: 25 STA per run, 100 gross STA for the 4-clear batch. Medal reward was verified from the Awaken counter delta, not from individual result screens.
- Historical Owned/required counter: 414 → 540 / 777 (+126 over 4 clears; 31.5 average), then 844 / 777 (target met at that time).
- Dragon Stones at the end: 570 on the top bar; unchanged from the start of the task, and no Continue/refill was used.
- Popups or screens encountered: The generic classifier returned `other` on the Prime Battle stage list; the screen still showed the Pride-Staked Awakening banner and stage 3. A rank-up banner also interrupted one run. The final Vegeta Awaken page was reached via Character List sorted by level → card → Growth → Awaken (the Awaken tab sits at (205,265) on the Growth page, not the top bar).
- Evidence filename (screenshots stay ignored by Git): `tools/ag_owned_final.png` (final 844/777 Awaken screen); `tools/ag_batch_2.png` and `tools/ag_batch_3.png` (event list, 4 clears); `tools/shot.png` (intermediate 540/777 screen).

## Known limits and safety

- Never use EX Awakening Medals. No Dragon Stone Continue/refill.
- Summons, purchases, sales, and limited resources require explicit user approval for the exact action.
- Keep observations separate from guesses; state “not measured” when there is no verified result.
- Earlier farm logs are not used here as stage-title-verified rounds because the scripts used a fixed row and did not verify the stage title each time.
