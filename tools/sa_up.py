"""Super Attack level-up with same-card dupes (Character Growth > Training).

Assumes the Training list is open. usage:
  py -3.13 sa_up.py pick X Y      # open character at list pos, open partner picker, screenshot
  py -3.13 sa_up.py feed X Y      # tap dupe stack at X,Y in picker -> MAX -> OK -> screenshot
  py -3.13 sa_up.py go            # Confirm -> Begin -> OK warning -> skip -> back to list
Always check the picker screenshot: only feed the same card (100% Super ATK chance).

ทุกปุ่มยืนยัน (OK) แคปจอเช็กก่อนกดผ่าน auto.confirm_tap: กล่องยืนยันสองปุ่มต้องอยู่บนจอ,
คำเตือนที่อาจไม่ขึ้นจะข้ามไปถ้าไม่มี, ป๊อปอัป OK ปุ่มเดียวกดได้เว้นแต่เจอ Age Restriction
หรือกล่องสองปุ่ม; ไม่ผ่านจะหยุด แคปจอ confirm_stop.png และไม่กด (ห้ามใช้ EX medal เด็ดขาด).
"""
import sys, time
import dk, auto




def pick(x, y):
    dk.tap(x, y); time.sleep(4)
    dk.tap(85, 305); time.sleep(4)   # first Training Partner slot -> picker
    dk.shot()


def feed(x, y):
    dk.tap(x, y); time.sleep(1.5)    # stacked card -> Select Multiple dialog
    dk.tap(357, 405); time.sleep(1)  # MAX
    if not auto.confirm_tap(328, "ยืนยัน MAX คู่ฝึก"):
        return
    time.sleep(2)
    dk.shot()


def go():
    dk.tap(380, 542); time.sleep(3)  # Confirm
    dk.tap(368, 600); time.sleep(4)  # Begin
    if not auto.confirm_tap(328, "คำเตือนการ์ดหายาก", "optional"):
        return
    time.sleep(6)
    for _ in range(3):
        dk.tap(240, 400); time.sleep(2.5)
    if not auto.confirm_tap(240, "ยืนยันอัปเกรด Super ATK", "single", 463):
        return
    time.sleep(3)
    if not auto.confirm_tap(240, "ยืนยันช่องออร์บสกิล", "single", 457):
        return
    time.sleep(3)
    dk.tap(95, 600); time.sleep(4)   # back to list (tapping centre opens Training Items)
    dk.shot()


if __name__ == "__main__":
    c = sys.argv[1]
    if c == "pick":
        pick(float(sys.argv[2]), float(sys.argv[3]))
    elif c == "feed":
        feed(float(sys.argv[2]), float(sys.argv[3]))
    else:
        go()
