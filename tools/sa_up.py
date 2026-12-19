"""Super Attack level-up with same-card dupes (Character Growth > Training).

Assumes the Training list is open. usage:
  py -3.13 sa_up.py pick X Y      # open character at list pos, open partner picker, screenshot
  py -3.13 sa_up.py feed X Y      # tap dupe stack at X,Y in picker -> MAX -> OK -> screenshot
  py -3.13 sa_up.py go            # Confirm -> Begin -> OK warning -> skip -> back to list
Always check the picker screenshot: only feed the same card (100% Super ATK chance).

ทุกปุ่มยืนยัน (OK) จะแคปจอเช็กก่อนกด: ถ้าเจอ Age Restriction หรือจอไม่ใช่กล่อง
ยืนยันสองปุ่ม จะหยุด แคปจอ confirm_stop.png และไม่กด (กันการ์ด SSR/UR โดนกิน,
ห้ามใช้ EX medal เด็ดขาด).
"""
import sys, time
from PIL import Image
import dk, screen


def img():
    dk.shot()
    return Image.open(dk.HERE / "shot.png").convert("RGB")


def _confirm_ok(im, x, y, what):
    """แคปจอแล้วเช็กก่อนกดยืนยัน: Age Restriction หรือจอไม่ใช่กล่องยืนยันสองปุ่ม
    -> หยุด แคปจอ confirm_stop.png, ไม่กด. คืน True ถ้ากดได้."""
    label, _ = screen.safe_action(im)
    if label == "age_restriction" or label not in ("dialog_cancel_ok", "friend_request"):
        dk.shot(dk.HERE / "confirm_stop.png")
        print(f"stop: ก่อนกดยืนยัน{what} จอไม่ปลอดภัย ({label}), ไม่กด", flush=True)
        return False
    dk.tap(x, y)
    return True


def pick(x, y):
    dk.tap(x, y); time.sleep(4)
    dk.tap(85, 305); time.sleep(4)   # first Training Partner slot -> picker
    dk.shot()


def feed(x, y):
    dk.tap(x, y); time.sleep(1.5)    # stacked card -> Select Multiple dialog
    dk.tap(357, 405); time.sleep(1)  # MAX
    im = img()
    if not _confirm_ok(im, 328, 463, "ยืนยัน MAX คู่ฝึก"):
        return
    time.sleep(2)
    dk.shot()


def go():
    dk.tap(380, 542); time.sleep(3)  # Confirm
    dk.tap(368, 600); time.sleep(4)  # Begin
    im = img()
    if not _confirm_ok(im, 328, 568, "คำเตือนการ์ดหายาก"):
        return
    time.sleep(6)
    for _ in range(3):
        dk.tap(240, 400); time.sleep(2.5)
    im = img()
    if not _confirm_ok(im, 240, 463, "ยืนยันอัปเกรด Super ATK"):
        return
    time.sleep(3)
    im = img()
    if not _confirm_ok(im, 240, 457, "ยืนยันช่องออร์บสกิล"):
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
