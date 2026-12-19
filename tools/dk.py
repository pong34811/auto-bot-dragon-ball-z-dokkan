"""Dokkan (WSA) helper via adb. Coordinates are game-local (0..480 x 0..720).

usage:
  py -3.13 dk.py shot [out.png]          # screenshot of the game area
  py -3.13 dk.py tap X Y [wait_s]        # tap then (optional) wait, then shot
  py -3.13 dk.py swipe X1 Y1 X2 Y2 [ms]  # swipe/drag
"""
import io, os, re, subprocess, sys, time
from pathlib import Path
from PIL import Image

HERE = Path(__file__).parent
ADB = [str(HERE / "platform-tools" / "adb.exe"), "-s", "127.0.0.1:58526"]
PKG = "com.bandainamcogames.dbzdokkanww"
HWC_DISPLAY = "101"  # screencap -d id for logical display 2


class WsaFrozenError(RuntimeError):
    """WSA/adb stopped answering: no screenshot by any route. Callers must stop, not tap."""


def sh(*args, binary=False, timeout=60):
    r = subprocess.run(ADB + list(args), capture_output=True, timeout=timeout)
    return r.stdout if binary else r.stdout.decode("utf-8", "replace")


_last_wake = 0.0


def ensure_awake(timeout=60):
    """WSA's Android can fall asleep: screenshots go black and taps are ignored. Wake it."""
    global _last_wake
    if time.time() - _last_wake < 20:
        return
    if "mWakefulness=Awake" not in sh("shell", "dumpsys power | grep mWakefulness=", timeout=timeout):
        sh("shell", "input", "keyevent", "224")
        sh("shell", "svc", "power", "stayon", "true")
        time.sleep(3)
    _last_wake = time.time()  # ตั้งหลัง adb สำเร็จเท่านั้น; ถ้า adb ผิดพลาดจะได้ลองใหม่ครั้งถัดไป


def frame(timeout=60):
    ensure_awake(timeout=timeout)
    out = sh("shell", "dumpsys window windows", timeout=timeout)
    m = re.search(PKG + r"/[^,]+, frame=\[Rect\((\d+), (\d+) - (\d+), (\d+)\)\].*?displayId=(\d+)", out)
    if m:
        x1, y1, x2, y2, d = map(int, m.groups())
        return x1, y1, x2, y2, d
    m2 = re.search(PKG + r"/.*?mDisplayId=(\d+).*?frame=\[(\d+),(\d+)\]\[(\d+),(\d+)\]", out, re.S)
    if m2:
        d, x1, y1, x2, y2 = map(int, m2.groups())
        return x1, y1, x2, y2, d
    raise SystemExit("dokkan window not found")


def _windows_client_rect():
    """Client-area rect (absolute screen coords) of the Dokkan Windows window, read-only."""
    import ctypes
    from ctypes import wintypes
    user32 = ctypes.windll.user32
    found = []
    CB = ctypes.WINFUNCTYPE(wintypes.BOOL, wintypes.HWND, wintypes.LPARAM)

    def cb(hwnd, _):
        if not user32.IsWindowVisible(hwnd):
            return True
        cls = ctypes.create_unicode_buffer(256)
        user32.GetClassNameW(hwnd, cls, 256)
        if cls.value == PKG:  # exact game window (title 'Dokkan'); a substring match can hit other apps
            r = wintypes.RECT()
            user32.GetClientRect(hwnd, ctypes.byref(r))
            pt = wintypes.POINT(r.left, r.top)
            user32.ClientToScreen(hwnd, ctypes.byref(pt))
            found.append((pt.x, pt.y, pt.x + r.right - r.left, pt.y + r.bottom - r.top))
            return False
        return True

    user32.EnumWindows(CB(cb), 0)
    if not found:
        raise RuntimeError("Dokkan window not found")
    return found[0]


def _window_image():
    """Fallback screenshot of the Windows window itself (no adb, window never moved/resized).

    No game-window rect -> raise (shot() turns that into WsaFrozenError). Never grab the
    dumpsys frame coords from the screen: another window may cover that spot, and a wrong
    screenshot looks like a real game screen to every caller."""
    from PIL import ImageGrab
    rect = _windows_client_rect()
    return ImageGrab.grab(bbox=rect, all_screens=True).resize((480, 720))


def shot(path=HERE / "shot.png"):
    path = Path(path)
    try:
        coords = frame(timeout=15)
    except subprocess.TimeoutExpired:
        coords = None  # adb shell frozen: skip screencap, go straight to the fallback
    png = None
    if coords is not None:
        x1, y1, x2, y2, d = coords
        hwc = "100" if d == 0 else HWC_DISPLAY
        for _attempt in range(2):  # 20s each; a frozen WSA must not stall the caller for minutes
            try:
                png = sh("exec-out", "screencap", "-p", "-d", hwc, binary=True, timeout=20)
            except subprocess.TimeoutExpired:
                png = None
                continue
            if png.startswith(b"\x89PNG"):
                break
            png = None  # transient "Status: 5" etc.: one quick retry, then fallback
            time.sleep(2)
    img = None
    if png is not None:
        try:
            img = Image.open(io.BytesIO(png)).crop((x1, y1, x2, y2))
        except Exception:
            img = None  # PNG ขาดกลางไฟล์ -> ใช้ภาพหน้าต่างแทน
    if img is None:
        try:
            img = _window_image()
        except Exception as e:
            raise WsaFrozenError(f"WSA_FROZEN: screencap failed and window capture unavailable ({e})") from e
    # เขียนไฟล์ตัวกลางแล้วค่อยแทนที่: กันอีกโปรเซสอ่าน shot.png ขณะกำลังเขียน (ครึ่งไฟล์)
    tmp = path.with_name(path.stem + ".tmp" + path.suffix)
    img.save(tmp)
    os.replace(tmp, path)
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
