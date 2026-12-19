"""Watch a stage that runs on the game's own Auto Map + Auto Battle.
usage: py -3.13 story_auto.py [STAGE_Y DIFF_Y [TEAM]]   (no args = stage already running)
Only taps known screens: band popups / clear reward / KO / skip -> their tap,
stage result -> OK, two-button dialog -> defeat flow (No, then Give Up OK; never a Stone).
Board and battle are left to the game. Prints CLEARED / LOST / STOP.
"""
import sys, time, hashlib, subprocess
import dk, screen, play_stage, auto
sys.path.insert(0, str(dk.HERE))
from band import band

_orig = screen.safe_action


def safe_action(im):
    label, tap = _orig(im)
    if label == "other" and band(im):
        return "clear_reward", (240, 400)
    return label, tap


screen.safe_action = safe_action


def watch(limit_s=1500):
    t0 = time.time(); last = None; still = 0
    while time.time() - t0 < limit_s:
        im = play_stage.img()
        h = hashlib.md5(im.resize((60, 90)).tobytes()).hexdigest()
        still = still + 1 if h == last else 0
        last = h
        label, tap = safe_action(im)
        if label == "age_restriction":
            return "STOP"  # user must verify age via Open; never tap Cancel/Open here
        if label == "stage_result" and tap:
            dk.tap(*tap); time.sleep(4)
            for _ in range(8):  # post-result popups
                im = play_stage.img()
                label, tap = safe_action(im)
                if label in ("stage_result", "friend_request") or play_stage._known_popup(label, tap):
                    dk.tap(*tap); time.sleep(3)
                else:
                    break
            return "CLEARED"
        if label == "friend_request":
            dk.tap(*tap); time.sleep(3); continue
        if label == "dialog_cancel_ok":
            play_stage.give_up()
            return "LOST"
        if tap and label in ("clear_reward", "ko_transition", "cutscene_skip",
                             "dokkan_pass_popup", "ok_popup"):
            dk.tap(*tap); time.sleep(3); continue
        if still >= 40:   # ~3 min frozen on an unknown screen
            return "STOP"
        time.sleep(4)
    return "STOP"


def cli():
    try:
        if len(sys.argv) > 2:
            team = int(sys.argv[3]) if len(sys.argv) > 3 else 2  # チーム 4 ว่างเปล่า เลือกทีม 2 เป็นค่าเริ่มต้น
            dk.tap(240, int(sys.argv[1])); time.sleep(5)
            dk.tap(240, int(sys.argv[2])); time.sleep(6)
            dk.tap(240, 168); time.sleep(6)
            dk.tap(play_stage.TEAM_X[team], 180); time.sleep(2)
            dk.tap(385, 688); time.sleep(14)
            im = play_stage.img()
            if auto.two_button_dialog(im) or play_stage.on_prep(im):
                y = auto.two_button_dialog(im)
                if y: dk.tap(150, y)
                print("STOP: out of STA or cannot start", flush=True); sys.exit()
        print(watch(), flush=True)
        dk.shot()
    except (dk.WsaFrozenError, subprocess.TimeoutExpired):
        print("STOP WSA_FROZEN", flush=True)  # WSA/adb frozen: exit without tapping anything else


if __name__ == "__main__":
    cli()
