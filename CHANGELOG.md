# Changelog

All notable changes to this project are documented here. Versions follow git tags `vX.Y.Z`.

## 0.8.0 - 2026-12-26

Offline regression tests pass (`37 passed`). Live use on 2026-12-26: the scripts cleared story Area 28 and started Area 29 with no stall reported, and the Clear Reward notice was seen on a 480x721 capture and closed. The `Completed 1/1` popup itself was not captured after the fix.

- Fixed the real story stall: the stage-mission popup (`Completed 1/1`, one `OK`) is now recognised in `screen.py`, also when a 480x721 capture shifts it down one row. The separate check in `story_loop.py` is gone, and a black screen no longer passes the popup title check.
- Fixed the "Clear Reward" / Rank Up / Link Skill stall: `band.py` rejected 480x721 captures, so `story_auto.py` never saw the notice. `screen.safe_action()` now recognises these notices itself, so `auto.py`, `play_stage.py` and the farm scripts close them too.
- Corrected the `God of Destruction Awakens` note: the screen is a normal two-arrow fork.
- **`dokkan-teams` 0.2.0:** new type-counter rule. Before every stage, read the enemy type and use the team that beats it; slot 4 is the counter slot, and each stage's type goes into a log. Team 5 is now recorded as LR Goku + Team Bardock.
- **`dokkan-stages` 0.5.0:** the play loop picks the team by type first. Added Bio-Broly Prime Battle notes, TROUBLESHOOTING #26-28 (Stage Clear Info prompt, `Completed 1/1` popup, card art screen) and the 2026-12-26 run records.

## 0.7.0 - 2026-12-26

Offline regression tests pass (`35 passed`; checks that need saved screenshots are skipped where those files are absent). The code changes below have no separately recorded live confirmation yet.

- **Prime Battle forks (`tools/auto.py`):** `fork_n_more_tiles()` recognises the "N More tiles" board with exactly two blue arrows and takes the left one. `main()` now stops when the same arrow is still there after a tap instead of tapping in a loop.
- **Screenshot size guard (`tools/screen.py`):** only 480x720 and 480x721 captures are classified, so a full-window or cropped image can never produce a misplaced tap. Templates also match 721-row captures that are shifted down by one row.
- **`dokkan-stages` 0.4.0:** added the main play loop, script table, relaunch steps and known stuck screens. TROUBLESHOOTING gained entries 20-25 plus the `PlaceholderActivity`, Clear Reward stall and Data Download notes. GAME_KNOWLEDGE gained Hidden Potential and Prime Battle rotation notes, and run records through 2026-12-25.
- **`dokkan-team-bardock` 0.6.0:** updated from the finished live run (all 5 members at 100%, Trial cleared).
- Added the `dokkan-protector-of-future-peace-z-hard` and `dokkan-transcended-warrior-super` Prime Battle playbooks.
- `AGENTS.md`: agents ask the lead only, and the display rule now covers single-monitor setups.
- `.gitignore`: root-level captures, `_backup/` and `.obsidian/` are excluded.

Known open issues:
- `story_auto.py` still stalls on the "Clear Reward" band (tap 240,400).
- `God of Destruction Awakens` (Battle of Gods) did not start from the prep screen on 2026-12-25; cause not confirmed.

## 0.6.0 - 2026-12-20

Offline regression tests pass (`30 passed`). Not live-tested yet.

- Fixed (ponytail-review): the v0.5.0 confirm checks in `dokkan_awaken.py`, `sa_up.py` and `zawaken.py` stopped every run. Optional warnings ("no-op if none") and one-button OK popups (Super ATK level-up, Skill Orb, Hidden Potential) never look like a two-button dialog, so the scripts always quit mid-flow. One shared `auto.confirm_tap` now handles three cases: a two-button OK must be on screen (taps on the detected row), an optional warning is skipped when absent, and a one-button popup is tapped unless Age Restriction or a two-button dialog shows. Removed the three copied `_confirm_ok`/`img` helpers; friend requests are no longer accepted as a confirm screen.
- Added test `test_confirm_tap_modes`.
- `ag_prime_farm.py` usage no longer lists the removed `STAGE_Y` argument.
- Added `dokkan-team-bardock` 0.3.0: playbook for the Growth event "Battle-Smart Brawlers! Team Bardock" (stages 1-6, medal/orb farming, Dokkan Awaken, Hidden Potential 100%). Draft only; live test pending.
- Added `skills/dokkan-stages/stages/team-bardock.md`, the progress record for the five recruits and the Stage 6 orb trial.

## 0.5.0 - 2026-12-19

Offline regression tests pass (`29 passed`). Live test 2026-12-19 (antigravity, right monitor): `lead_farm.py` full run on Fate-Defying Fighter Z-HARD cleared, STA 565 -> 525 over 2 runs, Dragon Stones unchanged at 817. The loss / Give Up path was not exercised (no loss).

### Safety
- **Dragon Stone / Give Up protection (`tools/auto.py`, `tools/screen.py`, `tools/tpl_give_up.png`):** `auto.main()` now stops without tapping on two consecutive two-button dialogs. `auto.dialog_choice()` taps right (`328`) only when `screen.match_template(im, "give_up")` matches. Added `give_up` template cropped from `tools/ag_w46_abandon.png` (Abandon Quest dialog, not yet verified against the post-Continue `Give Up?` screen; if they differ, the bot stops instead of tapping). `continue_stone` is not added yet (no saved screenshot). `screen.py` scanner now skips corrupt PNG files.
- **Battle dialog ordering (`tools/lead_farm.py`):** `battle()` now checks `auto.two_button_dialog(im)` once before `band.band(im)` and `next_arrow(im)`.
- **WSA freeze propagation (`tools/lead_farm.py`):** `_safe_shot()` re-raises `dk.WsaFrozenError` immediately instead of retrying 20 times.
- **Dialog check after Start (`tools/ag_farm_loop.py`, `tools/ag_farm_once.py`):** after tapping `Start!`, both scripts check `auto.two_button_dialog(im)`, tap Cancel `(150, y)`, and stop. Both scripts are wrapped in `main()`.
- **AGE / DIALOG guard (`tools/claude19/run1.py`):** breaks out of the watch loop whenever `w.watch()` returns anything other than `RUNNING` or `CLEARED`, before checking the mission popup.
- **Growth confirmation guards (`tools/dokkan_awaken.py`, `tools/zawaken.py`, `tools/sa_up.py`):** added `_confirm_ok()` to capture and check `screen.safe_action(im)` before confirmation `OK` taps; stops and saves `confirm_stop.png` without tapping on `age_restriction` or non-dialog screens.

### Fixes & cleanup
- **Team tab selection fix (`tools/play_stage.py`, `tools/story_auto.py`, `tools/test_fail_closed.py`):** updated `TEAM_X` to `{1: 78, 2: 139, 3: 200, 4: 260, 5: 320}` (measured from `ag_today_prep.png` at `y=180`), updated the error message to `team must be 1..5`, removed the old shortcut comment, and changed `story_auto.py` default `team` from `4` (empty) to `2` (LR PHY Goku). Added `test_play_stage_team_2_taps_x139_y180` and updated the team 4 assertion in `test_fail_closed.py`.
- Shared `lead_farm.find_text_y()` (lazy `cv2`/`numpy` import) used by `ag_prime_farm.py` and `ag_wheelo_farm.py`; removed duplicate `on_prime_stage_list()` and unused `stage_y` parameter in `ag_prime_farm.py`.
- `tools/saga_stages.py` and `tools/goal_run.py` now stop when `play_stage.run()` returns `False`.
- Deleted WIP `tools/campaign.py` and removed its row from `README.md`.
- `tools/update_game.py` reuses `dk.ADB`/`dk.PKG` and requires `PKG` and `state:INSTALLED` on the same log line.
- `tools/dk.py`: `ensure_awake()` updates `_last_wake` after adb commands succeed; `shot()` coerces `path = Path(path)`, falls back to `_window_image()` on corrupt PNGs, and writes atomically via a `.tmp` file + `os.replace`.
- Replaced hardcoded `D:\bot_dragon_ball_dokan\tools` paths with `dk.HERE` in `ag_farm_loop.py`, `ag_farm_once.py`, `story_auto.py`, and `claude19/{chain,run1,scan,w}.py`.
- `tools/claude19/seq.sh`: quoted shell variables and log paths, added `|| exit 1` after `cd`.
- `README.md`: bumped version to `v0.5.0`, documented optional pip packages (`opencv-python`, `numpy`, `rapidocr-onnxruntime`) and untracked local reference PNGs required by `ag_prime_farm.py` and `ag_wheelo_farm.py`.
- `skills/dokkan-stages/BATTLE_IMPROVEMENTS.md`: added post-loss control checklist (section 0) and team-building/rotation guidance (section 0b).

### Validation & open items
- Offline: `cd tools && py -3.13 -m pytest -q test_fail_closed.py` — `29 passed in 0.47s`.
- Live game: stage runs passed (see top). The first run stopped fail-closed on the new result screen (`attempt_again` diff 29.5 > 25), so the `attempt_again` threshold in `tools/screen.py` is now 35 (no saved screenshot falls between 25 and 45). Give Up? after a loss is still unverified.
- `tools/lead_farm.py`, `tools/ts_farm.py`, and `tools/ag_farm_loop.py` still use fixed `stage_y` (no saved stage-title reference PNG yet).
- `tools/ag_prime_farm.py` still checks `(258, 178)` for team 4 (left untouched pending controller confirmation); `tools/ts_farm.py` error text still says `1, 2, 3 or 4`.

## 0.4.0 - 2026-12-19

- Added the 2026-12-19 daily session summary ([DAILY_SESSION_2026-12-19.md](skills/dokkan-stages/DAILY_SESSION_2026-12-19.md)): 57+ clears with no losses, Rank 143 -> 153, Dragon Stones 650 -> 813, with no Dragon Stones spent.
- Added stage records for all four Tale of Super Warriors sagas (GT, DBS, DBZ, DB), Pan's Secret Adventure, God-Level Intensive Training, Snowfield, Awakened Power Trial, and Vanguard of the Space Pirate. Updated the story, Turtle School, and Pride-Staked Awakening records.
- Added the `dokkan-characters` card catalog and the `dokkan-teams` team guide.
- `dokkan-stages` 0.3.0: TROUBLESHOOTING now covers 721 px right-monitor screenshots (two crop offsets). GAME_KNOWLEDGE and BATTLE_IMPROVEMENTS were refreshed.
- Added helper scripts: `tools/claude19/` (`chain.py MAX PREFIX` event chain runner, `w.py` two-offset screen reader, `run1.py`, `scan.py`, `seq.sh`), `tools/adbtest/`, and the `ag_*` farm/scan loops.
- Synced the `wsa-android-game-bot` skill (0.3.0), which adds a daily-session playbook reference.
- Known open bugs: `story_auto.py` still stalls on the "Clear Reward" band (tap 240,400), and team-tab x positions need fixing.
- `.gitignore`: screenshots and logs in tool subfolders and the `tools/box_cards/` account captures are excluded.

## 0.3.0 - 2026-12-16

- Added the [stage index](skills/dokkan-stages/SKILL.md), event records, medal-farming guide, and difficulty playbooks for Terrifying Supervillain and Super Saiyan God.
- Documented the bot-recorded LR Vegeta medal chain. Card and medal counts are historical snapshots, not live status; recheck them before acting. EX Awakening Medals remain forbidden.
- Added supervised stage, event-farming, story, and GOAL-board helpers. Team 4 is supported where verified; unknown screens, defeats, and Age Restriction dialogs fail closed, with offline regression coverage.
- Improved `dk.py` WSA screenshot handling with bounded retries and an exact-game-window fallback, failing closed if no reliable capture is available.
- Added the `dokkan-game-update` skill and `tools/update_game.py` for Play Store checks and a single safe retry after a Play Protect verification timeout. The already-up-to-date path was exercised on WSA; the actual upgrade path is not covered by automated tests.
- Validation: `py -3.13 -m py_compile tools/*.py` and `py -3.13 tools/test_fail_closed.py` (26 tests). The tests use synthetic screenshots and saved templates; live actions still require the assigned controller and visual supervision.

## 0.2.1 - 2026-12-10

- Skill `dokkan-beginner-quests` updated to 0.2.1: require action-specific user approval for summons, purchases, sales, and Dragon Stone spending; verify panel counters after event clears; warn against unattended `auto.py` operation on unknown screens.
- README: clarify that a general continuation request or in-game mission does not authorize a restricted action.

## 0.2.0 - 2026-12-10

- Skill `dokkan-beginner-quests` updated to 0.2.0: boards 5-6 workflows (Dokkan Awaken to LR, Extreme Z-Awaken, Hidden Potential route unlock then activation, mission stages), helper-script preconditions, and new pitfalls.
- `dk.py`: display detection now falls back to the `mDisplayId` window format and picks the screencap HWC display from the game window's `displayId`, so screenshots and taps stay on the same display.
- README: version line.

## 0.1.0 - 2026-12-09

- Initial bot: adb helpers (`dk.py`), stage autoplay (`auto.py`), WIP campaign runner (`campaign.py`), image templates.
- Beginner-board helpers: `zawaken.py`, `sa_up.py`, `hipo_routes.py`, `hipo_all.py`, `hipo_activate.py`, `dokkan_awaken.py`.
- Skill `dokkan-beginner-quests` 0.1.0 and `ROLES.md`.
