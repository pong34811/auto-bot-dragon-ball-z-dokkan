"""Simple autoplay loop for a Dokkan stage in progress.

In-stage (ITEM button visible, board or battle): tap card/character 1.
Orange bottom 'Close'/'OK' button: tap it.
Anything else: tap a neutral spot (upper area) to skip result screens -- never
blind-tap the lower screen outside a stage (that can open Summon/Shop).
Stops when not in a stage for N screens in a row, or after max steps.
usage: py -3.13 auto.py [max_steps] [gap_s] [idle_stop]
"""
import sys, time
from PIL import Image, ImageChops, ImageStat
import dk

ITEM_BOX = (370, 628, 440, 658)
TEMPLATE = dk.HERE / "tpl_item.png"


def px(im, p):
    return im.getpixel(p)


def diff(im, box, tpl):
    d = ImageChops.difference(im.crop(box), tpl)
    return sum(ImageStat.Stat(d).mean) / 3


def in_stage(im):
    tpl = Image.open(TEMPLATE).convert("RGB")
    return diff(im, ITEM_BOX, tpl) < 30


def is_close_popup(im):
    r, g, b = px(im, (280, 680))
    r3, g3, b3 = px(im, (300, 668))
    return r > 200 and 90 < g < 150 and b < 60 and r3 > 200 and 100 < g3 < 200 and b3 < 110


def fork_arrow(im):
    """Return (x, y) of the right-most blue fork arrow on the board, or None."""
    W, _ = im.size
    pts = []
    for y in range(90, 530, 2):
        for x in range(0, W, 2):
            r, g, b = im.getpixel((x, y))
            if r < 15 and 112 < g < 128 and 212 < b < 230:
                pts.append((x, y))
    if len(pts) < 40:
        return None
    clusters = []
    for p in sorted(pts):
        for c in clusters:
            if abs(c[-1][0] - p[0]) < 60 and abs(sum(q[1] for q in c) / len(c) - p[1]) < 60:
                c.append(p); break
        else:
            clusters.append([p])
    clusters = [c for c in clusters if len(c) >= 20]
    if not clusters:
        return None
    best = max(clusters, key=lambda c: sum(q[0] for q in c) / len(c))
    return (sum(q[0] for q in best) / len(best), sum(q[1] for q in best) / len(best))


def classify():
    dk.shot()
    im = Image.open(dk.HERE / "shot.png").convert("RGB")
    if is_close_popup(im):
        return "close", None
    if in_stage(im):
        if diff(im, (44, 2, 96, 14), Image.open(dk.HERE / "tpl_phase.png").convert("RGB")) < 40:
            return "battle", None
        a = fork_arrow(im)
        if a:
            return "fork", a
        return "stage", None
    return "other", None


def main(steps=40, gap=3.0, idle_stop=4):
    idle = 0
    for i in range(steps):
        s, arg = classify()
        if s == "close":
            dk.tap(240, 670); idle = 0
        elif s == "fork":
            dk.tap(*arg); idle = 0
        elif s == "battle":
            dk.tap(240, 345); idle = 0  # tap a ki sphere: current character attacks
        elif s == "stage":
            dk.tap(130, 595); idle = 0
        else:
            idle += 1
            if idle >= idle_stop:
                print(i, "stop: not in stage", flush=True)
                break
            dk.tap(240, 400)  # result screens: tap to continue
        print(i, s, flush=True)
        time.sleep(gap)
    dk.shot()


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 40,
         float(sys.argv[2]) if len(sys.argv) > 2 else 3.0,
         int(sys.argv[3]) if len(sys.argv) > 3 else 4)
