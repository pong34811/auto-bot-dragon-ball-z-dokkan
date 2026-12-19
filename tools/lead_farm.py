"""Farm one event stage repeatedly (owner: claude).
usage: py -3.13 lead_farm.py RUNS [DIFF_Y] [STAGE_Y]
Start on the event stage list (one row at STAGE_Y). Each run: stage row -> difficulty row
(DIFF_Y, Z-HARD=168) -> prep screen (team already selected in game) -> Start -> battle.
Battle: auto.py; when it idles on a cut-scene/K.O. screen with the yellow 'next' arrow at
(455,662) it taps once to advance. Defeat: play_stage.give_up() (No -> Give Up, never a
Dragon Stone). Unknown screen: stop, no tap.
"""
import sys, time
from PIL import Image
import dk, auto, screen, play_stage, band

_shot = dk.shot


def _safe_shot(*a, **k):
    """adb screencap sometimes returns a broken PNG: retry instead of crashing the run.

    WsaFrozenError (WSA/adb ตายจริง) ต้องส่งต่อทันที ไม่ลองซ้ำ 20 รอบจนรอเกือบ 20 นาที."""
    for i in range(20):
        try:
            return _shot(*a, **k)
        except dk.WsaFrozenError:
            raise
        except (Exception, SystemExit) as e:
            print("shot retry:", type(e).__name__, flush=True)
            time.sleep(2)
    return _shot(*a, **k)



def single_ok(im):
    """First-clear stage result: only one orange OK at the bottom centre, no 'Attempt Again'."""
    r, g, b = im.getpixel((280, 677))
    r2, g2, b2 = im.getpixel((200, 677))      # 'Attempt Again' would make this red
    sides = [im.getpixel(p) for p in ((100, 677), (380, 677))]
    return (r > 220 and 100 < g < 150 and b < 60 and r2 > 220 and g2 > 100
            and all(max(c) < 140 for c in sides))


_classify = auto.classify_image


def _classify_image(im):
    if auto.age_restriction(im):  # before single_ok: never tap OK/Cancel/Open on the age check
        return "age_restriction", None
    if single_ok(im):
        return "close", (240, 677)
    return _classify(im)


auto.classify_image = _classify_image


def img():
    _safe_shot()
    return Image.open(dk.HERE / "shot.png").convert("RGB")


def on_prime_stage_list(im):
    """Recognize the Prime Battle stage list even when screen.py misses its template."""
    r, g, b = im.getpixel((260, 620))
    r2, g2, b2 = im.getpixel((95, 610))
    return r > 200 and 80 < g < 180 and b < 45 and min(r2, g2, b2) > 200


def find_text_y(im, ref_path, crop, search, y_offset=0, threshold=0.93):
    """หาแถวด่านจากภาพตัวอย่าง (ref_path) ในภาพจอสด; คืน y ที่ควรแตะ หรือ None ถ้าไม่เจอ.

    y_offset ปรับจุดแตะให้ตรงตัวอักษร (แต่ละภาพตัวอย่างต่างกัน). cv2/himport หยิบเอา
    ตอนใช้จริง จึงไม่ทำให้ lead_farm ต้องมี cv2 ติดตั้งตอน import."""
    import cv2
    import numpy as np
    from PIL import Image
    ref = cv2.cvtColor(np.array(Image.open(ref_path).convert("RGB")), cv2.COLOR_RGB2GRAY)
    x1, y1, x2, y2 = crop
    tpl = ref[y1:y2, x1:x2]
    live = cv2.cvtColor(np.array(im.convert("RGB")), cv2.COLOR_RGB2GRAY)
    sx1, sy1, sx2, sy2 = search
    scores = cv2.matchTemplate(live[sy1:sy2, sx1:sx2], tpl, cv2.TM_CCOEFF_NORMED)
    _, score, _, pt = cv2.minMaxLoc(scores)
    if score < threshold:
        return None
    return sy1 + pt[1] + tpl.shape[0] // 2 + y_offset


def next_arrow(im):
    """Yellow 'tap to continue' arrow: cut-scenes/K.O. (455,662) or Battle Results (421,697)."""
    for x, ys in ((455, range(640, 690, 2)), (421, range(680, 714, 2))):  # arrow bobs up/down
        for y in ys:
            r, g, b = im.getpixel((x, y))
            r3, g3, b3 = im.getpixel((x - 25, y))   # the arrow is small: its left side is not yellow
            if r > 160 and g > 140 and b < 60 and abs(r - g) < 45 and not (r3 > 140 and g3 > 110 and b3 < 80):
                return True
    # same Battle Results arrow dimmed by a link-skill level-up overlay
    r, g, b = im.getpixel((421, 700))
    r2, g2, b2 = im.getpixel((300, 20))
    if 35 < r < 80 and abs(r - g) < 10 and b < 8 and r2 < 10 and g2 > 20 and b2 < 10:
        return True
    # notice banner ('You are now RANK N', 'Clear Reward'): dark band ending in a bright
    # full-width line (cyan or yellow) around y=444-448
    def bright(c):
        return max(c) > 200 and min(c) < 20
    for y in range(440, 452, 2):
        row = [im.getpixel((x, y)) for x in (40, 240, 440)]
        above = [im.getpixel((x, y - 8)) for x in (40, 240, 440)]
        if all(bright(c) for c in row) and all(sum(c) < 40 for c in above):
            return True
    return False


def battle():
    """Return 'clear', 'lost' or 'stuck'."""
    for _ in range(40):
        auto.main(250, 2.5, 12)
        if auto.LAST == "result":
            return "clear"
        im = img()
        label = screen.safe_action(im)[0]
        if label == "age_restriction":
            return "stuck"  # before any tap below: never tap on the age check
        if label == "event_stage_list" or on_prime_stage_list(im):
            return "clear"
        # กล่องสองปุ่ม (Continue? / Give Up?) ต้องเช็กก่อน band/next_arrow และเรียกครั้งเดียว:
        # กันติดลูป Continue?↔Give Up? จนเผลอกดขวาเสีย Dragon Stone
        y = auto.two_button_dialog(im)
        if y:
            play_stage.give_up(); return "lost"
        # Rank-up / clear-reward banners can appear before the battle flow is settled.
        # TROUBLESHOOTING.md documents the centre tap for these known dark-band notices.
        if band.band(im):
            dk.tap(240, 400); time.sleep(3); continue
        if next_arrow(im):
            dk.tap(240, 400); time.sleep(3); continue
        return "stuck"
    return "stuck"


def after_result():
    for _ in range(10):
        time.sleep(3)
        im = img()
        label, tap = screen.safe_action(im)
        if label == "age_restriction":
            return False  # before next_arrow/single_ok taps below
        if label == "event_stage_list" or on_prime_stage_list(im):
            return True
        if tap and label in ("stage_result", "dokkan_pass_popup", "ok_popup", "clear_reward",
                             "friend_request"):
            dk.tap(*tap); continue
        if next_arrow(im):
            dk.tap(240, 400); continue
        if single_ok(im):
            dk.tap(240, 677); continue
        return label == "event_stage_list" or on_prime_stage_list(im)
    return False


def main(runs, diff_y=168, stage_y=250):
    for k in range(runs):
        dk.tap(240, stage_y); time.sleep(5)
        dk.tap(240, diff_y); time.sleep(7)
        im = img()
        if not play_stage.on_prep(im):
            print(k, "stop: prep screen not found", flush=True); return
        dk.tap(385, 688); time.sleep(14)
        im = img()
        if auto.two_button_dialog(im) or play_stage.on_prep(im):
            if auto.two_button_dialog(im):
                dk.tap(150, auto.two_button_dialog(im))
            print(k, "stop: out of STA", flush=True); return
        res = battle()
        print(k, res, flush=True)
        if res != "clear":
            return
        if not after_result():
            print(k, "stop: not back on stage list", flush=True); return


if __name__ == "__main__":
    a = [int(v) for v in sys.argv[1:]]
    main(a[0], a[1] if len(a) > 1 else 168, a[2] if len(a) > 2 else 250)
