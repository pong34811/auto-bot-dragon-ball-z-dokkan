"""Play a list of story runs back to back, stop at the first LOST/STOP.
usage: py -3.13 story_loop.py TEAM STAGE_Y:DIFF_Y [STAGE_Y:DIFF_Y ...]
"""
import sys, os, time, subprocess
from PIL import Image, ImageChops, ImageStat
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import story_auto, screen, dk, play_stage, auto

T_OK = Image.open(os.path.join(HERE, "tpl_mission_ok.png")).convert("RGB")
T_DONE = Image.open(os.path.join(HERE, "tpl_mission_completed.png")).convert("RGB")


def diff(im, box, t):
    return sum(ImageStat.Stat(ImageChops.difference(im.crop(box), t)).mean) / 3


def mission(im):
    return diff(im, (160, 575, 320, 620), T_OK) < 25 and diff(im, (130, 168, 350, 192), T_DONE) < 35


_prev = story_auto.safe_action


def safe_action(im):
    label, tap = _prev(im)
    if label == "other" and mission(im.convert("RGB")):
        return "ok_popup", (240, 597)
    return label, tap


story_auto.safe_action = safe_action
screen.safe_action = safe_action


def start(stage_y, diff_y, team):
    dk.tap(240, stage_y); time.sleep(5)
    dk.tap(240, diff_y); time.sleep(6)
    dk.tap(240, 168); time.sleep(6)
    dk.tap(play_stage.TEAM_X[team], 180); time.sleep(2)
    dk.tap(385, 688); time.sleep(14)
    im = play_stage.img()
    if screen.safe_action(im)[0] == "age_restriction":
        return False  # user must verify age via Open; watch()/cli() stop here, no tap
    y = auto.two_button_dialog(im)
    if y or play_stage.on_prep(im):
        if y: dk.tap(150, y)
        return False
    return True


def cli():
    try:
        team = int(sys.argv[1])
        for i, pair in enumerate(sys.argv[2:]):
            s, d = map(int, pair.split(":"))
            if not start(s, d, team):
                print(f"RUN {i} {pair}: STOP cannot start", flush=True); break
            r = story_auto.watch()
            time.sleep(4)
            for _ in range(5):  # trailing popups back to the list
                label, tap = safe_action(play_stage.img())
                if tap and label in ("ok_popup", "clear_reward", "friend_request", "stage_result", "dokkan_pass_popup"):
                    dk.tap(*tap); time.sleep(4)
                else:
                    break
            print(f"RUN {i} {pair}: {r}", flush=True)
            if r != "CLEARED":
                break
        dk.shot()
    except (dk.WsaFrozenError, subprocess.TimeoutExpired):
        print("STOP WSA_FROZEN", flush=True)  # WSA/adb frozen: exit without tapping anything else


if __name__ == "__main__":
    cli()
