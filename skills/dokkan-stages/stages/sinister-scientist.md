# Return of the Sinister Scientist

## Purpose

- Mission / medal / board this stage supports: Dr. Wheelo (SSR -> UR -> LR)
- Target card and exact requirement:
  - Stage 1: Dr. Wheelo (EXTREME AGL, SSR)
  - Stage 2: Warrior's Mark (Dr. Wheelo) x15 (SSR Lv100 -> UR Lv120)
  - Stage 3: Legend's Mark (Dr. Wheelo) x777 + 7,770,000 Zeni (UR Lv120 -> LR Lv1/150)

## Before starting

- Event title to verify on screen: Prime Battle Event `Return of the Sinister Scientist` (under Event > Growth tab).
- Stages:
  - `1. Resurrection from a Wall of Ice` (Z-HARD)
  - `2. A Brain Seeking the Strongest Body` (Z-HARD, 12 STA)
  - `3. Sinister Genius Scientist` (SUPER, 25 STA)
- Team and drop bonus observed on Stage 3: Team 1 (LR PHY Goku Lv150 leader, Saiyan Saga team, Guest LR INT Nappa Lv150), Bonus Drop Rate **920%**.
- Keep `BOOST` OFF and `Use Reward Boost Energy` unticked.

## Procedure

1. Open HOME > START > Event (`(240, 210)`) > `Return of the Sinister Scientist` (`(240, 480)`).
2. On the stage list, `3. Sinister Genius Scientist` is at `(240, 250)`, difficulty `SUPER` (25 STA) at `(240, 168)`.
3. Farm Stage 3 using `py -3.13 lead_farm.py <RUNS> 168 250` (takes ~2.5–3 min per run; tapping difficulty goes straight to the prep screen).
4. Check `Owned` via TEAM > Growth > Awaken > Dr. Wheelo UR Lv120 (`(148, 360)`).
5. When `Owned >= 777`, tap the red `DOKKAN AWAKEN` button on the right (`(385, 595)`), never `Use EX Awakening Medals`, then confirm `OK` (`(330, 455)`).

## Observed results

- Date: 2026-12-13
- Stage 3 clears: 11 clears total (1 first clear + 5 runs + 5 runs), 0 losses, 0 Continue/refill.
- Medal progress observed on Dr. Wheelo UR Lv120 Awaken screen:
  - Start: 0 / 777 (`tools/ag_now.png`)
  - After 6 clears: 436 / 777 (`tools/ag_wheelo_medals.png`, ~72.7 medals/run)
  - After 11 clears: 844 / 777 (`tools/ag_wheelo_ready_lr.png`, ~81.6 medals/run in second batch)
- Dokkan Awaken to LR: Completed using 777 Legend's Mark (Dr. Wheelo) and 7,770,000 Zeni (`tools/ag_wheelo_lr.png` — LR EXTREME AGL Dr. Wheelo Lv 1/150, Cost 99).
- Resources at completion (`tools/ag_final_home.png`):
  - Dragon Stones: 579 -> 580 (+1 from Stage 3 first clear, 0 spent)
  - Zeni: 133,416,499 -> 125,646,499 (-7,770,000 for LR Awaken)
  - EX Awakening Medals: 100 Owned (0 spent)
  - STA: 554/999 (Rank 107)

## Known limits and safety

- Never use EX Awakening Medals (`Use EX Awakening Medals` button in the center).
- Never use Dragon Stones for Continue or STA refill.
- Daily login reset can kick the game back to HOME (`Returning LOGIN BONUS` + `News`) between batches; clear those popups and re-enter the stage list before resuming `lead_farm.py`.
