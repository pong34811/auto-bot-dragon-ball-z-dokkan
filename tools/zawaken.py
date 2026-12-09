"""Z-Awaken helper (Character Growth > Awaken list).

step1 X Y : open char at list pos, press Z-Awaken -> To Training -> Max Growth, then screenshot
            (check the Training Partners before continuing!)
step2     : Begin -> confirm R/SR warning -> skip level-up -> To Awaken -> Z-Awaken -> skip
            animations/popups -> back to the list
usage: py -3.13 zawaken.py step1 X Y | step2
"""
import sys, time
import dk


def step1(x, y):
    dk.tap(x, y); time.sleep(4)
    dk.tap(380, 612); time.sleep(3)    # Z-Awaken (needs max level -> popup)
    dk.tap(328, 395); time.sleep(4)    # To Training
    dk.tap(272, 600); time.sleep(4)    # Max Growth
    dk.shot()


def step2():
    dk.tap(368, 600); time.sleep(4)    # Begin
    dk.tap(328, 540); time.sleep(6)    # OK on R/SR partner warning (no-op if none)
    for _ in range(2):
        dk.tap(240, 400); time.sleep(3)  # skip level-up
    dk.tap(330, 433); time.sleep(4)    # To Awaken
    dk.tap(380, 612); time.sleep(4)    # Z-Awaken
    for _ in range(6):
        dk.tap(240, 300); time.sleep(2.5)  # skip animation
    dk.tap(240, 440); time.sleep(3)    # Hidden Potential OK
    dk.tap(240, 457); time.sleep(3)    # Skill Orb OK
    dk.tap(240, 300); time.sleep(3)
    dk.tap(150, 433); time.sleep(4)    # Cancel 'To Training'
    dk.tap(240, 300); time.sleep(4)    # back to list
    dk.shot()


if __name__ == "__main__":
    if sys.argv[1] == "step1":
        step1(float(sys.argv[2]), float(sys.argv[3]))
    else:
        step2()
