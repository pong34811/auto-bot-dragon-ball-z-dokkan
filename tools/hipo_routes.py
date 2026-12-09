"""Unlock Hidden Potential routes with dupes (Team > Hidden Potential, map view shown).

usage: py -3.13 hipo_routes.py K [K ...]   # route numbers 1-4 of the selected character
Each route: tap lock button K (map jumps to the roadblock, usually ~240,380; clamped near
map edges) -> try candidate spots until the 'Unlocking Potential Routes' dialog shows ->
Select -> first dupe in picker -> Unlock. Handles tutorial popups and accidental node
selection. Check the picker yourself the first time: it must offer only a spare Lv1 copy.
"""
import sys, time
from collections import Counter
from PIL import Image
import dk

LOCK_X = {1: 312, 2: 345, 3: 378, 4: 411}


def img():
    dk.shot()
    return Image.open(dk.HERE / "shot.png").convert("RGB")


def orange(c):
    return c[0] > 200 and 90 < c[1] < 190 and c[2] < 80


def selection_mode(im):
    # node-selection bar (Required/Owned orb counts) replaces the map bottom area
    # bottom bar becomes [Remove All][Activate]; 'Pick a Character' (orange, centre) is gone
    return orange(im.getpixel((420, 680))) and not orange(im.getpixel((305, 700)))


def candidates():
    pts = []
    for _ in range(4):  # the roadblock pulses: union several frames
        im = img()
        pts += [(x, y) for y in range(270, 620, 2) for x in range(0, 480, 2)
                if (lambda c: c[2] > 245 and c[1] > 215 and c[0] < 200)(im.getpixel((x, y)))]
        time.sleep(0.4)
    out = [(240, 380)]
    for (cx, cy), _ in Counter((x // 24, y // 24) for x, y in pts).most_common(4):
        near = [(x, y) for x, y in pts if abs(x // 24 - cx) <= 1 and abs(y // 24 - cy) <= 1]
        p = (sum(q[0] for q in near) / len(near), sum(q[1] for q in near) / len(near))
        if all(abs(p[0] - o[0]) + abs(p[1] - o[1]) > 30 for o in out):
            out.append(p)
    return out


def clear_popups():
    for _ in range(4):
        im = img()
        if orange(im.getpixel((240, 670))) and orange(im.getpixel((300, 668))):
            dk.tap(240, 670); time.sleep(2)          # tutorial Close
        elif orange(im.getpixel((240, 567))) and not orange(im.getpixel((390, 570))):
            dk.tap(240, 567); time.sleep(2)          # skill info OK
        elif selection_mode(im):
            dk.tap(95, 690); time.sleep(2)           # Remove All (undo node selection)
        else:
            return im
    return img()


def unlock(k):
    clear_popups()
    dk.tap(LOCK_X[k], 63); time.sleep(6)
    for x, y in candidates():
        dk.tap(x, y); time.sleep(3)
        im = img()
        if orange(im.getpixel((390, 570))) and not orange(im.getpixel((240, 670))):
            print("route", k, "roadblock at", round(x), round(y), flush=True)
            dk.tap(328, 560); time.sleep(4)   # Select
            dk.tap(75, 210); time.sleep(3)    # first (only) dupe
            dk.tap(328, 483); time.sleep(7)   # Unlock
            clear_popups()
            dk.shot(dk.HERE / f"hipo_r{k}.png")
            return True
        clear_popups()
    print("route", k, "roadblock not found", flush=True)
    return False


if __name__ == "__main__":
    for a in sys.argv[1:]:
        unlock(int(a))
