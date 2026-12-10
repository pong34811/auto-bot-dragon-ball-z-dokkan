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
- Result screens: use (240,400) only after visually confirming a known result screen whose continue control is there. Never use a centre tap as a generic skip for an unknown screen; stop and inspect rather than tapping through possible confirmation, purchase, or Summon dialogs.
- Stage select: difficulty rows at y 168/298/430/562; red Start! at (385,688) — campaign.py Start detection is still unreliable, verify by screenshot.

## Z-Awaken flow (zawaken.py)
Character Growth > Awaken tab list -> tap character -> Z-Awaken (380,612). If not max level a popup offers To Training (328,395) -> Max Growth (272,600) auto-picks training items (sometimes an R partner: check) -> Begin (368,600) -> R/SR warning OK (328,540) -> skip level-up -> To Awaken (330,433) -> Z-Awaken (380,612) -> skip animation -> Hidden Potential OK (240,440) -> Skill Orb OK (240,457) -> Cancel 'To Training' (150,433) -> back to list.
- List order changes after each awaken (sorted by rarity): re-screenshot and locate the next character every time.
- Check medals owned vs required and zeni on the Awaken screen first.

## Beginner panel ("The Greatest Warrior")
Board 1: Z-Awaken Krillin, Yamcha, Tien, Chiaotzu, Piccolo & Gohan (Kid); reward 9 SSR dupes each + 5 Dragon Stones. Board 2: Super Attack Lv10 for Goku + those five (feed the dupes). Boards continue to 6 then GOAL.
