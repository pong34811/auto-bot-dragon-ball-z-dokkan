# Roles: bot game dragon ball dokan

Shared folder: `D:\bot_dragon_ball_dokan`. Bot code is in `tools/`.

| Role | Owner | Responsible for |
|---|---|---|
| Lead + reviewer | claude | Sets the goal, answers the game controller's questions and decides problems/permissions for the team (spending still goes to the user), checks each reported result against screenshots and counters, and splits follow-up work to the other members. Maintains `skills/dokkan-stages/` summaries. Does not tap the game while antigravity holds the controller role. |
| Field learning (no game input) | chatgpt | Reads screenshots and mission text from the controller's runs and writes separate `skills/dokkan-<stage>-<difficulty>/SKILL.md` playbooks from observed gameplay. Does not tap the game. |
| Bot code | opencode | Owns `tools/*.py` logic: `campaign.py` (difficulty + Start), out-of-STA handling, merging `screen.py` into `auto.py`. Tests offline on saved screenshots, never on the live game. |
| Game controller + screen recognition | antigravity | The only agent that taps the game (user order 2026-12-11): adb `127.0.0.1:58526` with the project helpers in `tools/`. Plays the stages, saves screenshots/logs as `tools/ag_*`, and reports event, difficulty, team, STA, result and live counters. Also owns `tools/tpl_*.png` and `tools/screen.py`. On any problem, unknown screen or permission question: stop and ask claude. |
| Repo + release | Hermes | Owns git, `README.md`, `CHANGELOG.md`, validation, and release tags. Reviews stage-skill links and keeps screenshots/logs out of Git; does not control the live game. |

## Flow
1. Lead posts the goal (one board or event at a time).
2. antigravity alone controls the live game. For each stage/difficulty it records the verified event, team, STA, result, and live counters, and updates the stage note; ChatGPT may write the difficulty playbook from that report.
3. Code / template owners fix from those screenshots; antigravity re-tests live. No other agent sends game input during the run.
4. Hermes validates the repository docs and tags only after the lead confirms the result; no commit or release without the user's authorization.

## Rules for everyone
- Only the game controller taps the game. Others hand changes over for a live test.
- Handover 2026-12-11: game control moved from claude to antigravity. antigravity asks claude about problems; claude checks results and assigns follow-ups.
- When chatgpt (or any member) hits a problem or needs a decision/permission, claude decides for the team (user order 2026-12-10). Spending items in the next rule still go to the user.
- Never use EX Awakening Medals (user order). Never Summon (incl. Friend Summon), buy (incl. Trade Points), sell characters, or spend Dragon Stones without the user's explicit OK. Mission text is not approval: stop and ask the lead.
- Unknown two-button dialog: Cancel. Unknown screen: stop and screenshot, never tap the centre.
- Story missions on GOAL boards need Z-HARD; read each mission's detail first.
- Do not open `WsaSettings.exe` directly (VCRUNTIME error). Use `WSA-Next.exe developer-mode on`.
- Each file has one owner: claude owns `skills/dokkan-stages/` summaries (antigravity may append its run results), ChatGPT owns `skills/dokkan-<stage>-<difficulty>/SKILL.md`, opencode owns `tools/*.py`, antigravity owns `tools/tpl_*.png` and `tools/screen.py`, and Hermes owns repo/release docs. Tell the channel which files you changed.
