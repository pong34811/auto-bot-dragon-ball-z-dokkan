"""Hidden Potential 'Activate All' for characters in the Pick a Character grid.
usage: py -3.13 hipo_activate.py X Y [X Y ...]
For each: pick -> map -> Activate All -> screenshot confirm (hipo_cfm_<i>.png) -> OK -> skip
popups. Prints nothing about orb counts: read the confirm screenshots.
"""
import sys, time
import dk, hipo_routes as h


def activate(i, x, y):
    dk.tap(240, 690); time.sleep(4)   # Pick a Character
    dk.tap(x, y); time.sleep(3)
    dk.tap(95, 690); time.sleep(4)    # back to map
    h.clear_popups()
    dk.tap(380, 690); time.sleep(4)   # Activate All
    im = h.img()
    dk.shot(dk.HERE / f"hipo_cfm_{i}.png")
    if not h.orange(im.getpixel((390, 540))):
        print(i, "no confirm dialog", flush=True)
        h.clear_popups()
        return False
    dk.tap(328, 530); time.sleep(9)   # OK
    for _ in range(3):
        dk.tap(240, 380); time.sleep(2.5)
    h.clear_popups()
    dk.shot(dk.HERE / f"hipo_done_{i}.png")
    return True


if __name__ == "__main__":
    a = list(map(float, sys.argv[1:]))
    for i in range(0, len(a), 2):
        print(i // 2, activate(i // 2, a[i], a[i + 1]), flush=True)
