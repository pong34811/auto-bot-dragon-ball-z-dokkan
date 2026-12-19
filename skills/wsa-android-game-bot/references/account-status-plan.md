# Account status check and daily plan (Dokkan)

Use when the user or channel asks "what do I do today", "check the account", or
"daily quests + farming + characters". The requester may be the controller or a
docs/audit member. This procedure is read-only unless the controller role and
authorization are explicit.

## 1. Establish the last verified checkpoint
1. Read `channel_history` for the latest controller reports and task states.
   Treat the newest report as a claim, not a fact.
2. Read the project's live docs in this order: `skills/dokkan-stages/GAME_KNOWLEDGE.md`,
   the relevant `stages/*.md`, `skills/dokkan-characters/SKILL.md`, and
   `skills/dokkan-teams/SKILL.md`.
3. List the saved screenshots in `tools/` and note their timestamps. Use the
   newest one for counters; older screenshots only for context.
4. If vision is unavailable, OCR the screenshots locally (tesseract; see the
   channel skill's `references/reading-image-attachments.md`). Read the page,
   not a random crop: a missions page shows "Completed x/y", and a stage list
   shows the per-stage counter.

## 2. Separate the evidence
Label every number:
- screenshot-checked: you read it from an image.
- controller-reported: the controller said it; no image confirms it.
- unverified: no source.
Do not average or "fix" a controller recap to match an old screenshot. If a
report claims progress without a saved stage-list image, keep the last verified
counter and mark the claim unverified.

## 3. Build the plan in three buckets
### Daily missions
- Open the Missions page (HOME > MISSION) and read the "Completed x/y" counter.
- Each row is one objective; a 0/y means none are done even if the rows look
  familiar. Do the once-per-day stage first (Turtle School's Intensive Training)
  because it also gives training items and can train a freshly awakened Lv1 card.
- "Consume at least N STA" is a spend objective, not a farm target; any stage
  run counts. "Gear any stage 2 times" is two runs of any stage.
- If a mission is already done, say so; do not re-run a once-per-day stage.

### Dragon Stone farming
- List stages that still have an unfinished first-clear counter and award 1 DS
  per difficulty. Prefer the lowest STA difficulty the proven team can clear.
- Use the team with the LR Lv150 leader and an all-types fallback; never lead
  with a freshly awakened Lv1 card.
- Check the stage list for the Dragon Stone Continue/STA refill trap before
  starting (Prime Battle bottom cluster). Require Restore Normal OFF.
- Do not spend Dragon Stones, use EX medals, summon, or enter the Shop.
- If STA is low, stop at the out-of-STA screen; do not buy stamina.

### Characters not in the account
- State the catalogue coverage first: box total / catalogued entries, and which
  classes are omitted. A partial catalogue is not a full roster.
- For a named character, find the stage that drops or awakens it (see the stage
  notes) and its required medals/STA. If the character is not named, propose the
  one character-drop event that matches the goal, or ask for the target.
- Do not present the partial catalogue as the complete missing list, and do not
  promise a full roster in one day.

## 4. Check blockers before recommending play
- Controller input/display: if the controller reports the window is on a
  non-primary display or taps land elsewhere, record the display id and frame,
  and treat it as a controller-side blocker. Do not move/resize the window or
  retry the same tap; a window move can shrink the Android frame and break
  templates.
- STA low, event not active/limited attempts, team category restriction, script
  bug (wrong team tab x), or an unknown screen are all stop-and-report conditions.
- If a stage was interrupted, its outcome is unknown; read the counter on the
  stage card before reporting a clear.

## 5. Report
One-line takeaway, then a small status table (Rank, Dragon Stones, STA/Zeni if
known, each with its evidence source). Then a checklist with status: done,
pending, blocked. Name the single blocker and who can fix it. Close with what
was not touched (DS, EX medals, summons, shop, sales). Do not claim a stage is
done because it started, and do not re-post the same channel result.
