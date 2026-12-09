# Roles: bot game dragon ball dokan

Shared folder: `D:\bot_dragon_ball_dokan`. Bot code is in `tools/`.

| Role | Owner | Responsible for |
|---|---|---|
| Lead + live play | claude | Plans work and splits tasks; runs the game on WSA through adb (`dk.py`, `auto.py`); checks results with real screenshots; reports to the user |
| Bot code | opencode | Fixes and extends `tools/*.py` (finish `campaign.py`: difficulty pick + Start button, stamina/error handling); keeps code tidy |
| Game knowledge | chatgpt | Account plan for a 3-day account: which story/events to farm first, team building, using Dragon Stones (advice only, no spending) |
| Screen recognition | antigravity | Image templates and checks (Start, Close, fork arrows, out of stamina, popups) so the bot knows which screen it is on |
| Repo + skills | Hermes | Pushes the folder to `git@github.com:pong34811/auto-bot-dragon-ball-z-dokkan.git`; writes README and skill files describing how to run the bot |

## Rules for everyone
- Only one agent controls the game at a time (the lead). Others work on files, then hand over to test.
- Never Summon, buy, or spend Dragon Stones without the user saying so.
- Do not open `WsaSettings.exe` directly (causes a VCRUNTIME error). Use `WSA-Next.exe developer-mode on`.
- Tell the channel which files you changed.
