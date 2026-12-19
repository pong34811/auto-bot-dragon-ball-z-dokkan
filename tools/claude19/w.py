"""Helper: w.py watch SECONDS OUT | seq x y wait [x y wait ...] OUT. One short chunk per call.
Watch prints RUNNING (time used up), CLEARED, LOST, or IDLE (same unknown screen ~12 s; no tap)."""
import sys, io, time, contextlib, hashlib
sys.path.insert(0, r"D:\bot_dragon_ball_dokan\tools")
from PIL import Image
import dk, play_stage, story_auto, auto; seen = []

def img():  # right-monitor window is 721 px high; band() and templates need exactly 480x720
    for _ in range(4):  # a half-written shot.png raises UnidentifiedImageError: retake it
        dk.shot()
        try:
            return Image.open(dk.HERE / "shot.png").convert("RGB")
        except Exception:
            time.sleep(2)
    dk.shot()
    return Image.open(dk.HERE / "shot.png").convert("RGB")
DETAIL = Image.open(dk.HERE / "claude19/tpl_detail_back.png").convert("RGB")
BRES = Image.open(dk.HERE / "claude19/tpl_bres.png").convert("RGB")
LIST = Image.open(dk.HERE / "claude19/tpl_mission_btn.png").convert("RGB")
PHASE = Image.open(dk.HERE / "tpl_phase.png").convert("RGB")

def action(im):  # top UI lines up at offset 0, bottom UI at offset 1
    r = [story_auto.safe_action(im.crop((0, d, 480, 720 + d))) for d in (0, 1)]
    for lab in ("age_restriction", "dialog_cancel_ok"):  # the cautious label wins
        for x in r:
            if x[0] == lab: return x
    return next((x for x in r if x[1]), r[0])

def watch(limit):
    t0, last, still = time.time(), None, time.time()
    while time.time() - t0 < limit:
        im = img()
        if auto.diff(im, (350, 604, 415, 624), LIST) < 10:
            return "ON_LIST"
        label, tap = action(im)
        if label == "age_restriction":
            return "AGE"
        if label == "dialog_cancel_ok":
            return "DIALOG"          # a person/agent looks before any answer
        if label == "stage_result" and tap:
            dk.tap(*tap); time.sleep(3)
            for _ in range(6):
                label, tap = action(img())
                if label in ("stage_result", "friend_request") or play_stage._known_popup(label, tap):
                    dk.tap(*tap); time.sleep(2)
                else:
                    break
            return "CLEARED"
        if tap:
            dk.tap(*tap); time.sleep(1.5); still = time.time(); continue
        if auto.diff(im, (50, 675, 145, 705), DETAIL) < 12:  # character detail panel -> back
            dk.tap(96, 688); time.sleep(1); continue
        if auto.diff(im, (70, 18, 210, 42), BRES) < 25:      # Battle Results / Link Skill Level
            dk.tap(240, 400); still = time.time(); time.sleep(1); continue
        c = [auto.classify_image(im.crop((0, d, 480, 720 + d))) for d in (1, 0)]
        s, arg = next((x for k in ("battle", "fork", "stage") for x in c if x[0] == k), ("other", None))
        phase = min(auto.diff(im, (44, 2 + d, 96, 14 + d), PHASE) for d in (-1, 0, 1))
        r, g, b = im.getpixel((110, 596))
        o = lambda p: p[0] > 230 and 100 < p[1] < 210 and p[2] < 120
        if sum(o(im.getpixel(p)) for p in ((105, 600), (220, 582), (325, 568))) == 3:
            s = "stage"  # three orange movement cards: the board, whatever the header says
        elif s == "stage" and (phase < 55 or not (r > 230 and 120 < g < 200 and b < 60)):
            s = "battle" if phase < 55 else "other"  # no movement card and no PHASE bar: wait
        if s in ("battle", "fork", "stage"):
            dk.tap(*{"battle": (240, 345), "stage": (130, 595)}.get(s, arg))
            seen.append(s); still = time.time(); time.sleep(1); continue
        h = hashlib.md5(im.resize((60, 90)).tobytes()).hexdigest()
        if h != last:
            last = h
        elif time.time() - still > 25:
            return "IDLE"
        time.sleep(1.5)
    return "RUNNING"

if __name__ == "__main__":
    cmd, out = sys.argv[1], sys.argv[-1]
    with contextlib.redirect_stdout(io.StringIO()):
        if cmd == "watch":
            r = watch(int(sys.argv[2]))
        else:
            a = list(map(float, sys.argv[2:-1]))
            for i in range(0, len(a), 3):
                dk.tap(a[i], a[i+1]); time.sleep(a[i+2])
            r = "ok"
        dk.shot(rf"D:\bot_dragon_ball_dokan\tools\claude19\{out}.png")
    print(r, {k: seen.count(k) for k in set(seen)})








