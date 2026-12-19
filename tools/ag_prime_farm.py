"""Farm Prime Battle stage repeatedly (uses lead_farm battle/popup safety).
usage: py -3.13 ag_prime_farm.py RUNS [DIFF_Y] [STAGE_Y]
"""
import sys
import time
from PIL import Image
import cv2
import numpy as np
import dk, auto, screen, play_stage, lead_farm


def on_prime_stage_list(im: Image.Image) -> bool:
    r, g, b = im.getpixel((260, 620))     # orange Dragon Stone button
    r2, g2, b2 = im.getpixel((95, 610))    # white <<< back arrow
    return r > 200 and 80 < g < 180 and b < 45 and min(r2, g2, b2) > 200


def find_text_y(im: Image.Image, reference_path: str, crop: tuple, search: tuple,
                threshold: float = 0.93):
    """Locate a known stage title in the fresh screenshot; return its row click y or None."""
    ref = cv2.cvtColor(np.array(Image.open(reference_path).convert("RGB")), cv2.COLOR_RGB2GRAY)
    x1, y1, x2, y2 = crop
    template = ref[y1:y2, x1:x2]
    live = cv2.cvtColor(np.array(im.convert("RGB")), cv2.COLOR_RGB2GRAY)
    sx1, sy1, sx2, sy2 = search
    region = live[sy1:sy2, sx1:sx2]
    scores = cv2.matchTemplate(region, template, cv2.TM_CCOEFF_NORMED)
    _, score, _, point = cv2.minMaxLoc(scores)
    if score < threshold:
        return None
    return sy1 + point[1] + template.shape[0] // 2 + 8


def after_result_prime() -> bool:
    for _ in range(16):
        time.sleep(3)
        im = lead_farm.img()
        if on_prime_stage_list(im):
            return True
        label, tap = screen.safe_action(im)
        if tap and label in ("stage_result", "dokkan_pass_popup", "ok_popup", "clear_reward", "friend_request"):
            dk.tap(*tap)
            continue
        if lead_farm.next_arrow(im):
            dk.tap(240, 400)
            continue
        if lead_farm.single_ok(im):
            dk.tap(240, 677)
            continue
    return on_prime_stage_list(lead_farm.img())


def main(runs: int, diff_y: int = 165, stage_y: int = 250):
    for k in range(runs):
        im = lead_farm.img()
        if not on_prime_stage_list(im):
            if not after_result_prime():
                print(k, "stop: not on prime stage list", flush=True)
                return
            im = lead_farm.img()
        # The list can grow upward when a stage unlocks. Match the named stage in each fresh shot.
        stage_y = find_text_y(im, str(dk.HERE / "ag_stage_list_check.png"),
                              (65, 230, 295, 254), (40, 190, 440, 620))
        if stage_y is None:
            print(k, "stop: stage 3 title not found in screenshot", flush=True)
            return
        print(k, "verified stage 3 title; row", stage_y, flush=True)
        dk.tap(240, stage_y)
        time.sleep(5)
        im = lead_farm.img()
        stage_title_y = find_text_y(im, str(dk.HERE / "ag_event_stages.png"),
                                    (64, 96, 300, 121), (35, 70, 445, 170))
        if stage_title_y is None:
            print(k, "stop: Awakened Saiyan Blood title not verified", flush=True)
            return
        dk.tap(240, diff_y)
        for _ in range(6):
            time.sleep(2)
            im = lead_farm.img()
            if play_stage.on_prep(im):
                break
        else:
            print(k, "stop: prep screen not found", flush=True)
            return
        # Explicitly choose the requested safe team on every run.
        dk.tap(258, 178)
        time.sleep(2)
        im = lead_farm.img()
        if im.getpixel((258, 178))[2] < 120:
            print(k, "stop: team 4 selection not verified", flush=True)
            return
        dk.tap(385, 688)
        time.sleep(14)
        im = lead_farm.img()
        if auto.two_button_dialog(im) or play_stage.on_prep(im):
            y = auto.two_button_dialog(im)
            if y:
                dk.tap(150, y)
            print(k, "stop: out of STA", flush=True)
            return
        res = lead_farm.battle()
        print(k, res, flush=True)
        if res != "clear":
            return
        if not after_result_prime():
            print(k, "stop: not back on stage list", flush=True)
            return
        print(k, "settled", flush=True)


if __name__ == "__main__":
    a = [int(v) for v in sys.argv[1:]]
    main(a[0], a[1] if len(a) > 1 else 192, a[2] if len(a) > 2 else 400)
