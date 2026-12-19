# Dragon Ball Z Dokkan Battle (com.bandainamcogames.dbzdokkanww)

Game window renders 480x720; coords below are game-local. Project helpers: `D:\bot_dragon_ball_dokan\tools` (`dk.py`, `auto.py`, `campaign.py`, `zawaken.py`), repo `pong34811/auto-bot-dragon-ball-z-dokkan`.

## Common buttons
| Where | Button | x,y |
|---|---|---|
| bottom nav | HOME | 77,690 |
| home | MISSION | 367,465 |
| home | Panel Missions (Beginner/Intermediate boards) | 35,390 |
| home | START (quests) | 240,490 |
| popups | orange Close/OK bottom | 240,670 |
| confirm dialogs | OK (right) / Cancel (left) | 328,410 / 150,410 |
| reward "Item(s) Accepted" | OK | 240,518 (or 240,435 for single item) |
| mission/panel screens | Accept all | 380,690 |

## Stage autoplay (auto.py)
- In-stage detection: template of the ITEM button box (370,628)-(440,658).
- Battle vs board: template of top-left phase text (44,2)-(96,14).
- Board: tap card 1 at (130,595). Forks: detect blue arrow pixels (r<15, 112<g<128, 212<b<230) and tap the right-most cluster.
- Battle: tap a ki sphere ~ (240,345) to attack.
- Orange popup: the two-pixel check at (280,680) and (300,668) is only a heuristic. Visually identify the dialog and its OK button before confirming; reward dialogs can change height with the number of items, so one fixed crop or pixel pair may miss another layout.
- Mid-stage "Battle Results / Rewards Acquired" (green panel, small yellow ▼ at ~420,697): the ▼ ignores adb taps; tap (240,400) to continue. It appears after a board battle, NOT at stage end — the board map follows, so keep autoplaying. Its "Awakening Medals ×N" line has no medal type; read real counts only on the card's Awaken screen.
- Long Super Attack / phase-change animations can exceed a 12 s idle window; run autoplay with a longer idle stop (e.g. `auto.py 250 3.0 15`) rather than treating those frames as unknown screens. Story cutscenes mid-stage show `>> SKIP` top-right (~436,22); K.O. transitions continue at (454,658).
- Stage-end flow (event stages): Battle Results (centre tap) -> first-clear "Clear Reward: N Dragon Stone(s) acquired" banner over the result panel (one-time, centre tap (240,400) closes it) -> friend request (Cancel 150,~470) -> result screen. The result screen comes in two layouts: Attempt Again + OK (OK at 328,677) or a single centred OK (240,677); classify them separately and take the tap from the classifier, because a hard-coded (328,677) misses the single-OK button.
- Result screens: use (240,400) only after visually confirming a known result screen whose continue control is there. Never use a centre tap as a generic skip for an unknown screen; stop and inspect rather than tapping through possible confirmation, purchase, or Summon dialogs.
- Stage select: difficulty rows at y 168/298/430/562. On the team-prep screen Start! is (355,679); (385,688) is the bottom bar/Summon overlay and does not start. campaign.py Start detection is still unreliable — read the start control from a fresh screenshot. After choosing a difficulty, verify the team-screen header and STA cost before starting; a sent tap may not have selected the row you intended.

## Knowledge hub and teams
- Project hub: `skills/dokkan-stages/GAME_KNOWLEDGE.md` (system, teams, stages, scripts); consult it for context and update it only when the job includes hub maintenance.
- Team List: bottom nav TEAM (160,690) -> Team Menu "Team" (150,172) -> tabs 1-5 at y 127 (x 100/170/238/306/375). Each tab page shows two team cards (leader skill, cost, link count); the "Selected" banner marks the team the prep screen uses by default.
- Default to the strongest proven team (LR Lv150 leader with an all-types fallback leader skill). Never lead with a freshly awakened Lv1 card; a weak leader plus first-row friend supporter lost a SUPER event that the proven team cleared.
- Prep-screen team tabs (y 180) are evenly spaced ~60 px: 1 x78, 2 x~139, 3 x~200, 4 x~260, 5 x~320; "List of Teams" is x~395. Check any hard-coded table (e.g. `play_stage.TEAM_X`) against these: a value of 240 lands on tab 4 and 402 on List of Teams. `ts_farm.py` defaults to team 1, so pass the team explicitly.
- Team slots get reshuffled (a lineup moves to another slot, a slot is emptied). An empty slot leaves Start! disabled, which scripts misreport as "out of STA". Describe teams in docs by leader + lineup, not slot number, and read the prep-screen lineup (or "TEAM FROM PREVIOUS CLEAR") before Start!.

## Prime Battle event list
- The stage list can show only one playable stage at a time. The "03" badge at (374,596) is a Dragon Stone mission button, not a stage switcher: tapping it opens a Dragon Stone mission screen. Do not treat it as stage 3 or assume the next stage is behind it.
- The list's bottom ~100 px is covered by the Shop/Summon overlay. Taps at y620+ open Baba's Shop or the Summon screen instead of selecting a stage. Pick a stage by its visible title/number in the list area; a fixed bottom-row coordinate will hit the wrong UI.
- After a clear the list shows "CLEARED!" and that stage's counter (e.g. 1/1). The next stage may be in the same list or gated by the previous clear. Re-read the list and verify the title before starting; do not queue a fixed row across clears.

## Prime Battle stage start: the Dragon Stone trap

- On a stage-start screen `Restore Normal` (~282,611) is the Dragon Stone STA refill/Continue; `BOOST` (~277,601) sits directly above it. A tap in that cluster can toggle Restore Normal ON and spend Dragon Stones without starting the stage. Before any start tap, capture and confirm Restore Normal reads OFF; if it is ON, tap it once to OFF, then start with a control identified from a fresh screenshot above the y620 shop/summon band.
- The `Confirm Event` dialog that a medal tap opens is not a reliable start: repeated taps may do nothing. Press BACK once and re-enter via HOME > START > Event > the event banner (e.g. "Return of the Sinister Scientist") > stage list; read each stage's number/title and counter (e.g. "2. A Brain Seeking the Strongest Body" vs "1. Resurrection from a Wall of Ice") before tapping, because order and unlocked stages change.
- On the event stage list the bottom ~100 px is the Shop/Summon overlay; taps at y620+ open it instead of the stage. Start from a control above that band and re-read the stage title after the screen changes.
- On the difficulty screen start by tapping the difficulty row itself (Z-HARD row ~240,167), which opens the team-prep screen; the BOOST/Restore toggles below it never start the stage.
- After Start, a still board with HP 100% and numbered move cards near the bottom (~128,595 / 238,580 / 346,565) is the stage waiting for a move pick, not a hang: centre/HOME taps do nothing there. Run `auto.py` (or `play_stage.py`) from that screen; do not force-stop.

## Movement-phase dialogs, start buttons, and result buttons

- Tapping a card on the movement board opens the character detail plus a link-skill dialog. Its OK is right-aligned around (224,627)-(224,645). Tapping the centre while the dialog is up reopens it; close OK, then tap the card again to select/move.
- auto.py classifies unknown screens as "other" and stops. In the movement phase that is often this character/link dialog, not a hang: close OK, then resume auto.py. A "PERFECT!!!!" or ATK effect frame is still the battle; tap Auto (~240,691) to advance, then re-screenshot.
- The result screen's OK is right-aligned around (312,664) with Attempt Again at (83,666) on this build; the older 328,677/240,677 examples miss this layout. Take the OK tap from the screenshot, not a fixed centre.

## Startup and popup screens
- After navigation the game can show a version/loading screen: "Version 6.7.0" at the top, "TAPTOSTART" (~144,325), "Now Loading..." (~156,353). Tap the start button, wait ~20 s, then re-screenshot. Do not tap through the loading animation; a tap during it often lands on the wrong screen.
- Home news popups have Close at (208,658) (some older popups use 240,670). Close them before navigating; they overlay the bottom nav and can swallow taps.
- The bottom nav is at y690-700. A centered dialog (~410) or a reward banner (~670) can overlap the nav. Identify the dialog and its effect before tapping; do not use the nav row as a universal OK.

## Quest Dokkan Story
- Home START (240,490) -> "Quest Dokkan Story" (150,397) -> chapter -> area -> stage list (newest on top; back 98,610) -> difficulty NORMAL/HARD/Z-HARD at y 166/298/430 (story STA 8/9/12). Turn on Auto Map (245,700) and Auto Battle (297,700) once on the difficulty screen.
- Each stage card's Clear Reward x/3 counts first clears, not access: `NEW` at `0/3` is newly available, not locked. For an offline guide, put NORMAL, HARD, Z-HARD, and the last confirmed counter on one row per stage; record an interrupted difficulty as unknown without changing the confirmed counter.
- Z-HARD clears can show a "Completed x/3" mission popup (OK 240,597) before the result screen.
- The game can crash right after a clear (window disappears, scripts print "window not found" while the package still runs). Screenshot first: if the result/mission popup is still up, finish the flow (`story_auto.py` with no args resumes a running stage); if the app is gone relaunch with `adb shell monkey -p com.bandainamcogames.dbzdokkanww -c android.intent.category.LAUNCHER 1`, Cancel "Link Your Data" (150,547), Close News (240,670).

## Z-Awaken flow (zawaken.py)
Character Growth > Awaken tab list -> tap character -> Z-Awaken (380,612). If not max level a popup offers To Training (328,395) -> Max Growth (272,600) auto-picks training items (sometimes an R partner: check) -> Begin (368,600) -> R/SR warning OK (328,540) -> skip level-up -> To Awaken (330,433) -> Z-Awaken (380,612) -> skip animation -> Hidden Potential OK (240,440) -> Skill Orb OK (240,457) -> Cancel 'To Training' (150,433) -> back to list.
- List order changes after each awaken (sorted by rarity): re-screenshot and locate the next character every time.
- After Z-Awaken a popup appears: "Skill Orb Slot Unlocked! Rarity has been raised to UR." with OK at (225,445). This popup is the visible proof of the rarity change; the card detail may still label its button "Z-Awaken", so read the popup and the card's rarity badge before assuming the next step.
- **Complete each Dokkan Awakening step before declaring progress done.** On the target card's Awaken screen, read the owned/required count for every regular medal and the Zeni cost. Tap a missing regular medal's icon to open its linked event; choose the requested difficulty, then verify the event, team, STA, friend leader, and optional items before Start. After the full result flow, reopen Awaken and reread the counts. If a regular medal is missing, farm that type instead of using the "Use EX Awakening Medals" shortcut; never consume EX medals. When all regular requirements for the current step are met, perform Dokkan Awakening, recheck the new rarity and next-step requirements, and repeat until the card itself visibly reaches the requested rarity (for example, LR). Result-screen reward icons do not prove inventory. A false result callback is not a failed clear: if `lead_farm.after_result()` returns False while the screenshot shows the event list with the stage counters complete, treat the round as complete, fix the classifier to accept the list as success, and log the false negative in TROUBLESHOOTING.md. Do not replay the clear.

## Z-Awaken coordinates by tab and partner safety

Coordinates are tab-dependent. On the Training tab the Z-Awaken button is (336,601), the max-level popup's To Training is (264,382), and the Training screen's Max Growth is (230,588) / Begin (355,588). `zawaken.py` still carries the Awaken-tab coordinates (380,612 / 328,395 / 272,600) and is stale for the Training layout; re-read the button from the screenshot before running it. Training Partners Auto (369,296) can select three partners (IDs such as 015/15, 016/16, 01/22); the selection list may show SSR/SSRL labels, and Filter:ON (353,563) / Rarity (354,586) did not open a filter when tapped (the tap closed the selection screen). Verify each selected partner is R/SR before Confirm (346,531) or Max Growth (230,588); if SSR/UR/LR is visible or the list cannot be restricted, stop and report rather than confirming rare fodder.

## Training a rare card: the Training Items-only route

- If the user forbids partner training for a rare card, do not use Max Growth or Auto of Training Partners: both auto-pick partners and can pull high-rarity cards. Use Auto of Training Items only (the Auto control on the Training Items row), then Begin.
- To clear partners, tap a partner card to open "Select Training Partners" and use its own Remove All/Confirm; the Back arrow (40,60) may not close that modal. In that screen ZeniReq (50,524) is the cost of the current selection: 0 means empty, a large value means a partner is still selected, so verify 0 before returning to Training.
- If Begin raises "You have selected at least one high-rarity character", Cancel and stop; do not retry the same selection. The warning means a partner slipped in even when the Training screen looked clean.
- Farm in batches: run the stage several times, read the reward from each result screen, then check the owned total once. Checking after every run adds taps and screen drift.

## Reading a card's Awaken screen (verified route)

The Awaken page is the only place that proves the target medal count. Route:
1. TEAM (137,696) -> Team Menu -> Character List (317,383).
2. On the Character List, tap the bottom-right "Released" text (342,588) to open the sort panel. It is a large panel, not a dialog; OK at (224,643) may not close it — close with (224,690) or tap outside. The list is then sorted by Level descending (120, 120, 100, 80, 80, 60...). For the Type filter, use the filter panel with the Type row at y549 (see Filter panels); its OK is (224,656) and Remove All (332,664).
3. Tap the target card's portrait centre, not its name. For LR Vegeta LV120/120 (Final Burst Cannon, 1/10, stats 9757/11339/7606) the card is near the top at ~(94,150); read type/LV/ID before tapping any fixed coordinate because the list is very large (counter 136/530, or 20/530 when filtered).
4. On the card details, tap "Growth" at (339,19) to open Character Growth.
5. On the Character Growth page, tap the "Awaken" tab at (205,265). Do not use the top-bar "Awaken" (73,16) / "Growth" (378,21) on the card details: tapping (73,16) leaves a blank screen. If it does, press back to the details and use the Growth-page Awaken tab.
6. On the Awaken page, read the regular medal count: "MedalsRequired" (61,222), "Owned" label (69,339), value at (75,359). The separate "Owned 100" (207,612) is EX Awakening Medals — never press "Use EX Awakening Medals" (168,595) or "DOKKAN AWAKEN" (346,596). Dragon Stones are not shown on this page; read the top bar at the Team Menu/Home (e.g. 570).

## Awaken list: UR filter and the trained switch

- TEAM (137,696) -> Character Growth (142,238) -> Awaken tab (208,55). The list bar shows `Filter:ON` (~354,586) and `Those Who Can Be Trained` (~270,600) side by side; an `SSR`-only list can be the Rarity filter, the trained switch, or both.
- Open the filter sheet with the Rarity chip (~353,587). Remove All (332,664) clears every filter; then set Rarity = UR (~315,477) and Type = AGL (~86,547), and OK (224,690). If the UR copy is still not listed, tap `Those Who Can Be Trained` (~270,600) to OFF and re-read the grid: ON hides the trained/UR copy and leaves only base Lv1 copies.
- Never tap a card by position alone. Read the badge (SSR/UR/LR), the LV, and the stats from the screenshot; the progressed copy shows post-training values (UR Dr. Wheelo = HP 5202 / ATK 7363 / DEF 4215) while the base copy shows LV1 and pre-training stats. Only the copy that matches the step may be Z-Awaken or Dokkan Awaken.
- On the card's Awaken page, the regular medal panel shows `Medals Required` (~61,221), the owned/required value (~75,359), and a separate `Owned 100` (~207,612) for EX medals. Tapping the missing medal opens `Select Event` and the event list; the event row (`Stage 2 Z-HARD`) opens a `Confirm Event` dialog that warns `Not enough of the required Awakening Medals` until the event is attempted. The header text `Confirm Event` (~180,236) is a label, not the tap target; find the real button from the screenshot before pressing it.
- On the event stage-start screen the bottom nav is at y695-700 and the Shop/Summon overlay covers y620+; a tap near the bottom lands on Summon instead of starting the stage. Identify the start control above that band from the screenshot.

## Filter panels
- Character List: "Released" (342,589) opens the sort/filter panel. Type row at y549: AGL (87,549), TEQ (157,549), INT (227,549), STR (293,549), PHY (362,548). Acquired checkbox at (320,197). OK (224,656); Remove All (332,664). A filtered list shows "Filter:ON" (~354,564) and the count (e.g. "48/530" at 221,590). The grid is 12 cards per screen; the bottom ~100 px is the shop/Summon overlay, so taps at y620+ open the shop, not rows. If the target is not on the first screen, narrow with the filter and read the count; do not guess page controls.
- Dokkan Awakenings: "Released" (342,589) opens its filter. Type row at y286: AGL (89,286), TEQ (158,286), INT (227,286), STR (294,286), PHY (363,285). Owned (221,372); Acquired (125,406); Unacquired (290,407); Pre-Awakening (81,569); OK (224,643); Remove All (332,651). A filter with no match empties the list — clear with Remove All then OK before reading cards.
- The first-clear Limit Stage result has an "Obtained Character & Support Memory" chip row with no individual tap targets; the bottom OK returns to the event list with "CLEARED!" and the stage counter. The card itself lives in the collection/Character List, not on the result screen.

## Dead ends:
- The "Dokkan Awakenings" page is not a complete roster; Vegeta is absent despite being owned. Filtering Type INT + Awakening Status still does not show him. Do not spend time there.
- Menu -> Items -> Awakening Medals lists 20 standard medals (Gregory, Bubbles, Dr. Gero, Mr. Popo, Master Roshi, Mutaito, Master Shen, Grandpa Gohan, Kami, Grand Elder Guru, Babidi, Bibidi, Korin, Kibito, South/West/East/North Kai, Supreme Kai, EX Shenron). None is named "Legend's Mark"; the target medal is a counter on the Awaken page, not an inventory item.

## Dokkan Awakenings page (characters/items eligible for Dokkan Awakening)
- Team Menu -> "Dokkan Awaken" (309,308) can open either this page or the selected character's details depending on the current selection; read the screen title ("Dokkan Awakenings" vs a card name) before acting.
- On the page, "Released" (342,588) opens a filter menu: Display Order (Released / Descending / Order) and Filter Select with Category (Select Category), Type (AGL/TEQ/INT/STR/Phy), Super Class (Extreme Class), Owned (X0/Acquired/Unacquired), Awakening (Extreme/Super Extreme/Z-Awakening/Awakening to LR), Awakening Status (Awakening/Pre-Awakening/Completed). OK (224,643), Remove All (332,651), Select All (76,650). A filter shows "Filter:ON" (353,564); a filter with no match empties the list, so clear with Remove All then OK before reading cards.
- Tapping a character's portrait centre (not the name) opens a "Z-Awakening - Required Medals" popup: character name, leader skill, and per-type counts in the form "owned/required" (e.g. 1214/50). Close with OK (224,472) or the X at (275,292). These counts belong to that character only; they do not prove the target card's inventory and are not a substitute for reading the target's Awaken screen.
- A card missing from the Character List is often findable here: clear filters (Remove All -> OK), then tap the target's portrait centre. The popup opens on the "Z-Awakening - Required Medals" panel by default, so read the panel title before counting, because a count on that panel is for Z-Awakening, not for the next Dokkan Awakening step. The popup shows that character's own requirement, not your whole roster.
- The page is not a complete roster: a character you own can be absent (verified with Vegeta). Absence does not mean "not owned". Find the card in TEAM -> Character List or ask the lead for the route. That list has no visible search field and is very large (counter 136/530); do not tap fixed coordinates through it expecting a specific card — read the card's type/LV/ID first.

## Finding a newly obtained card (Training tab, not Awaken)

- A quest character obtained from a limit stage often appears in TEAM > Character Growth > **Training** even when it is absent from the Awaken tab. Open Training (80,55) and scan the 9-card grid by name; Dr. Wheelo was at (245,170) there.
- The same name can appear at more than one grid position (base and awakened/training copies). Open each match and compare LV/stats before acting; the progressed copy shows the trained values (after Max Growth: HP 5202 / ATK 7363 / DEF 4215 for Dr. Wheelo) while the base copy still shows pre-training stats. Do not Z-Awaken or Dokkan Awaken the wrong copy.
- The Awaken tab is a horizontal page of 9 cards (3 columns x 3 rows at y about 170/267/341; the row at y about 455 is top-bar chrome, not a card). Pages move with a horizontal swipe (right edge to left edge goes to the next page) and can be empty. Sort is Display Order only: the panel's Order (347,65) cycles Ascending/Descending, and tapping the Acquired column header does not change the sort. A filter of Rarity=SSR + Type=AGL returned only 2 cards (Cyclopian Guard, Piccolo&Gohan), so a filtered Awaken list is not a roster check.
- On the Training screen, Training Partners Auto (369,296) can pick 3 partners (015/15, 016/16, 01/22). The selection list can show SSR/SSRL labels, but those labels may belong to the separate Super Attack Lv. Up tab; only a selected partner slot that is SSR/UR/LR disqualifies the run. Filter:ON (353,563) and Rarity (354,586) did not open a filter when tapped (the tap closed the selection screen). Before Confirm (346,531) or Max Growth (230,588), verify each selected partner is R/SR; if a selected slot is SSR/UR/LR or the list cannot be restricted, stop and report instead of confirming rare fodder.

## Beginner panel ("The Greatest Warrior")
Begin 1: Z-Awaken Krillin, Yamcha, Tien, Chiaotzu, Piccolo & Gohan (Kid); reward 9 SSR dupes each + 5 Dragon Stones. Board 2: Super Attack Lv10 for Goku + those five (feed the dupes). Boards continue to 6 then GOAL.

## Relaunch handshake and Awaken grid

After a force-stop/relaunch the app runs an onboarding sequence: Caution -> "LET'S KEEP OUR PROMISES" -> TAPTOSTART (~144,325) -> News/special-offer modal -> bottom Close (208,658) -> Home. The modal overlays the bottom nav, and a tap while it is up lands on the news list behind it, so "taps do nothing" usually means an open modal, not dead input. Read the screen title before tapping; close the modal only with its visible Close/OK, and back out of any news item before returning to Home. After relaunch the game can also show news popups named "Explosive Heat!" or "Select Characters Dokkan Festival!"; close them with (208,658) before navigating, because a tap on a popup can open a news item or drop you to Home.

The Awaken list is a page of 9 cards (3 columns x 3 rows) at y about 170/267/341. The row at y about 455 is top-bar chrome (Team Menu, Link Skill, account counter), not a card: scanning it looks like failed card taps and opens Team Menu or Profile. Stop after the third row.

Scroll or Awaken changes the page and the order, so re-screenshot and locate the card by name: the card name sits in the detail screen's top strip (y about 45-95). A detail OK/close at (224,472) returns to the list, but if the tap lands on another card's portrait you are still in a detail screen, so confirm the name before pressing OK. "No characters can be displayed" means an active filter emptied the list, not that the card is missing: clear with Remove All -> OK, then rescan.

Sort/filter panel OK sits near the bottom edge (224,657) and Remove All is (332,665); tapping a little higher on OK can do nothing, so use the lower pair. These coordinates are verified for the current build; re-read them after any update or relaunch.
