---
name: dokkan-game-update
description: Use when Dokkan forces an app update or Play Store says "Can't install". Update safely via Play Store on WSA.
version: 0.1.0
author: Warit (pong34811), Claude
license: MIT
platforms: [windows]
metadata:
  hermes:
    tags: [Dokkan, WSA, Android, Play Store, Update]
    related_skills:
      - dokkan-stages
      - wsa-android-game-bot
---

# Dokkan game update (WSA)

Use when the game shows **"An app update is available. The latest version will be downloaded from the App Store."**, or Play Store shows **"Can't install DRAGON BALL Z DOKKAN BATTLE"**.

## Rules
- Only the game controller (antigravity) runs this; other members only read results.
- Never tap **Uninstall** (it can wipe local game data). Never turn off Play Protect or change `package_verifier_*` settings.
- Updating is free; no Dragon Stones, purchases, or sign-in are involved. If Play Store asks for payment or a Google sign-in, stop and ask the lead.

## Steps
1. Check: `py -3.13 tools/update_game.py --check` prints the installed version and `update_offered=True/False`.
2. Update: `py -3.13 tools/update_game.py`
   - Opens the game's Play Store page, finds the **Update** button from the UI dump (not fixed coordinates), taps it, and watches Play Store logs for the result.
   - If install fails (`INSTALL_FAILED_VERIFICATION_FAILURE`, status 6002 = Play Protect verify timeout), it force-stops Play Store (`com.android.vending`) and Play Services (`com.google.android.gms`) and retries once.
   - On success it relaunches the game.
   - Exit code: 0 = updated or already up to date, 1 = failed after retry, 2 = Play Store screen unreadable (take a screenshot, check for WSA freeze per TROUBLESHOOTING Section A).
3. After the update, the game may download extra data on the title screen; tapping OK/Download for that free data is fine.
4. Confirm the version: `adb shell dumpsys package com.bandainamcogames.dbzdokkanww | grep versionName`.

## Known screens after an update
| Screen | Meaning | Action |
|---|---|---|
| "Can't install ..." in Play Store | Play Protect verify timed out | Script retries after force-stop; if it still fails, report to lead |
| `screencap` times out | WSA graphics froze | TROUBLESHOOTING Section A (close only WsaClient) |
| **Age Restriction** popup with Cancel / Open | Account owner must verify age on Bandai's website | Human step: ask the user to tap Open and verify. Bots never fill in birth date or personal data. Cancel just loops back to the title |

## History
- 2026-12-15: v6.7.0 -> v6.7.5. First 2 Play Store attempts failed with status 6002; force-stopping Play Store + Play Services then Update worked. Next screen was Age Restriction (user step).
