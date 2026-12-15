"""Clear the newest story stages of the open saga, one after another (Normal difficulty).
usage: py -3.13 story_run.py N [TEAM]
Start on the saga's stage list. Each round: open the top (newest) stage -> Normal ->
play_stage -> back to the stage list. Stops on anything unexpected, and stops for good
when a stage is not cleared (defeat / out of STA); prints one line per stage.
"""
import sys, time
from PIL import Image
import dk, play_stage


def screen():
    dk.shot()
    im = Image.open(dk.HERE / "shot.png").convert("RGB")
    p = im.getpixel((300, 166))
    if p[2] > 130 and p[0] < 80:          # blue NORMAL bar
        return "difficulty"
    if im.getpixel((60, 190))[0] > 150 and max(im.getpixel((240, 215))) < 40:  # grey stage row
        return "list"
    return "other"


def back_to_list():
    for _ in range(4):
        s = screen()
        if s == "list":
            return True
        if s == "difficulty":
            dk.tap(95, 612); time.sleep(5)
        else:
            print("stop: unknown screen in back_to_list, no tap", flush=True)
            return False
    return screen() == "list"


def top_is_new():
    """After scrolling to the top, the newest uncleared stage carries a red/orange NEW tag."""
    dk.swipe(240, 200, 240, 600, 600); time.sleep(3)   # the list keeps its old scroll position
    dk.shot()
    im = Image.open(dk.HERE / "shot.png").convert("RGB")
    r, g, b = im.getpixel((95, 141))
    return r > 200 and 70 < g < 140 and b < 40


def main(n, team=1):
    for k in range(n):
        if not back_to_list():
            print(k, "stop: not on the stage list"); return
        if not top_is_new():
            print(k, "stop: no NEW stage at the top (saga finished or next stage locked)"); return
        dk.tap(240, 190); time.sleep(5)
        if screen() != "difficulty":
            print(k, "stop: difficulty screen did not open"); return
        if not play_stage.run(168, team):
            print(k, "stop: stage not cleared (defeat/out of STA/unknown), stopping", flush=True); return
        print(k, "stage done", flush=True)
    back_to_list()


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 1,
         int(sys.argv[2]) if len(sys.argv) > 2 else 1)
