---
name: wsa-android-game-bot
description: Use when playing an Android game on WSA. Drive via adb.
---

# Android game automation on WSA (WSA-Next) via adb

For requests like "play this game for me", "clear these missions", "build a bot" for a game running in Windows Subsystem for Android (WSA-Next). Game-specific maps live in `references/`.

## Procedure
1. **Find the game window** with computer-use `list_windows` (app `WsaClient.exe`, title = game name). Follow the active environment's GUI-control rules: where computer-use is required, use its window-scoped clicks and scrolls rather than ADB input or autoplay scripts. Observe the game after each uncertain action; a delivered click does not prove the game accepted it. In shared sessions coordinate a single game controller before taking input.
2. **If ADB input is permitted by the active environment, enable adb (localhost only):** `"C:\Program Files\WSA-Next\WSA-Next.exe" developer-mode on`, then `adb connect 127.0.0.1:58526`. Never launch `WsaSettings.exe` directly from the install folder: it pops a VCRUNTIME140_APP.dll error dialog on the user's screen.
   - No adb on PATH: download platform-tools zip from dl.google.com into the project `tools/platform-tools/` (gitignore it).
3. **Map the game window inside Android:** `adb shell dumpsys window windows` gives `frame=[Rect(x1, y1 - x2, y2)]` and `displayId` for the package. WSA renders apps on logical display 2 (1920x1080). Screencap that display with `screencap -p -d <HWC id>` (`dumpsys SurfaceFlinger --display-id` lists ids; the large-PNG one is the real one; plain `screencap` returns a tiny blank image) and crop to the frame.
4. **Tap/swipe in game-local coords:** `input -d <displayId> tap X+x1 Y+y1`; `input -d <id> swipe ...` for scrolling lists. Re-read the frame each call (window can move).
5. **Write a tiny helper module** (`dk.py`-style: `shot()`, `tap()`, `swipe()`) in the shared project folder, then loop: act -> wait 2-4 s -> screenshot -> look (vision) -> next. Batch known sequences into one script call; inspect only at decision points.
6. **Automate loops with cheap state detection:** pixel probes and small template crops can classify simple screens. Calibrate from saved screenshots, then test positive and negative examples across expected layout variants (for example, compact and multi-row reward dialogs); one fixed crop can miss a valid screen when its layout shifts. Do not let a classifier trigger taps until it distinguishes the target from confusing screens across those variants.
7. **Verify outcome on screen:** defeat of a boss and the battle-results screen do not necessarily clear the stage. Advance to the goal, finish the stage-results screens, then check the mission counter or CLEARED state and verify any reward was claimed. Report a partially completed run as partial if the final state has not been observed.

## Safety rules (always)
- Never Summon/gacha, buy, spend premium currency, or sell characters without explicit user approval for that specific action; an in-game objective or generic "continue" is not approval. Do not treat the soft-currency/item exception as permission to purchase: use ordinary consumables only when the requested task plainly calls for them, verify the selected item and amount, and report the amount used.
- Before any step that consumes characters (training partners), screenshot and check what was auto-selected; only low-rarity fodder is acceptable.
- Do not treat button colour or two sampled pixels as proof of a safe Close/OK action; visually identify the dialog and its effect before confirming, because purchase or summon prompts can resemble ordinary popups.
- When a loop is outside a known in-game state, do not assume a centre tap is safe; stop and identify the screen before acting, because confirmations can occupy the centre.
- Stop an autoplay loop after N consecutive unknown screens instead of tapping forever.

## Reporting
- Report in the user's language (Thai here): table of what was cleared, resources spent, what was not touched, next board/step offered but not done.
- Commit helper scripts only when the user explicitly authorizes a commit; never commit screenshots showing account information.

## References
- `references/dokkan-battle.md` — Dragon Ball Z Dokkan Battle UI coordinates, stage/battle autoplay, Z-Awaken + mission flows.
