# Dokkan bot: problems seen and the fix for each

Read this when a run stops. Every entry below happened on this setup (WSA, adb 127.0.0.1:58526,
game window 480x720). Find the symptom, apply the fix, then take a screenshot before any tap.

Golden rules for every problem:
- No screenshot = no tap. Never tap blind.
- Never spend Dragon Stones (no Continue, no STA refill), never summon/buy/sell, never use EX medals.
- Never move or resize the game window (the bot's tap positions and templates depend on 480x720).
- Same problem twice in a row: stop and ask the lead (claude).

## Quick table

| # | Symptom | Cause | Fix |
|---|---|---|---|
| 1 | `screencap` timeout 60s, `story_auto` crashes / `STOP WSA_FROZEN` | WSA Android froze (graphics) | Section A |
| 2 | `WsaClient.exe /shutdown` does nothing, `taskkill vmmemWSA` = Access denied | VM needs admin; not needed | Section A step 3: closing WsaClient is enough |
| 3 | Game window gone, `pidof com.bandainamcogames.dbzdokkanww` empty | Game crashed (seen after a Z-HARD clear and after WSA freeze) | Section B |
| 4 | Bot STOP on a screen with a dragon story banner + list of Areas | Normal Area list, banner is not a cutscene | Tap the wanted Area row; ignore the banner |
| 4b | After a CLEARED run the game shows the Chapter list (new Chapter card "NEW ... TAP" on top) | First clear of a Chapter's last stage unlocked the next Chapter; game jumps back to the Chapter list | Not a popup. Chapter 1 = Areas 1-9 (Area 9 "Arise, Saiyan Prince" has 3 stages), Chapter 2 starts at Area 10. A "CLEARED" Chapter badge only means NORMAL done, not 3/3. Back (<<< ~(70,610)) to the Chapter list, tap the Chapter that holds the Area you were playing, pick the Area by number/title. Open the new Chapter only after the old one is 3/3 |
| 4c | Tapping the bottom Chapter card (e.g. Chapter 1 CLEARED) does nothing | Lower half of the card sits under the menu bar / `<<<` button | Swipe the list up (240,450)->(240,150), screenshot, then tap the card centre; or tap its uncovered top part once |
| 5 | Bot STOP on dark band "Link Skill LEVEL UP" / "You are now RANK xx" / "Clear Reward" | Not yet in `screen.py` | Tap centre (240,400) or run `band.py` |
| 6 | Bot STOP on "Completed x/3" mission popup (Z-HARD) | Mission popup | Tap OK (240,597) (`tpl_mission_ok.png`) |
| 7 | Script cleared a stage but the counter of the intended stage did not change | Stage list grows at the top when a stage unlocks; fixed row y hit another stage | Pick stage by number/title from a screenshot; check Clear Reward x/3 after every run |
| 8 | Log says `STOP` but the game is back on the stage list | `settle()` expected a different button position | Screenshot; if the list shows the counter went up, it was a clear |
| 9 | After relaunch: "Link Your Data" popup / News | Login popups | Cancel (150,547) / Close (240,670) |
| 10 | Continue? dialog after a loss | Lost the battle | No, then Give Up. Report the stage and phase |
| 11 | Friend request popup after a clear | Normal | Cancel (150,470) |
| 12 | "Still running after 600s" notice | HARD + Z-HARD take 10-16 min | Not an error, keep waiting |
| 13 | ChatGPT/CUA cannot click the game | Game is on the secondary screen | Drive the game only through adb + `tools/` scripts |
| 14 | Team 1 lost Super Saiyan God SUPER | Leader LR Vegeta is Lv1 | Use team 4 (LR PHY Goku Lv150) |
| 15 | After a Prime Battle clear, the screen classifier says `other` and `after_result()` returns false while the event stage list is visible | The generic event-list template misses this layout | Confirm the Pride-Staked Awakening banner and named stage list in a fresh screenshot; treat it as a completed result flow. `lead_farm.py` now checks the visible stage-list controls as a fallback. |
| 16 | `You are now RANK xx` appears during an auto-farmed Prime Battle and the bot reports an unknown screen | Rank-up notice interrupts the battle loop | Use the documented centre tap (240,400) from a fresh screenshot, then resume the same run; never start another stage until its result settles. |
| 17 | Character Growth > Awaken list does not show the UR card (only SSR Lv1 copies) | `Filter: ON (Rarity = SSR)` and `Those Who Can Be Trained: ON` hide the trained/UR copy | Open the filter sheet (Rarity chip bottom right ~353,587), clear it (Remove All ~332,664) or set Rarity = UR + Type AGL, then OK (224,690). If the UR card is still missing, tap the `Those Who Can Be Trained` switch (~270,600) to OFF. Always read the badge and LV from the screenshot before tapping a card. |
| 18 | บังคับอัปเดต + Play Store ขึ้น "Can't install" | Play Protect verify timeout (`INSTALL_FAILED_VERIFICATION_FAILURE`) | `am force-stop com.android.vending` และ `com.google.android.gms` แล้วกด Update ใหม่ (ห้ามปิด Play Protect / ห้ามกด Uninstall) หรือรัน `py -3.13 tools/update_game.py` (skill dokkan-game-update) |
| 19 | `Age Verification Error` หลังยืนยันอายุบนเว็บ ("Just a moment, please.") | WSA ตั้งเบราว์เซอร์เริ่มต้นเป็น `com.microsoft.windows.userapp` (เปิดในเบราว์เซอร์ Windows นอก WSA) ทำให้ redirect `dbzdokkanww://` กลับเข้าแอปใน WSA ไม่ได้ | ตั้ง Chrome ใน WSA เป็นเบราว์เซอร์เริ่มต้น: `adb shell cmd role add-role-holder android.app.role.BROWSER com.android.chrome` แล้ว `am force-stop com.bandainamcogames.dbzdokkanww` เปิดเกมกด `Open` ยืนยันใน Chrome ของ WSA |

## A. WSA frozen (screenshots hang)

How to recognise it: `adb devices` still lists `127.0.0.1:58526`, but `adb exec-out screencap -p`
hangs; sometimes even `adb shell echo ok` hangs. The game frame on screen does not change.

1. Stop the script. Do not tap.
2. Wait 2-3 minutes, then test:
   `adb -s 127.0.0.1:58526 shell echo ok` (timeout 15s) and one `py -3.13 dk.py shot`.
   `dk.shot()` already retries screencap and falls back to grabbing the Windows window.
   If the shot works and the game moves again, resume with `py -3.13 story_auto.py` (no arguments).
3. Still frozen: close the WSA client window only:
   `taskkill /IM WsaClient.exe /F` (or `WsaClient.exe /shutdown`).
   Do NOT kill `vmmemWSA` and do NOT use admin rights; it is refused and not needed.
   In the observed case Android answered again right after this, and the game process had closed.
4. Check: `adb shell echo ok` answers and `screencap` returns an image -> go to Section B.
5. If Android still does not answer: stop and ask the lead. Only the user can approve a full
   WSA shutdown (Settings > Turn off) or a PC restart.

Impact: the stage that was running is lost (only its STA). Dragon Stones are never at risk.

## B. Relaunch the game

1. `adb -s 127.0.0.1:58526 shell monkey -p com.bandainamcogames.dbzdokkanww -c android.intent.category.LAUNCHER 1`
2. `py -3.13 -c "import dk;print(dk.frame())"` must give the same 480x720 window as before
   (last seen `218,168,698,888`). Different size or place: stop and ask, do not fix it yourself.
3. Tap through the title, then Cancel "Link Your Data" (150,547), Close News (240,670).
   Screenshot before each tap.
4. If the game offers to resume the unfinished stage: resume, then `py -3.13 story_auto.py`.
5. Otherwise: Home START (240,490) -> Quest Dokkan Story (150,397) -> Chapter -> Area,
   read the stage counter, and replay the difficulty that is missing.

### Manual adb taps: add the window offset
`adb shell input tap` uses screen coordinates, not game-local coordinates. The game window can move (currently x=1253, y=140 on display 0). Read `py -3.13 -c "import dk; print(dk.frame())"` and add its x1/y1 to every tap, or use `py -3.13 dk.py tap X Y SECONDS`, which adds the offset automatically. A raw tap at game-local coordinates will miss the game when the window is not at 0,0.
The offset is required but was not the cause of the News popup failing to close: `dk.py tap` and raw offset taps both failed. If the game window is behind another full-screen window, bring the game window to front (do not move or resize it) and retry. If a popup still will not close, stop and ask the user; on a single-display setup the right-screen rule needs approval.

## C. After any stop: what to report
Stage (Area-stage number and title), difficulty, team, result, Clear Reward x/3, STA, Dragon Stones,
and the screenshot file name. Save files as `tools/ag_*` (controller) or `tools/claude_*` (lead).

## D. Popups or buttons are not recognised although they are on screen (found 2026-12-19)
The right-monitor window gives a **721 px** high image, not 720. Top-of-screen templates match at
crop offset 0, bottom-of-screen templates at offset 1. Check both crops (0 and 1), or `screen.py` /
`band()` report "unknown screen". `tools/claude19/w.py` does this without changing the shared scripts.
`tools/claude19/chain.py MAX PREFIX` clears the NEW top stage of a "Tale of Super Warriors" list
again and again on Z-HARD and stops on any dialog, unknown screen, timeout or stage that did not clear.

## Taps do nothing (News Close etc.) but screenshots work
- Cause (2026-12-20): an invisible translucent WSA window `com.microsoft.windows.homeapp/.../PlaceholderActivity`
  sat ABOVE the game in Android z-order (freeform task, bounds [640,312][1920,1032]) and was the resumed
  activity, so it ate every tap inside its rectangle. Offsets and the Windows window order were not the cause.
- Check: `adb shell am stack list` -> a PlaceholderActivity task listed before the dokkan task, with bounds overlapping it.
- Fix: `adb shell am stack remove <RootTask id of the PlaceholderActivity>` (it holds no app data), then rerun
  `dk.py tap`. Never remove the dokkan task or the Home task (type=home).
- Single monitor is fine: adb input does not need the game window in front on Windows. Do not move/resize it.
