"""chain.py MAX PREFIX: clear the NEW top stage of a Tale list, one after another.
Stops on anything unexpected: no NEW badge, wrong rows, dialog, age, idle, timeout, or the same stage still on top (= not cleared)."""
import sys, io, time, contextlib
sys.path.insert(0, r"D:\bot_dragon_ball_dokan\tools\claude19")
import w, dk
from PIL import ImageChops, ImageStat
n, pre = int(sys.argv[1]), sys.argv[2]
red = lambda p: p[0] > 130 and p[1] < 70 and p[2] < 70
def on_list(im): return w.auto.diff(im, (350, 604, 415, 624), w.LIST) < 10
def title(im): return im.crop((66, 232, 400, 256))
def quiet(f, *a):
    with contextlib.redirect_stdout(io.StringIO()): return f(*a)
def say(*a): print(time.strftime("%H:%M:%S"), *a, flush=True)
for k in range(n):
    im = quiet(w.img)
    if not on_list(im): say("STOP not on list"); break
    if sum(red(p) for p in im.crop((60, 208, 125, 224)).getdata()) < 60: say("STOP no NEW stage"); break
    before = title(im)
    quiet(dk.tap, 240, 260); time.sleep(3); im = quiet(w.img)
    y = next((y for y in (298, 170) if red(im.getpixel((200, y + (-14 if y == 298 else -16))))), None)
    if y is None: im.save(dk.HERE / f"claude19/{pre}_stop.png"); say("STOP no Z-HARD row"); break
    quiet(dk.tap, 240, y); time.sleep(4); quiet(dk.tap, 385, 688); time.sleep(5)
    t0, r, cleared = time.time(), "RUNNING", False
    while time.time() - t0 < 300 and r in ("RUNNING", "CLEARED"):
        r = quiet(w.watch, 60); cleared |= r == "CLEARED"
    im = quiet(w.img); im.save(dk.HERE / f"claude19/{pre}{k+1}.png")
    same = sum(ImageStat.Stat(ImageChops.difference(before, title(im))).mean) < 6
    say(k + 1, r, "cleared" if cleared else "NO CLEAR SEEN", f"{time.time()-t0:.0f}s", "same title" if same else "")
    if r != "ON_LIST" or not cleared or same: say("STOP check screen"); break
    time.sleep(2)
else: say("DONE max")
