"""Z-Awaken helper (Character Growth > Awaken list).

step1 X Y : open char at list pos, press Z-Awaken -> To Training -> Max Growth, then screenshot
            (check the Training Partners before continuing!)
step2     : Begin -> confirm R/SR warning -> skip level-up -> To Awaken -> Z-Awaken -> skip
            animations/popups -> back to the list
usage: py -3.13 zawaken.py step1 X Y | step2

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


def step1(x, y):
    dk.tap(x, y); time.sleep(4)
    dk.tap(380, 612); time.sleep(3)    # Z-Awaken (needs max level -> popup)
    dk.tap(328, 395); time.sleep(4)    # To Training
    dk.tap(272, 600); time.sleep(4)    # Max Growth
    dk.shot()


def step2():
    dk.tap(368, 600); time.sleep(4)    # Begin
    im = img()
    if not _confirm_ok(im, 328, 540, "คำเตือนคู่ฝึก R/SR"):
        return
    time.sleep(6)
    for _ in range(2):
        dk.tap(240, 400); time.sleep(3)  # skip level-up
    dk.tap(330, 433); time.sleep(4)    # To Awaken
    dk.tap(380, 612); time.sleep(4)    # Z-Awaken
    for _ in range(6):
        dk.tap(240, 300); time.sleep(2.5)  # skip animation
    im = img()
    if not _confirm_ok(im, 240, 440, "ยืนยันศักยภาพซ่อนเร้น"):
        return
    time.sleep(3)
    im = img()
    if not _confirm_ok(im, 240, 457, "ยืนยันออร์บสกิล"):
        return
    time.sleep(3)
    dk.tap(240, 300); time.sleep(3)
    dk.tap(150, 433); time.sleep(4)    # Cancel 'To Training'
    dk.tap(240, 300); time.sleep(4)    # back to list
    dk.shot()


if __name__ == "__main__":
    if sys.argv[1] == "step1":
        step1(float(sys.argv[2]), float(sys.argv[3]))
    else:
        step2()
