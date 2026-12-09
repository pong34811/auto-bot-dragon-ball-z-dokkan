---
name: dokkan-beginner-quests
description: Clear Dokkan Beginner-board missions safely on WSA.
version: 0.1.0
author: Warit (pong34811), Hermes Agent
license: MIT
platforms: [windows]
metadata:
  hermes:
    tags: [Dokkan, WSA, Android, Game Automation]
    related_skills: []
---

# Dokkan Beginner Quests Skill

Operate Dragon Ball Z Dokkan Battle on WSA-Next through local adb. Use screenshots to confirm every irreversible selection. Do not claim a mission is done until the in-game board shows its clear mark or reward is visibly accepted.

## When to Use

- The user asks to clear Dokkan Beginner-board missions on WSA-Next.
- Do not use for gacha, shop purchases, selling units, or spending Dragon Stones without the user's explicit instruction.

## Prerequisites

- Windows with WSA-Next and Dokkan open.
- Android SDK Platform-Tools in `tools/platform-tools/` and Python 3.13 with Pillow.
- Enable localhost adb with `"C:\Program Files\WSA-Next\WSA-Next.exe" developer-mode on`, then connect `tools/platform-tools/adb.exe connect 127.0.0.1:58526`.
- Never launch `WsaSettings.exe` directly from its install directory; that produces a missing `VCRUNTIME140_APP.dll` dialog.

## Quick Reference

Run from `tools/`:

```text
py -3.13 dk.py shot
py -3.13 auto.py 200 3
py -3.13 zawaken.py step1 X Y
py -3.13 zawaken.py step2
py -3.13 sa_up.py pick X Y
py -3.13 sa_up.py feed X Y
py -3.13 sa_up.py go
py -3.13 hipo_routes.py 1 2 3 4
py -3.13 hipo_activate.py X Y [X Y ...]
py -3.13 dokkan_awaken.py X Y
```

## Procedure

1. **Inspect the current board.** Capture with `dk.py shot`; read the Beginner board title, each task, progress, and reward state. Never infer board number from memory alone.
2. **Match the task to its game flow.** Board 1 used Z-Awaken for Krillin, Yamcha, Tien, Chiaotzu, and Piccolo & Gohan (Kid). Board 2 asks for Super ATK Lv10 on Goku and those five. Later boards cover Hidden Potential route unlocks/activation and Dokkan Awaken steps. Read the live task text because board missions and character list positions can vary.
3. **Train / awaken one unit at a time.** Re-capture the character list after every unit because sorting changes. Before training, inspect the chosen partners; use training items or low-rarity fodder only. Never consume a unique or high-rarity unit without checking with the user.
4. **For Super ATK, verify partner identity and chance.** Use only matching-card dupes for the guaranteed same-character increase. For any non-identical partner, confirm the displayed success chance and resulting level before beginning; stop if the selection is unclear. Target only the live mission's requested level.
5. **For Hidden Potential routes, select a matching duplicate.** Check the character and the route picker before unlocking. Confirm the route lock changes state after each operation; do not blindly repeat map taps. Activate nodes only when the board requires it and inspect the displayed orb costs before confirming.
6. **For Dokkan Awaken, inspect medal inventory and Zeni first.** If max level is required, train with items; inspect auto-selected partners before Begin. Confirm the awaken dialog and skip animations only through visible safe areas.
7. **Claim board rewards.** Use Accept All only on the mission board after reviewing which completed rewards are being claimed. Handle any follow-up reward dialogs and return to the board.
8. **Verify completion.** Re-open the same Beginner board and confirm each relevant task has its clear mark and the board reward is accepted. Report partial completion and resources if any task remains.

## Pitfalls

- The `campaign.py` stage-start detection is unreliable; inspect the screen and do not treat it as a fully autonomous campaign runner.
- The character grid reorders after awakenings or potential operations; re-identify the unit from a fresh screenshot before tapping.
- Hidden Potential roadblock nodes can pulse and move near map edges. Use the current screen, not fixed coordinates, and verify each result.
- Some missions may show a near-complete percentage (for example, 97%) rather than completion. Read the board status; do not equate that with a cleared mission.
- Result, tutorial, and purchase prompts can resemble one another. Cancel shop/purchase pages; never spend premium currency without explicit approval.
- Capture screenshots locally for inspection, but do not commit account screenshots or debug logs to the repository.

## Verification

- Re-open the Beginner board and inspect the completion mark for every requested task.
- Confirm reward acceptance by checking that the claim button/state changes.
- Record only resources visibly checked; if not counted, say so rather than estimating.
- Run `python -m py_compile` against any changed Python helper; keep screenshots and logs out of Git.
