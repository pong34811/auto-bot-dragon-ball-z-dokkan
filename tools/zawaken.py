"""Z-Awaken helper (Character Growth > Awaken list).

step1 X Y : open char at list pos, press Z-Awaken -> To Training -> Max Growth, then screenshot
            (check the Training Partners before continuing!)
step2     : Begin -> confirm R/SR warning -> skip level-up -> To Awaken -> Z-Awaken -> skip
            animations/popups -> back to the list
usage: py -3.13 zawaken.py step1 X Y | step2

ทุกปุ่มยืนยัน (OK) แคปจอเช็กก่อนกดผ่าน auto.confirm_tap: กล่องยืนยันสองปุ่มต้องอยู่บนจอ,
คำเตือนที่อาจไม่ขึ้นจะข้ามไปถ้าไม่มี, ป๊อปอัป OK ปุ่มเดียวกดได้เว้นแต่เจอ Age Restriction
หรือกล่องสองปุ่ม; ไม่ผ่านจะหยุด แคปจอ confirm_stop.png และไม่กด (ห้ามใช้ EX medal เด็ดขาด).
"""
import sys, time
import dk, auto




def step1(x, y):
    dk.tap(x, y); time.sleep(4)
    dk.tap(380, 612); time.sleep(3)    # Z-Awaken (needs max level -> popup)
    dk.tap(328, 395); time.sleep(4)    # To Training
    dk.tap(272, 600); time.sleep(4)    # Max Growth
    dk.shot()


def step2():
    dk.tap(368, 600); time.sleep(4)    # Begin
    if not auto.confirm_tap(328, "คำเตือนคู่ฝึก R/SR", "optional"):
        return
    time.sleep(6)
    for _ in range(2):
        dk.tap(240, 400); time.sleep(3)  # skip level-up
    dk.tap(330, 433); time.sleep(4)    # To Awaken
    dk.tap(380, 612); time.sleep(4)    # Z-Awaken
    for _ in range(6):
        dk.tap(240, 300); time.sleep(2.5)  # skip animation
    if not auto.confirm_tap(240, "ยืนยันศักยภาพซ่อนเร้น", "single", 440):
        return
    time.sleep(3)
    if not auto.confirm_tap(240, "ยืนยันออร์บสกิล", "single", 457):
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
