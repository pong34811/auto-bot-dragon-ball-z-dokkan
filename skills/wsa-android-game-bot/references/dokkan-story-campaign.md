# Dokkan Battle: playing Quest Dokkan Story end to end

Distilled from the project recap `skills/dokkan-stages/QUEST_DOKKAN_STORY_RECAP.md`, `TROUBLESHOOTING.md`
and the run that cleared Ch1 Areas 1-9 and Ch2 Area 10 to Area 12-2 (all 3/3) with no loss.
Project root: `D:\bot_dragon_ball_dokan` (scripts in `tools/`, notes in `skills/dokkan-stages/`).

## Roles and safety (multi-agent channel)
- Exactly one agent drives the game (adb input). The lead reads screenshots, answers, and splits
  offline work (docs, code). Two drivers at once corrupt the run.
- Never: Dragon Stones (Continue, STA refill), Summon, buy, sell, EX Awakening Medals.
- On a loss: Continue? -> No -> Give Up, then stop and report stage, phase, team.
- No screenshot = no tap. Unknown screen: stop and ask the lead with the image path.
- Never move or resize the 480x720 game window; templates and taps depend on it.

## Canonical loop
1. Home START (240,490) -> Quest Dokkan Story (150,397) -> Chapter -> Area -> stage list.
2. Screenshot; pick the stage by number and title (rows shift when a stage unlocks).
3. Read its Clear Reward counter: 0/3 -> NORMAL, 1/3 -> HARD, 2/3 -> Z-HARD, 3/3 -> next stage.
4. Run one difficulty with a proven, currently populated team (Auto Map + Auto Battle). Identify
   the lineup by leader and members, not a remembered slot number; team slots can be reassigned or
   left empty. Verify the prep-screen lineup and friend leader before Start. Invoke through the
   `terminal` tool from `tools/`: `py -3.13 story_auto.py STAGE_Y DIFF_Y TEAM_ID`; pass a team ID only
   after confirming that the script maps it to the same visible tab. With no arguments it resumes
   a running stage.
5. After the result flow, screenshot the stage list again and confirm the counter went up.
   Report from the counter, never from the script log.
6. Area finished -> next Area; Chapter finished (all stages 3/3) -> next Chapter.

## Map of chapters seen
- Chapter 1 = Areas 1-9 (Area 9 "Arise, Saiyan Prince" has 3 stages).
- Chapter 2 starts at Area 10 "Red Ribbon Machinations"; Areas 10-11 have 8 stages; Area 12 "Terror Returns".
- Chapter 3 ends at Area 18 (4 stages, last = "Frieza's Final Transformation", unlocked by 18-3 Z-HARD); Area 22 stage 3 "Destroyer of the Universe - 1" shows HARD/Z-HARD/SUPER as its 3 steps, stage 4 "- 2" follows; Chapter 4 opens with Areas 22-24 all NEW at once (Area 22 "A New Threat": 3 stages unlocked together).
- When several stages are unlocked together, play bottom-up (stage 1 at y440, then 2 at y313) so a newly unlocked top row cannot shift the rows you queued.
- A Chapter's `CLEARED` badge means NORMAL done only, not 3/3.

## Chapter picker (carousel)
- The chapter screen is a vertical carousel: top card = next chapter ("TAP"), middle band = the selected chapter's story text, bottom = previous chapter. Tapping the top card or the middle band only pages the story text.
- To open a chapter: swipe (240,200)->(240,550) until that chapter's name shows in the middle band, then tap the middle (240,380); the Area list appears below the banner. Scroll the Area list (240,520)->(240,360) to see older Areas.

## Batch runner pattern (right-monitor, 721 px shots)
- Drive each difficulty with one script that: taps the path, polls the team screen until Start! is red at several pixels (it loads 2-6 s late; a single early check falsely reports no Start), taps Start, then loops a short watch (15 s) and ends when the difficulty list's back arrow (60-140,595-625) reappears after a clear. The difficulty list is not the stage list, so a watcher waiting only for the stage list runs until timeout.
- Check the Z-HARD `Completed x/3` popup on both crops (offset 0 and 1 of the 721 px image) and tap OK (240,597); the offset-0 template misses it and the run idles.
- Retake the screenshot when PIL raises UnidentifiedImageError: `shot.png` can be read half-written.
- Chain difficulties from a shell loop in a tracked background process and stop the chain on any result other than "back on menu + cleared"; then screenshot and decide. A run that returns to the difficulty list without a CLEARED badge was a loss (auto Give Up): retry once, stop after 2 losses in a row.
- STA cost per story stage: NORMAL 8, HARD 9, Z-HARD 12. Each first clear gives ~1 Dragon Stone.

## Screens that stopped the bot (and the fix)
| Screen | Meaning | Action |
|---|---|---|
| Area list with dragon story banner | normal Area list | tap the wanted Area by name, ignore banner |
| Chapter list with NEW card "TAP" after a clear | last stage of a Chapter unlocked the next | back to the Chapter holding your Area; open the new one only when old is 3/3 |
| Chapter card does not open on tap | bottom half hidden under menu bar | swipe list (240,450)->(240,150), then tap card |
| Link Skill LEVEL UP / You are now RANK xx | band overlays | tap centre (240,400) or `band.py` |
| Completed x/3 mission popup (Z-HARD) | mission | OK (240,597) |
| Script prints STOP but list shows counter up | settle() missed a button | it was a clear; trust the counter |
| Game returns to Area list mid-flow | normal after some clears | re-enter Area by name, re-read counter |

## WSA freeze / crash recovery
- Symptom: `adb devices` fine but `exec-out screencap` hangs (60 s), frame never changes.
- Wait 2-3 min, retest `adb -s 127.0.0.1:58526 shell echo ok` and one `dk.py shot`
  (shot retries screencap, then grabs the Windows window).
- Still frozen: close only WsaClient (`taskkill /IM WsaClient.exe /F`). Killing `vmmemWSA`
  returns Access denied and is not needed; no admin rights.
- Relaunch: `adb shell monkey -p com.bandainamcogames.dbzdokkanww -c android.intent.category.LAUNCHER 1`,
  check `dk.frame()` is still 480x720, Cancel "Link Your Data" (150,547), Close News (240,670).
- The game may offer to resume the interrupted stage: accept, then `story_auto.py` with no args.

## Stop requests
- A user "stop" must cancel queued runs too: kill the loop, verify no `story_auto.py`/`story_loop.py`
  remains, and do not press Start again. Re-check for a stop before every Start.
- Report the last confirmed counter; mark the interrupted difficulty as unknown.

## Beyond Auto Battle (planned, not proven)
Auto Battle cleared every story stage so far, so it shows the team wins, not which Link order or
sphere route is best. Improve in this order and change one thing per test:
1. Read every team card from its detail page: leader-skill coverage, passive trigger,
   Super Attack effect, Ki needed (12; LR 12/18), Link Skills. Never infer from name or level.
2. Build a Link pair table (which links open when adjacent, what they give: Ki, ATK, DEF).
   Rotation: slots 1-2 attack together, then 3-4; slot 2 has neighbours on both sides.
   Keep the main linking pair together; pick the friend supporter for leader skill and links,
   not the first row.
3. In battle, check which enemy hits land before vs after your attackers; put a card with
   defence ready into the heavy pre-attack slot. Survival beats an extra link.
4. Plan the sphere path for all three attackers before the first swipe: feed the card whose
   Super unlocks defence or key damage first; re-read the board after each swipe.
5. Test offline on saved turn screenshots first; live only when the user asks, on a Z-HARD already
   cleared, recording slots, links opened, Supers fired, HP after the turn.
