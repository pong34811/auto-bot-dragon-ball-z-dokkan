"""Super Attack level-up with same-card dupes (Character Growth > Training).

Assumes the Training list is open. usage:
  py -3.13 sa_up.py pick X Y      # open character at list pos, open partner picker, screenshot
  py -3.13 sa_up.py feed X Y      # tap dupe stack at X,Y in picker -> MAX -> OK -> screenshot
  py -3.13 sa_up.py go            # Confirm -> Begin -> OK warning -> skip -> back to list
Always check the picker screenshot: only feed the same card (100% Super ATK chance).
"""
import sys, time
import dk


def pick(x, y):
    dk.tap(x, y); time.sleep(4)
    dk.tap(85, 305); time.sleep(4)   # first Training Partner slot -> picker
    dk.shot()


def feed(x, y):
    dk.tap(x, y); time.sleep(1.5)    # stacked card -> Select Multiple dialog
    dk.tap(357, 405); time.sleep(1)  # MAX
    dk.tap(328, 463); time.sleep(2)  # OK
    dk.shot()


def go():
    dk.tap(380, 542); time.sleep(3)  # Confirm
    dk.tap(368, 600); time.sleep(4)  # Begin
    dk.tap(328, 568); time.sleep(6)  # OK on high-rarity warning
    for _ in range(3):
        dk.tap(240, 400); time.sleep(2.5)
    dk.tap(240, 463); time.sleep(3)  # SA level-up OK
    dk.tap(240, 457); time.sleep(3)  # Skill Orb slot unlocked OK
    dk.tap(95, 600); time.sleep(4)   # back to list (tapping centre opens Training Items)
    dk.shot()


if __name__ == "__main__":
    c = sys.argv[1]
    if c == "pick":
        pick(float(sys.argv[2]), float(sys.argv[3]))
    elif c == "feed":
        feed(float(sys.argv[2]), float(sys.argv[3]))
    else:
        go()
