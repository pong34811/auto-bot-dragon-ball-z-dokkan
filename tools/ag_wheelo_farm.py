"""Farm Wheelo Prime Battle stage 3 'Sinister Genius Scientist' SUPER (25 STA).
usage: py -3.13 ag_wheelo_farm.py RUNS
Start on the event stage list (Return of the Sinister Scientist). Each run verifies
the stage-3 title in a fresh screenshot before tapping (list rows shift on unlock),
verifies the difficulty-screen header, then Start! at (355,685) on the Prime Battle
prep screen. Team/supporter are whatever the game has selected: this script never
taps team tabs. Out-of-STA is declared only on the refill dialog or STA < 25 read
from the top bar. Unknown screens stop without tapping. Never Continue/refill/EX.
References: dw156_event_list.png (stage 3 title), dw155_stage2_select.png (header).
"""
import sys, time
import dk, auto, screen, play_stage, lead_farm

def one_run(k):
    im = lead_farm.img()
    if screen.safe_action(im)[0] != "event_stage_list" and not lead_farm.on_prime_stage_list(im):
        if not lead_farm.after_result():
            print(k, "stop: not on event stage list", flush=True); return False
        im = lead_farm.img()
    y = lead_farm.find_text_y(im, str(dk.HERE / "dw156_event_list.png"), (66, 232, 282, 256), (40, 190, 440, 620), y_offset=0)
    if y is None:
        print(k, "stop: stage 3 title not found", flush=True); return False
    print(k, "stage3 row", y, flush=True)
    dk.tap(200, y); time.sleep(5)
    im = lead_farm.img()
    if lead_farm.find_text_y(im, str(dk.HERE / "dw155_stage2_select.png"), (63, 91, 230, 115), (35, 70, 445, 170), y_offset=0) is None:
        print(k, "stop: difficulty header not verified", flush=True); return False
    dk.tap(240, 168); time.sleep(7)  # SUPER row (25 STA), per dw155 OCR y158-175
    for _ in range(6):
        im = lead_farm.img()
        if play_stage.on_prep(im):
            break
        time.sleep(2)
    else:
        print(k, "stop: prep screen not found", flush=True); return False
    dk.shot(dk.HERE / f"ag_wheelo_prep_{k}.png")  # controller reads Bonus Drop %/STA/team here
    dk.tap(355, 685); time.sleep(14)  # Start! red button on this prep layout (dw166)
    im = lead_farm.img()
    dialog_y = auto.two_button_dialog(im)
    if dialog_y:  # refill/confirm dialog: Cancel, never spend
        dk.tap(150, dialog_y); time.sleep(2)
        print(k, "stop: dialog on Start (out of STA?)", flush=True); return False
    if play_stage.on_prep(im):  # one retry, then stop; caller checks STA < 25 in the shot
        dk.tap(355, 685); time.sleep(10)
        im = lead_farm.img()
        if play_stage.on_prep(im):
            print(k, "stop: still prep after Start retry; check STA in shot", flush=True); return False
    res = lead_farm.battle()
    print(k, "battle", res, flush=True)
    if res != "clear":
        return False
    if not lead_farm.after_result():
        print(k, "stop: not back on stage list", flush=True); return False
    dk.shot(dk.HERE / f"ag_wheelo_list_{k}.png")
    return True


if __name__ == "__main__":
    runs = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    for k in range(runs):
        if not one_run(k):
            sys.exit(1)
    print("DONE", runs, "runs", flush=True)

