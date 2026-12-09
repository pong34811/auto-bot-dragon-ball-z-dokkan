"""Unlock all 4 HiPo routes for characters picked from the Hidden Potential list.
usage: py -3.13 hipo_all.py X Y [X Y ...]   (list positions in the 'Pick a Character' grid)
Verifies each route lock turned grey (153,153,153); retries a route once.
"""
import sys, time
from PIL import Image
import dk, hipo_routes as h


def locks():
    dk.shot()
    im = Image.open(dk.HERE / "shot.png").convert("RGB")
    return [im.getpixel((x, 63)) == (153, 153, 153) for x in (312, 345, 378, 411)]


def do_char(x, y):
    dk.tap(240, 690); time.sleep(4)   # Pick a Character -> list
    dk.tap(x, y); time.sleep(3)
    dk.tap(95, 690); time.sleep(4)    # back to map
    for k in (1, 2, 3, 4):
        for attempt in range(2):
            if locks()[k - 1]:
                break
            h.unlock(k)
            time.sleep(2)
    st = locks()
    print("char at", x, y, "routes done:", st, flush=True)
    return all(st)


if __name__ == "__main__":
    a = list(map(float, sys.argv[1:]))
    for i in range(0, len(a), 2):
        do_char(a[i], a[i + 1])
