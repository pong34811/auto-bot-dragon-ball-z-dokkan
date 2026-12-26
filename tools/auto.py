"""Simple autoplay loop for a Dokkan stage in progress.

In-stage (ITEM button visible, board or battle): tap card/character 1.
Known popups (templates from screen.py): tap their safe OK/Close.
Two-button dialog: Cancel/No (left) always.
Anything else: stop without tapping -- an unknown screen is never poked.
Stops when not in a stage for N screens in a row, or after max steps.
usage: py -3.13 auto.py [max_steps] [gap_s] [idle_stop]
"""
import sys, time
from PIL import Image, ImageChops, ImageStat
import dk, screen

ITEM_BOX = (370, 628, 440, 658)
TEMPLATE = dk.HERE / "tpl_item.png"
AGE_BOX = (160, 258, 330, 292)  # 'Age Restriction' dialog title (checked offline vs ag_v675_8.png)
AGE_TEMPLATE = dk.HERE / "tpl_age_restriction.png"
LAST = None  # 'result' after main() reached the stage-clear screen


def px(im, p):
    return im.getpixel(p)


def diff(im, box, tpl):
    d = ImageChops.difference(im.crop(box), tpl)
    return sum(ImageStat.Stat(d).mean) / 3


def in_stage(im):
    tpl = Image.open(TEMPLATE).convert("RGB")
    return diff(im, ITEM_BOX, tpl) < 30


def age_restriction(im):
    """Title-screen Age Restriction dialog. Its grey Cancel / orange Open buttons look like a
    generic two-button dialog, but Open starts a website age check only the user may do:
    never tap either button here."""
    return AGE_TEMPLATE.exists() and diff(im, AGE_BOX, Image.open(AGE_TEMPLATE).convert("RGB")) < 25


def two_button_dialog(im):
    """Centered Cancel(grey, left) / OK(orange, right) dialog, e.g. Friend Request.
    Returns the y of the button row or None. Cancel is always the safe answer.
    The Age Restriction dialog (Cancel/Open website check) returns None here on its own,
    not only via screen.py: no caller may ever get a row to tap on that screen."""
    if age_restriction(im):
        return None
    return screen.two_button_dialog(im)


def _give_up_ok(im):
    """กดขวา (328) ได้เฉพาะจอ 'Give Up?' เท่านั้น: คุ้มครองไม่ให้กด Continue? จนเสีย Dragon Stone.

    เทมเพลตชื่อ "give_up" จะถูกเติมใน screen.TEMPLATES โดย antigravity. ถ้ายังไม่มี
    คืน False = ไม่กด = fail closed ซึ่งถูกต้อง."""
    return "give_up" in screen.TEMPLATES and screen.match_template(im, "give_up")


def dialog_choice(im, no_pressed):
    """Button for a two-button dialog without ever accepting the first one.

    A lost battle shows 'Continue?' (No, left) and then 'Give Up?' (OK, right): only the
    second dialog in a row may get OK, and only when it is really the Give Up screen
    (กดขวา 328 = OK บน Give Up? เท่านั้น, ไม่มีค่าใช้จ่าย). Returns
    (x, y, next_no_pressed) or None."""
    y = two_button_dialog(im)
    if not y:
        return None
    if no_pressed:
        if _give_up_ok(im):
            return 328, y, False
        return None  # ไม่ใช่จอ Give Up? -> หยุด ไม่กดขวา
    return 150, y, True


def confirm_tap(x, what, kind="dialog", y=None):
    """Take a fresh shot and tap a confirm button only on the screen it belongs to.

    kind="dialog":   two-button OK must be on screen; taps (x, dialog row), else stop.
    kind="optional": a warning that may not appear; taps OK if the dialog is there,
                     otherwise taps nothing and lets the caller go on.
    kind="single":   centre one-button popup at (x, y); taps unless the screen shows
                     Age Restriction or a two-button dialog (never accept an unknown confirm).
    Returns False when the caller must stop (confirm_stop.png is saved)."""
    dk.shot()
    label, tap = screen.safe_action(Image.open(dk.HERE / "shot.png").convert("RGB"))
    two = label == "dialog_cancel_ok"
    if kind == "single":
        if label not in ("age_restriction", "dialog_cancel_ok", "friend_request"):
            dk.tap(x, y)
            return True
    elif two:
        dk.tap(x, tap[1])  # OK sits on the same row as the detected Cancel
        return True
    elif kind == "optional" and label != "age_restriction":
        return True
    dk.shot(dk.HERE / "confirm_stop.png")
    print(f"stop: before confirm {what}: unsafe screen ({label}), no tap", flush=True)
    return False


def fork_arrow(im):
    """Return (x, y) of the right-most blue fork arrow on the board, or None."""
    W, _ = im.size
    pts = []
    for y in range(90, 530, 2):
        for x in range(0, W, 2):
            r, g, b = im.getpixel((x, y))
            if r < 15 and 112 < g < 128 and 212 < b < 230:
                pts.append((x, y))
    if len(pts) < 40:
        return None
    clusters = []
    for p in sorted(pts):
        for c in clusters:
            if abs(c[-1][0] - p[0]) < 60 and abs(sum(q[1] for q in c) / len(c) - p[1]) < 60:
                c.append(p); break
        else:
            clusters.append([p])
    clusters = [c for c in clusters if len(c) >= 20]
    if not clusters:
        return None
    best = max(clusters, key=lambda c: sum(q[0] for q in c) / len(c))
    return (sum(q[0] for q in best) / len(best), sum(q[1] for q in best) / len(best))


def fork_n_more_tiles(im):
    """Prime Battle fork: exactly two big blue arrow clusters -> (x, y) of the LEFT one.

    Lead rule (2026-12-21): on a Prime Battle fork take the left arrow. Blue map
    tiles also make small clusters (10-40 px), so only clusters of >= 80 sampled
    pixels count as arrows. Anything other than exactly two arrows returns None,
    and classify_image falls back to the older fork_arrow (other boards unchanged).
    """
    W, H = im.size
    # Look for blue-ish arrow pixels in the upper-to-middle part of the screen
    # (the 'N More tiles' dialog). Expanded ranges to capture arrows that may
    # have slight hue variation; still constrained enough to exclude non-arrow blue.
    pts = []
    # Increased upper bound to 450 to capture arrows that extend lower on some screens
    for y in range(90, min(450, H), 2):
        for x in range(0, W, 2):
            r, g, b = im.getpixel((x, y))
            if r < 20 and 100 < g < 180 and 150 < b < 230:
                pts.append((x, y))
    if len(pts) < 20:
        return None
    # Cluster the blue pixels
    clusters = []
    for p in sorted(pts):
        added = False
        for c in clusters:
            if abs(c[-1][0] - p[0]) < 60 and abs(c[-1][1] - p[1]) < 60:
                c.append(p)
                added = True
                break
        if not added:
            clusters.append([p])
    arrows = [c for c in clusters if len(c) >= 80]
    if len(arrows) != 2:
        return None
    best = min(arrows, key=lambda c: sum(q[0] for q in c) / len(c))
    return (sum(q[0] for q in best) / len(best), sum(q[1] for q in best) / len(best))


def classify_image(im):
    """Screen state for a 480x720 RGB screenshot: (label, arg)."""
    if age_restriction(im):
        return "age_restriction", None
    label, tap = screen.safe_action(im)
    if label == "stage_result":
        return "result", tap  # OK coord from safe_action: (328, 677) 2-button, (240, 677) single OK
    if label in ("dokkan_pass_popup", "ok_popup", "clear_reward", "ko_transition", "cutscene_skip"):
        return "close", tap
    if label in ("friend_request", "dialog_cancel_ok"):
        y = two_button_dialog(im)
        return ("dialog", y) if y else ("other", None)
    if in_stage(im):
        if diff(im, (44, 2, 96, 14), Image.open(dk.HERE / "tpl_phase.png").convert("RGB")) < 40:
            return "battle", None
        # Orange movement cards visible -> pick a card. Only look for fork arrows when the
        # cards are gone: light-blue map paths look like fork arrows and caused a tap loop.
        r, g, b = im.getpixel((110, 595))
        if r > 230 and 120 < g < 200 and b < 60:
            return "stage", None
        # Check for "N More tiles" fork screen (Prime Battle fork with two blue arrows)
        a = fork_n_more_tiles(im)
        if a:
            return "n_more_tiles_fork", a
        a = fork_arrow(im)
        if a:
            return "fork", a
        return "stage", None
    return "other", None


def classify():
    dk.shot()
    return classify_image(Image.open(dk.HERE / "shot.png").convert("RGB"))


def main(steps=40, gap=3.0, idle_stop=4):
    global LAST
    LAST = None
    idle = 0
    last_fork = None
    dialog_streak = 0  # dialog สองปุ่มซ้ำติดกัน = หยุด ไม่แตะ (กัน Continue?↔Give Up? สลับจนกดขวาเสีย Stone)
    for i in range(steps):
        s, arg = classify()
        if s == "age_restriction":
            print(i, "stop: Age Restriction dialog (user must verify age via Open); no tap", flush=True)
            break
        if s == "result" and arg:
            # OK coord from safe_action, never 'Attempt Again'; no coord -> idle-stop, no tap
            dk.tap(*arg)
            LAST = "result"
            print(i, "result: OK, stage finished", flush=True)
            time.sleep(gap)
            break
        if s == "dialog":
            dialog_streak += 1
            if dialog_streak >= 2:
                print(i, "stop: repeated two-button dialog, no tap", flush=True)
                break
            dk.tap(150, arg); idle = 0   # Cancel: never accept unknown confirmations
            print(i, "dialog: Cancel", flush=True)
            time.sleep(gap)
            continue
        dialog_streak = 0
        if s == "close" and arg:
            dk.tap(*arg); idle = 0
        elif s in ("fork", "n_more_tiles_fork"):
            # Same arrow still there after a tap = the tap did nothing: stop, don't loop.
            if last_fork and abs(last_fork[0] - arg[0]) + abs(last_fork[1] - arg[1]) < 10:
                print(i, "stop: fork arrow did not move after tap, no tap", flush=True)
                break
            dk.tap(*arg); idle = 0
        elif s == "battle":
            dk.tap(240, 345); idle = 0  # tap a ki sphere: current character attacks
        elif s == "stage":
            dk.tap(130, 595); idle = 0
        else:
            idle += 1
            if idle >= idle_stop:
                print(i, "stop: unknown screen, no tap", flush=True)
                break
        last_fork = arg if s in ("fork", "n_more_tiles_fork") else None
        print(i, s, flush=True)
        time.sleep(gap)
    dk.shot()


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 40,
         float(sys.argv[2]) if len(sys.argv) > 2 else 3.0,
         int(sys.argv[3]) if len(sys.argv) > 3 else 4)
