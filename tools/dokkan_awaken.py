"""Dokkan Awaken a character from Character Growth > Awaken list.

usage: py -3.13 dokkan_awaken.py X Y
Opens character, presses DOKKAN AWAKEN; if not max level -> To Training -> Max Growth
(screenshot dka_train.png, items only expected) -> Begin -> To Awaken -> DOKKAN AWAKEN -> OK
-> skip animation -> Cancel 'To Training' -> back to list. Final screenshot shot.png.

ทุกปุ่มยืนยัน (OK) แคปจอเช็กก่อนกดผ่าน auto.confirm_tap: กล่องยืนยันสองปุ่มต้องอยู่บนจอ,
คำเตือนที่อาจไม่ขึ้นจะข้ามไปถ้าไม่มี, ป๊อปอัป OK ปุ่มเดียวกดได้เว้นแต่เจอ Age Restriction
หรือกล่องสองปุ่ม; ไม่ผ่านจะหยุด แคปจอ confirm_stop.png และไม่กด (ห้ามใช้ EX medal เด็ดขาด).
"""
import sys, time
import dk, auto, hipo_routes as h



def run(x, y):
    dk.tap(x, y); time.sleep(4)
    dk.tap(380, 610); time.sleep(3)              # DOKKAN AWAKEN
    im = h.img()
    if h.orange(im.getpixel((280, 404))) and h.orange(im.getpixel((280, 408))):
        # 'must be max level' dialog -> To Training
        dk.tap(328, 395); time.sleep(4)
        dk.tap(272, 600); time.sleep(4)          # Max Growth
        dk.shot(dk.HERE / "dka_train.png")
        dk.tap(368, 600); time.sleep(6)          # Begin
        if not auto.confirm_tap(328, "คำเตือนการ์ดหายาก", "optional"):
            return
        time.sleep(6)
        for _ in range(3):
            dk.tap(240, 400); time.sleep(2.5)
        dk.tap(330, 433); time.sleep(4)          # To Awaken
        dk.tap(380, 610); time.sleep(3)          # DOKKAN AWAKEN
    if not auto.confirm_tap(328, "ยืนยันตื่นพลัง"):
        return
    time.sleep(8)
    for _ in range(8):
        dk.tap(240, 300); time.sleep(2.5)
    dk.tap(150, 433); time.sleep(4)              # Cancel 'To Training'
    dk.tap(95, 600); time.sleep(4)               # back to list
    dk.shot()


if __name__ == "__main__":
    run(float(sys.argv[1]), float(sys.argv[2]))
