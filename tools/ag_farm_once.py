"""Continue the Pride-Staked farm from the prep screen (one round + result).
Owner: antigravity. Never taps blind: requires the prep screen, then one Start tap.
usage: py -3.13 ag_farm_once.py
"""
import sys, time
from PIL import Image
import auto, dk, screen, play_stage, lead_farm

LOG = dk.HERE / "ag_farm_once.log"


def log(msg):
    print(msg, flush=True)
    with open(LOG, 'a', encoding='utf-8') as f:
        f.write(msg + '\n')


def main():
    im = lead_farm.img()
    log(f"start label={screen.safe_action(im)[0]} prep={play_stage.on_prep(im)}")
    if not play_stage.on_prep(im):
        log('STOP: not on prep, no tap')
        sys.exit(2)

    dk.tap(385, 688)  # Start! once
    time.sleep(10)
    im = lead_farm.img()
    log(f"after start label={screen.safe_action(im)[0]} prep={play_stage.on_prep(im)}")
    if play_stage.on_prep(im):
        log('STOP: still prep after one Start tap, no retry')
        sys.exit(3)
    # หลัง Start: ถ้ามีกล่องสองปุ่ม (เช่น เติม STA ด้วยเพชร) ให้กด Cancel แล้วหยุด ไม่เติม
    y = auto.two_button_dialog(im)
    if y:
        dk.tap(150, y); time.sleep(2)
        log(f"STOP two-button dialog after Start: Cancel (150,{y}) แล้วหยุด, ไม่เติม STA")
        sys.exit(3)

    res = lead_farm.battle()
    log(f"battle={res}")
    if res != 'clear':
        log('STOP: battle not clear')
        sys.exit(5)

    ok = lead_farm.after_result()
    log(f"back on list={ok}")
    if not ok:
        log('STOP: not back on list')
        sys.exit(4)

    dk.shot(dk.HERE / "ag_after_round.png")
    log('DONE one round')


if __name__ == "__main__":
    main()
