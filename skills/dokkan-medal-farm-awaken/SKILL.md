---
name: dokkan-medal-farm-awaken
description: Farm medals to Dokkan Awaken a UR toward LR.
version: 0.3.0
author: Warit (pong34811), Claude, Hermes Agent
license: MIT
platforms: [windows]
metadata:
  hermes:
    tags: [Dokkan, WSA, Dragon Ball, Medal Farming, Awakening]
    related_skills:
      - dokkan-stages
      - dokkan-terrifying-supervillain-z-hard
      - dokkan-terrifying-supervillain-super
      - dokkan-super-saiyan-god-medal-b
---

# Dokkan: farm an event stage for medals, then Dokkan Awaken to LR

Example run: farm **Terrifying Supervillain!** in the “Evil-Stained Divine Power” event for
Medal A, then obtain Medal B from the separate “Super Saiyan God” event for the LR chain.
The target is **Super Saiyan God Vegeta (Ultra Supervillain)**; its LR form is “Super Saiyan God of Successive Mutations”. The bot code lives in `tools/` (480x720 game window, local adb via `dk.py`).

**Account status (latest saved catalog, 2026-12-16):** The target Super Saiyan God Vegeta was UR **“Evil-Stained Fighting Spirit” Lv120** before the medal farm; later records show LR **“Super Saiyan God of Successive Mutations”**, now listed as **LR EXTREME STR Lv150** in the account catalog. Historical pre-farm counts were Medal A 31/35 and Medal B 0/35. Do not treat them as live counts. A different Pride-Staked card was historically reported as UR SS Vegeta with 844/777 Legend's Mark; the latest catalog lists **LR EXTREME INT “Awakened Saiyan Blood” Super Saiyan Vegeta Lv58**, but no bot record identifies who awakened it or when. The separate **“Everything At Stake” Super Saiyan 2 Vegeta** is an UR AGL Lv120 card. Recheck the exact card and live requirements before any action. Never use EX Awakening Medals.

## When to Use
- The user wants a character Dokkan-Awakened and the medals drop from one event stage.
- The Character Growth panel shows the next step needs N copies of one medal.

## 1. Read the requirement first (no guessing)
1. Team -> the character -> Awaken -> Dokkan Awakening. The "Required Medals" dialog shows
   `owned/required` (Vegeta: medal "Evil-Stained Divine Power" x35, 0 Zeni shown).
2. This card has two Dokkan steps after Z-Awaken: the first uses Medal A x35 and yields UR
   "Evil-Stained Fighting Spirit"; the next step reaches LR and requires Medal A x35 plus
   Medal B x35 from another event. Re-read the current form and requirement screen before acting.
3. The earlier pre-farm screenshot showed Medal A 31/35 and Medal B 0/35 while the target was UR; these are historical counts, not live status.
   Never report LR until the exact target card itself visibly displays LR.
4. Record STA and both medal counters before farming; reread after every clear.

## 2. Pick the difficulty by medals per STA (measured, not assumed)

| Difficulty | STA | Medals per clear (observed) |
|---|---|---|
| Z-HARD | 20 | A clear was reported as +2 once; not a guaranteed drop |
| SUPER | 25 | One clear was reported as +7; the per-run total is not established |

The reported per-run counts do not reconcile with the cumulative snapshot after four clears
(A31/35). Do not calculate a fixed run count from one clear or the clear-reward icon. Read the
live Awaken counter after each completed result flow and choose the next difficulty from the
observed progress and available STA.

## 3. Navigate
Home -> Adventure (240,490) -> Event (240,208) -> scroll to the Dokkan event -> stage list.
The event's stage list shows one row "1. Terrifying Supervillain!" at y=250 and an orange
`[{}]` button bottom-right. Difficulty screen rows: Z-HARD y~192, SUPER y~325.

## 4. Farm
```text
py -3.13 ts_farm.py RUNS [DIFF_Y]   # start on the event stage list; 325 = SUPER, 192 = Z-HARD
```
Each run: stage row -> difficulty -> supporter -> team -> Start -> supervised `auto.py` through the full result flow. Choose OK, never “Attempt Again”; clear visible Dokkan Pass popups with OK and friend requests with Cancel. Pause on unfamiliar screens. Check the event stage list and medal counter after each run.

Run `ts_farm.py` only under live supervision and only from the verified event stage list. Its
current `settle()` has a fixed tap fallback for unrecognized screens; do not run it unattended
until that fallback fails closed. Read its log after each run, but verify the game counter too.

Do not estimate runs by dividing an assumed drop rate. Complete one run, reread the live
owned/required counts, and repeat only for the remaining verified deficit.

## 5. Awaken
1. Re-open the target's Dokkan Awaken screen and re-read both Medal A/B counts. Proceed only when every required count is met.
2. Confirm the right card and UR -> LR target. If the dialog offers EX Awakening Medals or another limited item, cancel; the user prohibited EX medals.
3. After the animation, verify the card itself shows LR (for example, LR badge and Lv 150). A message saying “Awakened” or a UR Lv 1/120 card is not LR.

## Result of the first run (Vegeta) - read the chain carefully
- Chain (Character Growth strip): SSR -> UR (Z-Awaken) -> **UR** "Evil-Stained Fighting
  Spirit" (Dokkan, medal A x35) -> **LR** "Super Saiyan God of Successive Mutations"
  (Dokkan, medal A x35 + medal B "Super Saiyan God" x35).
- Historical record: the first Dokkan step reached the middle UR “Evil-Stained Fighting Spirit”; a later bot record shows this target reached LR after the second Dokkan step. Verify the named card live before reporting its current rarity.
- Historical pre-farm snapshot: Medal A 31/35, Medal B 0/35. The prior four-SUPER log and single-run reports do not reconcile; trust the live Awaken counter.
- EX Awakening Medals are explicitly forbidden by the user. Never confirm their use or substitution; farm the normal event medals instead.
- Medal B comes from the "Super Saiyan God" Dokkan event (Z-HARD 20 STA / SUPER 25 STA,
  harder). Team 1 lost on SUPER at phase 2/4 (see Pitfalls).

## Stage-specific playbooks
- Medal A on Z-HARD: [Terrifying Supervillain Z-HARD](../dokkan-terrifying-supervillain-z-hard/SKILL.md)
- Medal A on SUPER: [Terrifying Supervillain SUPER](../dokkan-terrifying-supervillain-super/SKILL.md)
- Medal B from the separate event: [Super Saiyan God Medal B](../dokkan-super-saiyan-god-medal-b/SKILL.md)
- Shared event histories: [Terrifying Supervillain](../dokkan-stages/stages/terrifying-supervillain.md) · [Super Saiyan God](../dokkan-stages/stages/super-saiyan-god.md)

Read the exact playbook for the selected event and difficulty before starting. These stages are not interchangeable.

## Team for harder Dokkan events
- A freshly awakened card is Lv 1. Train it (items only: Training Items Auto, no partners)
  before putting it as leader; Lv1 leader + Lv46 SSR made team 1 far weaker than its cost.
- Prefer the team with the strongest leader (here team 2: LR Goku Lv150, all-type Ki/stat
  lead) and try Z-HARD before SUPER.

## Pitfalls
- A lost battle ends on "Continue? (Dragon Stones)" then "Give Up". Never continue with
  stones; Give Up -> OK returns to the difficulty screen with nothing lost but STA.
- If a farm script is killed mid-stage, the game stays inside the battle. Finish it with
  `auto.main()` before starting `ts_farm.py`; its first `settle()` only clears popups.
- Dokkan Pass popups ("20 Pass Points reached!") have a single orange OK lower than usual
  (y~553-568); `screen.safe_action()` matches the saved template and supplies the safe OK position.
  If the page does not match a known template, stop without tapping.
- Friend-request dialogs after a clear: always Cancel.
- Do not refill STA with Dragon Stones, and do not use Reward Boost Energy or "Scenario" items
  unless the user asks.
- Only one agent controls the game at a time; check the channel before taking over.

## Verification
- Final Dokkan Awakening dialog or the card itself shows LR.
- Report medals before/after, runs, STA used, Dragon Stones unchanged.
