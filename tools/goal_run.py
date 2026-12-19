"""Clear GOAL-board story missions via the mission's 'Attempt' button (Z-Hard row).
usage: py -3.13 goal_run.py X,Y [X,Y ...]     mission tile centres on the open board
Each: Home -> board -> tile -> Attempt -> (difficulty screen) -> play_stage Z-Hard.
Read each mission's text first: these Beginner GOAL missions require Z-HARD.
"""
import sys, time
import dk, play_stage, story_run


def open_board():
    dk.tap(77, 690); time.sleep(6)       # Home
    dk.tap(35, 390); time.sleep(6)       # Beginner panel board


def attempt(x, y):
    open_board()
    dk.tap(x, y); time.sleep(3)
    dk.tap(328, 587); time.sleep(8)      # Attempt
    if story_run.screen() != "difficulty":
        print(x, y, "stop: Attempt did not open a difficulty screen", flush=True)
        return False
    if not play_stage.run(300):          # second row = Z-HARD; หยุดเมื่อไม่ผ่าน
        print(x, y, "stop: stage not cleared", flush=True); return False
    print(x, y, "played", flush=True)
    return True


if __name__ == "__main__":
    for a in sys.argv[1:]:
        x, y = map(int, a.split(","))
        if not attempt(x, y):
            break
    open_board(); dk.shot()
