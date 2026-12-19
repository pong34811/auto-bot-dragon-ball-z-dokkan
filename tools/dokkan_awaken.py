"""Dokkan Awaken a character from Character Growth > Awaken list.

usage: py -3.13 dokkan_awaken.py X Y
Opens character, presses DOKKAN AWAKEN; if not max level -> To Training -> Max Growth
(screenshot dka_train.png, items only expected) -> Begin -> To Awaken -> DOKKAN AWAKEN -> OK
-> skip animation -> Cancel 'To Training' -> back to list. Final screenshot shot.png.

ทุกปุ่มยืนยัน (OK) จะแคปจอเช็กก่อนกด: ถ้าเจอ Age Restriction หรือจอไม่ใช่กล่อง
ยืนยันสองปุ่ม จะหยุด แคปจอ confirm_stop.png และไม่กด (กันการ์ด SSR/UR โดนกิน,
ห้ามใช้ EX medal เด็ดขาด).
"""
import sys, time
import dk, screen, hipo_routes as h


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
        im = h.img()
        if not _confirm_ok(im, 328, 568, "คำเตือนการ์ดหายาก"):
            return
        time.sleep(6)
        for _ in range(3):
            dk.tap(240, 400); time.sleep(2.5)
        dk.tap(330, 433); time.sleep(4)          # To Awaken
        dk.tap(380, 610); time.sleep(3)          # DOKKAN AWAKEN
    im = h.img()
    if not _confirm_ok(im, 328, 455, "ยืนยันตื่นพลัง"):
        return
    time.sleep(8)
    for _ in range(8):
        dk.tap(240, 300); time.sleep(2.5)
    dk.tap(150, 433); time.sleep(4)              # Cancel 'To Training'
    dk.tap(95, 600); time.sleep(4)               # back to list
    dk.shot()


if __name__ == "__main__":
    run(float(sys.argv[1]), float(sys.argv[2]))
