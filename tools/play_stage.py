"""Run one story/event stage from its difficulty screen.
usage: py -3.13 play_stage.py DIFF_Y [TEAM]   (e.g. 168 = first difficulty row, TEAM = 1..4)
Flow: tap difficulty -> skip friend list (tap first supporter) -> pick team -> Start -> auto.py
until the stage-result screen, where auto.py taps OK (never 'Attempt Again'). On a defeat the
Continue/Give Up dialogs are answered No then OK, never with a Dragon Stone. Leftover popups
after the result are closed only when they match a known template; an unknown screen stops.
Prints the final state; screenshots: shot.png.
"""
import sys, time
from PIL import Image
import dk, auto, screen

TEAM_X = {1: 78, 2: 240, 3: 402, 4: 258}  # team tabs on the prep screen; teams 1 and 4 verified in game
# shortcut: teams 2/3 assume evenly spaced tabs; check the live screen and adjust if needed


def img():
    dk.shot()
    return Image.open(dk.HERE / "shot.png").convert("RGB")


def on_prep(im):
    """Team/prep screen: orange 'Support Memory' header right, dark-green 'Support Item' left."""
    r, g, b = auto.px(im, (370, 560))
    r2, g2, b2 = auto.px(im, (300, 560))
    return r > 200 and 80 < g < 140 and b < 40 and r2 < 30 and g2 < 60


def _known_popup(label, tap):
    """Single-button popups whose exact OK position comes from screen.py templates."""
    return tap is not None and label in ("dokkan_pass_popup", "ok_popup", "clear_reward")


def give_up():
    """Defeat flow: Continue? -> No (left), Give Up? -> OK (right). Never spends a Dragon Stone.

    Stops without tapping on an unknown screen."""
    no_pressed = False
    for _ in range(10):
        im = img()
        label, tap = screen.safe_action(im)
        if label == "age_restriction":
            print("stop: Age Restriction dialog in defeat flow, no tap", flush=True)
            return
        if label == "stage_result" and tap:
            dk.tap(*tap)
            return
        c = auto.dialog_choice(im, no_pressed)
        if c:
            x, y, no_pressed = c
            dk.tap(x, y)
            if x == 328:
                return
        elif _known_popup(label, tap):
            dk.tap(*tap)
            no_pressed = False
        else:
            print("stop: unknown screen in defeat flow, no tap", flush=True)
            return
        time.sleep(3)


def run(diff_y, team=1):
    if team not in TEAM_X:
        raise SystemExit("team must be 1, 2, 3 or 4")
    dk.tap(240, diff_y); time.sleep(6)       # difficulty -> supporter list
    dk.tap(240, 168); time.sleep(6)          # first supporter -> team / prep
    dk.tap(TEAM_X[team], 180); time.sleep(2) # team tab
    dk.tap(385, 688); time.sleep(14)         # Start
    im = img()
    y = auto.two_button_dialog(im)           # e.g. 'not enough STA / recover?' dialog
    if y:
        dk.tap(150, y); time.sleep(2)        # Cancel it: never recover with a Dragon Stone
        print("stop: out of STA", flush=True)
        return False
    if on_prep(im):
        print("stop: out of STA", flush=True)  # Start disabled: not enough STA or no team
        return False
    cleared = False
    for _ in range(6):                       # loading screens can outlast one idle window
        auto.main(250, 3.0, 12)
        if auto.LAST == "result":
            cleared = True
            break
    if not cleared:
        give_up()
        return False
    # post-result popups (rank up, rewards, story text); an unknown screen is never tapped
    for _ in range(8):
        im = img()
        label, tap = screen.safe_action(im)
        if label == "stage_result" and tap:
            dk.tap(*tap)
        elif _known_popup(label, tap):
            dk.tap(*tap)
        else:
            break
        time.sleep(3)
    dk.shot()
    return True


if __name__ == "__main__":
    run(int(sys.argv[1]) if len(sys.argv) > 1 else 168,
        int(sys.argv[2]) if len(sys.argv) > 2 else 1)
