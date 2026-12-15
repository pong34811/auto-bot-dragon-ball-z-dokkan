---
name: dokkan-beginner-quests
description: Clear Dokkan Beginner-board missions safely on WSA.
version: 0.3.0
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
- Never make a Summon (including Friend Summon), buy with any currency (including Trade Points), sell a character, or spend Dragon Stones without the user's explicit approval for that specific action. A general "continue" or an in-game mission is not approval.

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
py -3.13 hipo_all.py X Y [X Y ...]
py -3.13 hipo_activate.py X Y [X Y ...]
py -3.13 dokkan_awaken.py X Y
py -3.13 campaign.py 3        # WIP: Start button detection unreliable
py -3.13 play_stage.py 168|300            # from a difficulty screen: Normal | Z-Hard row, team 1
py -3.13 story_run.py N                   # from a saga stage list: clear the N newest (NEW) stages
py -3.13 saga_stages.py TOP 300 N [N ...] # replay chosen stage numbers on Z-Hard
```

## GOAL board (after board 6)

- Read each tile's detail first: the story missions say **Z-HARD**; Normal clears do not count. "Attempt" only opens the saga list, so pick the stage with `saga_stages.py` (verify `stage_N.png` shows the right title).
- Unlock stages on Normal first (`story_run.py`), then run the Z-Hard numbers; set `TOP` to the highest stage currently in that saga's list.
- “Wish upon the Dragon Balls”: tap each grey ball on Shenron to inspect its Quest; a Normal run of that stage picks it up. After collecting 7, stop before the wish and ask for explicit user approval. Only after approval choose the requested wish (the recorded choice was “I want help in battle!”).

## Procedure

1. **Inspect the current board.** Capture with `dk.py shot`; read the Beginner board title, each task, progress, and reward state. Never infer board number from memory alone.
2. **Match the task to its game flow.** Board 1 used Z-Awaken for Krillin, Yamcha, Tien, Chiaotzu, and Piccolo & Gohan (Kid). Board 2 asks for Super ATK Lv10 on Goku and those five. Later boards cover Hidden Potential route unlocks/activation and Dokkan Awaken steps. Read the live task text because board missions and character list positions can vary.
3. **Train / awaken one unit at a time.** Re-capture the character list after every unit because sorting changes. Before training, inspect the chosen partners; use training items or low-rarity fodder only. Never consume a unique or high-rarity unit without checking with the user.
4. **For Super ATK, verify partner identity and chance.** Use only matching-card dupes for the guaranteed same-character increase. For any non-identical partner, confirm the displayed success chance and resulting level before beginning; stop if the selection is unclear. Target only the live mission's requested level.
5. **For Hidden Potential routes, select a matching duplicate.** Check the character and the route picker before unlocking. Confirm the route lock changes state after each operation; do not blindly repeat map taps. Activate nodes only when the board requires it and inspect the displayed orb costs before confirming.
6. **For Dokkan Awaken, inspect medal inventory and Zeni first.** If max level is required, train with items; inspect auto-selected partners before Begin. Confirm the awaken dialog and skip animations only through visible safe areas.
7. **Check the board after each event.** A battle-clear or reward popup proves the fight ended, not that the panel mission advanced. Return to the Beginner board and inspect the exact counter or clear mark before continuing.
8. **Claim board rewards.** Use Accept All only on the mission board after reviewing which completed rewards are being claimed. Handle any follow-up reward dialogs and return to the board.
9. **Verify completion.** Re-open the same Beginner board and confirm each relevant task has its clear mark and the board reward is accepted. Report partial completion and resources if any task remains.

## Boards 5-6 and later (what was learned)

- **Board 5 (Dokkan Awaken to LR):** train the unit to max with items, Dokkan Awaken, then Extreme Z-Awaken (EZA): train to the EZA level cap (for LR Goku: Lv150), run all 3 EZA steps and claim the mission reward. `dokkan_awaken.py` covers the Dokkan Awaken; the EZA steps are still manual taps.
- **Board 6:** its missions include actions that are normally forbidden: selling a character, spending Baba's Shop points and a Friend Summon. Do them only when the board task demands it and the user has approved; a Friend Summon costs friend points, not Dragon Stones, but still ask first.
- **Mission stages (for example Stage 4-1):** build the requested team first (for example 6 Saiyan Saga characters on Team 2), then run `auto.py`, clear the stage, and claim the board mission afterwards.
- **Hidden Potential order:** unlock all 4 routes with dupes (`hipo_routes.py` / `hipo_all.py`), then Activate All (`hipo_activate.py`). Read `hipo_cfm_*.png` (orb cost confirmation) before pressing OK.
- **Helper scripts assume a specific screen is already open.** They are blind tap sequences, not state machines: open the right menu and capture a screenshot first. If a tap lands on the wrong screen, stop and restart from a fresh screenshot.

## Pitfalls

- **Replay loop (fixed):** on the stage-clear screen the old centre tap (x=240) landed next to "Attempt Again", so stages replayed or nothing happened. `auto.py` now detects that screen and taps OK at (328, 677), then stops.
- **Android sleeps inside WSA:** screenshots turn black and taps are ignored. `dk.py` wakes it (`keyevent 224`, `svc power stayon true`); if a run stalls, check `dumpsys power` for `mWakefulness`.
- **Fork false positives:** light-blue map paths look like fork arrows. `auto.py` now plays a card whenever the orange movement cards are visible and only looks for forks without them.
- **Unknown screens:** on menus (rank/STA bar visible) `auto.py` only taps the title bar; overlays such as Battle Results need a tap inside the panel. Two-button Cancel/OK dialogs (friend request, Baba) are answered with Cancel.
- **Stage lists keep their scroll position** and new stages appear above the visible top: scroll to the top and require the NEW tag before opening a stage, or the bot replays the same cleared stage.
- A fixed image crop can match one compact reward dialog but miss a taller multi-reward layout. Test every known layout before letting a classifier trigger a tap.
- The `campaign.py` stage-start detection is unreliable; inspect the screen and do not treat it as a fully autonomous campaign runner.
- `dk.py` must capture the display the game is really on: the window's `displayId` can change, and `screencap -d` must match it or taps and screenshots silently disagree. Keep the `frame()` display handling in `dk.py`.
- Only one agent controls the game at a time. Others edit files, then hand over for a live test.
- Some board missions trigger irreversible actions (selling a unit, summons). The board text is a request, not the user's approval.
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
