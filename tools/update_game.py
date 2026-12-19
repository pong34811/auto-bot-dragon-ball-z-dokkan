"""Update Dokkan Battle on WSA through Google Play (safe, no Uninstall, Play Protect stays ON).

usage:
  py -3.13 tools/update_game.py            # check + update if Play Store offers Update
  py -3.13 tools/update_game.py --check    # only print installed version / whether Update is offered

Exit codes: 0 = up to date or updated, 1 = update failed, 2 = Play Store UI not readable.
"""
import re, subprocess, sys, time
from pathlib import Path

HERE = Path(__file__).parent
import dk
ADB = dk.ADB      # adb binary + target ของ dk (ไม่สร้างซ้ำ)
PKG = dk.PKG      # ชื่อแพ็กเกจ Dokkan ของ dk


def sh(*args, timeout=30):
    try:
        r = subprocess.run(ADB + ["shell", *args], capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=timeout)
        return r.stdout
    except subprocess.TimeoutExpired:
        return ""


def version():
    m = re.search(r"versionName=(\S+)", sh("dumpsys", "package", PKG))
    return m.group(1) if m else None


def ui_nodes():
    sh("uiautomator", "dump", "/sdcard/ui_upd.xml", timeout=40)
    xml = sh("cat", "/sdcard/ui_upd.xml")
    nodes = []
    for m in re.finditer(r'<node [^>]*?text="([^"]*)"[^>]*?content-desc="([^"]*)"[^>]*?bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"', xml):
        t, d, x1, y1, x2, y2 = m.groups()
        nodes.append(((t or d).strip(), (int(x1) + int(x2)) // 2, (int(y1) + int(y2)) // 2))
    return nodes, bool(xml.strip())


def find(nodes, label):
    for t, x, y in nodes:
        if t.lower() == label.lower():
            return x, y
    return None


def open_store_page():
    sh("am", "start", "-a", "android.intent.action.VIEW",
       "-d", f"market://details?id={PKG}", "com.android.vending")
    time.sleep(8)


def reset_store():
    # Fix for INSTALL_FAILED_VERIFICATION_FAILURE (Play Protect verify timeout, status 6002)
    sh("am", "force-stop", "com.android.vending")
    sh("am", "force-stop", "com.google.android.gms")
    time.sleep(5)


def try_update(before):
    open_store_page()
    nodes, ok = ui_nodes()
    if not ok:
        print("STOP UI_UNREADABLE: could not dump Play Store UI")
        return 2
    labels = [t for t, _, _ in nodes if t]
    pos = find(nodes, "Update")
    if not pos:
        if find(nodes, "Open") or find(nodes, "Play"):
            print(f"UP_TO_DATE version={before} (Play Store shows Open/Play, no Update)")
            return 0
        print("STOP NO_UPDATE_BUTTON labels=", labels[:25])
        return 2
    x, y = pos
    print(f"tap Update at ({x},{y})")
    sh("logcat", "-c")
    sh("input", "tap", str(x), str(y))
    for _ in range(36):  # up to ~6 min
        time.sleep(10)
        log = sh("logcat", "-d", "-s", "Finsky:*", "Finsky:background:*", timeout=40)
        if any(f"{PKG}" in line and "state:INSTALLED" in line for line in log.splitlines()):
            print(f"UPDATED {before} -> {version()}")
            return 0
        if "INSTALL_FAILED" in log or "status_code=6002" in log or "INSTALL_ERROR" in log:
            print("INSTALL_FAILED (likely Play Protect verify timeout)")
            return 1
    now = version()
    if now and now != before:
        print(f"UPDATED {before} -> {now}")
        return 0
    print("TIMEOUT: no install result after ~6 min")
    return 1


def main():
    before = version()
    print(f"installed version={before}")
    if "--check" in sys.argv:
        open_store_page()
        nodes, _ = ui_nodes()
        print("update_offered=", bool(find(nodes, "Update")))
        return 0
    rc = try_update(before)
    if rc == 1:
        print("retry once after force-stop Play Store + Play Services")
        reset_store()
        rc = try_update(before)
    if rc == 0:
        sh("am", "force-stop", PKG)
        sh("monkey", "-p", PKG, "-c", "android.intent.category.LAUNCHER", "1")
        print("game relaunched; continue with the normal title -> HOME flow")
    return rc


if __name__ == "__main__":
    sys.exit(main())
