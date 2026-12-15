"""Farm any Dokkan event stage for medals (works for every event, not just one).
usage: py -3.13 ts_farm.py RUNS [DIFF_Y] [STAGE_Y] [TEAM]
  DIFF_Y: difficulty row (e.g. 325 = SUPER, 192 = Z-HARD), STAGE_Y: stage row (default 250),
  TEAM: 1..4 (default 1).
Start on the event's stage list (orange [{}] button bottom-right).
Each run: stage row -> difficulty -> play_stage (supporter, team, Start, auto) -> clear the
post-battle popups (stage result OK, Dokkan Pass OK, friend request = Cancel) -> stage list.
On a defeat the Continue/Give Up dialogs are answered No then OK, never with a Dragon Stone.
Stops on anything it cannot place and never taps an unknown screen. Never taps
'Attempt Again', never refills STA.
"""
import sys, time
from PIL import Image
import dk, auto, play_stage, screen


def img():
    dk.shot()
    return Image.open(dk.HERE / "shot.png").convert("RGB")


def on_stage_list(im):
    r, g, b = im.getpixel((405, 610))          # orange [{}] button
    r2, g2, b2 = im.getpixel((95, 610))        # light back arrow
    return r > 230 and 140 < g < 190 and b < 40 and min(r2, g2, b2) > 200


def settle(max_steps=14):
    """Clear popups after a stage until the stage list shows. Returns True on the list.

    Known-safe screens only (screen.py templates); anything else stops without a tap."""
    no_pressed = False
    for _ in range(max_steps):
        im = img()
        if on_stage_list(im):
            return True
        label, tap = screen.safe_action(im)
        if label == "age_restriction":
            print("stop: Age Restriction dialog, no tap", flush=True)
            return False
        if label == "stage_result" and tap:
            dk.tap(*tap)                        # OK, never Attempt Again (left)
            no_pressed = False
        elif (c := auto.dialog_choice(im, no_pressed)):
            x, y, no_pressed = c                 # 1st dialog No/Cancel, 2nd OK (Give Up)
            dk.tap(x, y)
        elif tap and label in ("dokkan_pass_popup", "ok_popup", "clear_reward"):
            dk.tap(*tap)                         # known single OK (Dokkan Pass, rewards)
            no_pressed = False
        else:
            print("stop: unknown screen, no tap", flush=True)
            return False
        time.sleep(4)
    return on_stage_list(img())


def main(runs, diff_y=325, stage_y=250, team=1):
    if team not in play_stage.TEAM_X:
        raise SystemExit("team must be 1, 2, 3 or 4")
    for k in range(runs):
        if not settle():
            print(k, "stop: not on the event stage list", flush=True); return
        dk.tap(240, stage_y); time.sleep(6)       # stage row -> difficulty screen
        if not play_stage.run(diff_y, team):
            print(k, "stop: run did not clear (see above)", flush=True)
            settle()
            return
        ok = settle()
        print(k, "run done" if ok else "stop: lost after the run", flush=True)
        if not ok:
            return


if __name__ == "__main__":
    a = [int(v) for v in sys.argv[1:]]
    main(a[0], a[1] if len(a) > 1 else 325, a[2] if len(a) > 2 else 250,
         a[3] if len(a) > 3 else 1)
