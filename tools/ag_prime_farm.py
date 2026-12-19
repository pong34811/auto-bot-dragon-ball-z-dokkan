"""Farm Prime Battle stage repeatedly (uses lead_farm battle/popup safety).
usage: py -3.13 ag_prime_farm.py RUNS [DIFF_Y]   (stage row is found by image match)
"""
import sys
import time
import dk, auto, screen, play_stage, lead_farm


def after_result_prime() -> bool:
    for _ in range(16):
        time.sleep(3)
        im = lead_farm.img()
        if lead_farm.on_prime_stage_list(im):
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
    return lead_farm.on_prime_stage_list(lead_farm.img())


def main(runs: int, diff_y: int = 165):
    for k in range(runs):
        im = lead_farm.img()
        if not lead_farm.on_prime_stage_list(im):
            if not after_result_prime():
                print(k, "stop: not on prime stage list", flush=True)
                return
            im = lead_farm.img()
        # The list can grow upward when a stage unlocks. Match the named stage in each fresh shot.
        stage_y = lead_farm.find_text_y(im, str(dk.HERE / "ag_stage_list_check.png"),
                                        (65, 230, 295, 254), (40, 190, 440, 620), y_offset=8)
        if stage_y is None:
            print(k, "stop: stage 3 title not found in screenshot", flush=True)
            return
        print(k, "verified stage 3 title; row", stage_y, flush=True)
        dk.tap(240, stage_y)
        time.sleep(5)
        im = lead_farm.img()
        stage_title_y = lead_farm.find_text_y(im, str(dk.HERE / "ag_event_stages.png"),
                                              (64, 96, 300, 121), (35, 70, 445, 170), y_offset=8)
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
    main(a[0], a[1] if len(a) > 1 else 192)
