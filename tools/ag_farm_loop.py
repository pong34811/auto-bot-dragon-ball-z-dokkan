"""Farm Pride-Staked stage 3 SUPER in batches (owner: antigravity).
Starts on the event stage list, stage row 3 at y=250, SUPER row y=168, Team from
previous clear. One Start tap, one retry only if the screen is still prep. Never
taps Continue/STA refill; unknown screens stop without tapping."""
import sys, time
from PIL import Image
from rapidocr_onnxruntime import RapidOCR
import dk, screen, play_stage, lead_farm

RUNS = int(sys.argv[1]) if len(sys.argv) > 1 else 4
STAGE_Y, DIFF_Y = 250, 168
LOG = 'D:/bot_dragon_ball_dokan/tools/ag_farm_loop.log'
ocr = RapidOCR()


def log(msg):
    print(msg, flush=True)
    with open(LOG, 'a', encoding='utf-8') as f:
        f.write(msg + '\n')


def ocr_lines(path):
    res, _ = ocr(path)
    return [t for _b, t, _c in res] if res else []


for k in range(RUNS):
    dk.tap(240, STAGE_Y); time.sleep(5)
    dk.tap(240, DIFF_Y); time.sleep(7)
    im = lead_farm.img()
    if not play_stage.on_prep(im):
        log(f"{k} STOP prep not found label={screen.safe_action(im)[0]}")
        sys.exit(2)
    dk.tap(385, 688); time.sleep(10)
    im = lead_farm.img()
    if play_stage.on_prep(im):
        time.sleep(3)
        dk.tap(385, 688); time.sleep(10)
        im = lead_farm.img()
        if play_stage.on_prep(im):
            log(f"{k} STOP still prep after Start retry")
            sys.exit(3)
    res = lead_farm.battle()
    log(f"{k} battle={res}")
    if res != 'clear':
        log(f"{k} STOP battle={res}")
        sys.exit(5)
    ok = lead_farm.after_result()
    log(f"{k} back={ok}")
    if not ok:
        log(f"{k} STOP not on list")
        sys.exit(4)
    p = f'D:/bot_dragon_ball_dokan/tools/ag_batch_{k}.png'
    dk.shot(p)
    lines = ocr_lines(p)
    log(f"{k} list: " + ' | '.join(x for x in lines if any(s in x for s in ('STA','Awakened','SUPER','PRIDE','Clear','240%','Team'))))
log('DONE batch')