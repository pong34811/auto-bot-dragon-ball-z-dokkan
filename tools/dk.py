"""Dokkan (WSA) helper via adb. Coordinates are game-local (0..480 x 0..720).

usage:
  py -3.13 dk.py shot [out.png]          # screenshot of the game area
  py -3.13 dk.py tap X Y [wait_s]        # tap then (optional) wait, then shot
  py -3.13 dk.py swipe X1 Y1 X2 Y2 [ms]  # swipe/drag
"""
import io, re, subprocess, sys, time
from pathlib import Path
from PIL import Image

HERE = Path(__file__).parent
ADB = [str(HERE / "platform-tools" / "adb.exe"), "-s", "127.0.0.1:58526"]
PKG = "com.bandainamcogames.dbzdokkanww"
HWC_DISPLAY = "101"  # screencap -d id for logical display 2


def sh(*args, binary=False):
    r = subprocess.run(ADB + list(args), capture_output=True, timeout=60)
    return r.stdout if binary else r.stdout.decode("utf-8", "replace")


_last_wake = 0.0


def ensure_awake():
    """WSA's Android can fall asleep: screenshots go black and taps are ignored. Wake it."""
    global _last_wake
    if time.time() - _last_wake < 20:
        return
    _last_wake = time.time()
    if "mWakefulness=Awake" not in sh("shell", "dumpsys power | grep mWakefulness="):
        sh("shell", "input", "keyevent", "224")
        sh("shell", "svc", "power", "stayon", "true")
        time.sleep(3)


def frame():
    ensure_awake()
    out = sh("shell", "dumpsys window windows")
    m = re.search(PKG + r"/[^,]+, frame=\[Rect\((\d+), (\d+) - (\d+), (\d+)\)\].*?displayId=(\d+)", out)
    if m:
        x1, y1, x2, y2, d = map(int, m.groups())
        return x1, y1, x2, y2, d
    m2 = re.search(PKG + r"/.*?mDisplayId=(\d+).*?frame=\[(\d+),(\d+)\]\[(\d+),(\d+)\]", out, re.S)
    if m2:
        d, x1, y1, x2, y2 = map(int, m2.groups())
        return x1, y1, x2, y2, d
    raise SystemExit("dokkan window not found")


def shot(path=HERE / "shot.png"):
    x1, y1, x2, y2, d = frame()
    hwc = "100" if d == 0 else HWC_DISPLAY
    png = sh("exec-out", "screencap", "-p", "-d", hwc, binary=True)
    img = Image.open(io.BytesIO(png)).crop((x1, y1, x2, y2))
    img.save(path)
    print(path)


def tap(x, y):
    x1, y1, x2, y2, d = frame()
    sh("shell", "input", "-d", str(d), "tap", str(x1 + int(x)), str(y1 + int(y)))


def swipe(xa, ya, xb, yb, ms=400):
    x1, y1, x2, y2, d = frame()
    sh("shell", "input", "-d", str(d), "swipe", str(x1 + int(xa)), str(y1 + int(ya)),
       str(x1 + int(xb)), str(y1 + int(yb)), str(ms))


if __name__ == "__main__":
    cmd = sys.argv[1]
    a = sys.argv[2:]
    if cmd == "shot":
        shot(Path(a[0]) if a else HERE / "shot.png")
    elif cmd == "tap":
        tap(float(a[0]), float(a[1]))
        time.sleep(float(a[2]) if len(a) > 2 else 2.5)
        shot()
    elif cmd == "swipe":
        swipe(*map(float, a[:4]), int(a[4]) if len(a) > 4 else 400)
        time.sleep(1.5)
        shot()
    elif cmd == "taps":  # taps X Y X Y ... with 2.5s gaps
        for i in range(0, len(a), 2):
            tap(float(a[i]), float(a[i + 1]))
            time.sleep(2.5)
        shot()
