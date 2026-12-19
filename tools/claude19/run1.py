"""run1.py OUT x y wait [x y wait ...]: tap the given path (ends on team screen), press Start!, watch until done.
Prints result, cleared flag, seconds. Stops on DIALOG/AGE/LOST (no answer is given)."""
import sys, io, time, contextlib
sys.path.insert(0, r"D:\bot_dragon_ball_dokan\tools\claude19"); sys.path.insert(0, r"D:\bot_dragon_ball_dokan\tools")
import w, dk, story_loop
out = sys.argv[1]; a = list(map(float, sys.argv[2:]))
with contextlib.redirect_stdout(io.StringIO()):
    for i in range(0, len(a), 3):
        dk.tap(a[i], a[i + 1]); time.sleep(a[i + 2])
    # Start! only when the team screen's red Start button is visible at (385,688); allow load time
    for _ in range(5):
        pre = w.img(); pre.save(dk.HERE / "claude19" / f"{out}_team.png")
        p = [pre.getpixel(q) for q in ((345, 695), (420, 700), (345, 680))]
        ok = all(c[0] > 200 and c[1] < 100 and c[2] < 100 for c in p)
        if ok: break
        time.sleep(2)
    if ok:
        dk.tap(385, 688); time.sleep(5)
        t0, r, c = time.time(), "RUNNING", False
        BACK = w.Image.open(dk.HERE / "claude19" / "tpl_back3.png").convert("RGB")
        while time.time() - t0 < 900 and r in ("RUNNING", "CLEARED"):
            r = w.watch(15)
            if r not in ("RUNNING", "CLEARED"):  # AGE/DIALOG: หยุดก่อนจะแตะทับ popup อื่น
                break
            c |= r == "CLEARED"
            im = w.img()
            if any(story_loop.mission(im.crop((0, d, 480, 720 + d))) for d in (0, 1)):
                dk.tap(240, 597); time.sleep(3); c = True; r = "RUNNING"; continue
            if c and w.auto.diff(im, (60, 595, 140, 625), BACK) < 8:
                r = "BACK_ON_MENU"; break
        w.img().save(dk.HERE / "claude19" / f"{out}.png")
if not ok:
    print("NO_START", p)
else:
    print(r, "cleared" if c else "NO CLEAR", int(time.time() - t0))
