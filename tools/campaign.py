"""Play consecutive Dokkan story stages from a stage list screen.

Assumes the current screen is a stage list where the top entry is the next NEW stage.
For each stage: open it, pick the hardest difficulty row, Start, run auto.main.
usage: py -3.13 campaign.py [n_stages]
"""
import sys, time
from PIL import Image
import dk, auto


def row_present(im, y):
    r, g, b = im.getpixel((100, y))
    return max(r, g, b) > 120  # coloured difficulty header (blue/yellow/red)


def play_one():
    dk.tap(240, 180); time.sleep(3.5)
    dk.shot(); im = Image.open(dk.HERE / "shot.png").convert("RGB")
    rows = [y for y in (168, 298, 430, 562) if row_present(im, y)]
    print("difficulty rows", rows, flush=True)
    if not rows:
        return False
    dk.tap(200, rows[-1]); time.sleep(4)
    dk.shot(); im = Image.open(dk.HERE / "shot.png").convert("RGB")
    r, g, b = im.getpixel((385, 688))
    if not (r > 180 and g < 90):  # red Start! button
        print("no start button", (r, g, b), flush=True)
        return False
    dk.tap(385, 688); time.sleep(8)
    auto.main(250, 2.5, 15)
    return True


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    for k in range(n):
        print("== stage", k + 1, flush=True)
        if not play_one():
            print("stopped", flush=True)
            break
