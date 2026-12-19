"""Play chosen stage numbers of the open saga's stage list on a chosen difficulty row.
usage: py -3.13 saga_stages.py TOP DIFF_Y N [N ...]
  TOP     highest stage number in this saga's list (list shows newest at the top)
  DIFF_Y  168 = NORMAL row, 300 = Z-HARD row
Start on the saga's stage list. Rows are 127 px apart; a slow 254 px swipe moves exactly 2 rows.
"""
import sys, time
import dk, play_stage, story_run

ROW0, ROW_H = 190, 127


def to_top():
    for _ in range(3):
        dk.swipe(240, 200, 240, 600, 500); time.sleep(1)
    time.sleep(2)


def open_stage(top, n):
    to_top()
    max_sw = max(0, (top - 4 + 1) // 2)         # list cannot scroll past its last 4 rows
    sw = min((top - n) // 2, max_sw)
    for _ in range(sw):
        dk.swipe(240, 560, 240, 306, 2500); time.sleep(2)
    idx = (top - 2 * sw) - n
    dk.tap(240, ROW0 + ROW_H * idx); time.sleep(5)
    return story_run.screen() == "difficulty"


def main(top, diff_y, stages):
    for n in stages:
        if not story_run.back_to_list():
            print(n, "stop: not on the stage list", flush=True); return
        if not open_stage(top, n):
            print(n, "stop: difficulty screen did not open", flush=True); return
        dk.shot(dk.HERE / f"stage_{n}.png")      # proof of which stage was opened
        if not play_stage.run(diff_y):
            print(n, "stop: stage not cleared (defeat/out of STA/unknown)", flush=True); return
        print(n, "played", flush=True)
    story_run.back_to_list()


if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]), [int(a) for a in sys.argv[3:]])
