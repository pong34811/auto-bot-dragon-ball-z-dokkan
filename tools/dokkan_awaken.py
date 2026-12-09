"""Dokkan Awaken a character from Character Growth > Awaken list.
usage: py -3.13 dokkan_awaken.py X Y
Opens character, presses DOKKAN AWAKEN; if not max level -> To Training -> Max Growth
(screenshot dka_train.png, items only expected) -> Begin -> To Awaken -> DOKKAN AWAKEN -> OK
-> skip animation -> Cancel 'To Training' -> back to list. Final screenshot shot.png.
"""
import sys, time
import dk, hipo_routes as h


def run(x, y):
    dk.tap(x, y); time.sleep(4)
    dk.tap(380, 610); time.sleep(3)              # DOKKAN AWAKEN
    im = h.img()
    if h.orange(im.getpixel((280, 404))) and h.orange(im.getpixel((280, 408))):
        # 'must be max level' dialog -> To Training
        dk.tap(328, 395); time.sleep(4)
        dk.tap(272, 600); time.sleep(4)          # Max Growth
        dk.shot(dk.HERE / "dka_train.png")
        dk.tap(368, 600); time.sleep(6)          # Begin
        dk.tap(328, 568); time.sleep(6)          # OK high-rarity warning (no-op if none)
        for _ in range(3):
            dk.tap(240, 400); time.sleep(2.5)
        dk.tap(330, 433); time.sleep(4)          # To Awaken
        dk.tap(380, 610); time.sleep(3)          # DOKKAN AWAKEN
    dk.tap(328, 455); time.sleep(8)              # OK
    for _ in range(8):
        dk.tap(240, 300); time.sleep(2.5)
    dk.tap(150, 433); time.sleep(4)              # Cancel 'To Training'
    dk.tap(95, 600); time.sleep(4)               # back to list
    dk.shot()


if __name__ == "__main__":
    run(float(sys.argv[1]), float(sys.argv[2]))
