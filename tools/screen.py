"""Screen recognition helpers and template checks for Dokkan (480x720).

Provides template-based detection and safe button coordinates so callers
never blind-tap Dragon Stone Continue, Summon, Shop, or Attempt Again.
"""
from pathlib import Path
from PIL import Image, ImageChops, ImageStat

from band import band

HERE = Path(__file__).resolve().parent

# The game viewport is 480x720; a few direct captures include one extra bottom
# row. Full WSA window captures are taller because they include the title bar,
# which shifts every game control down from the game-local tap coordinates.
SUPPORTED_SCREEN_SIZES = {(480, 720), (480, 721)}

TEMPLATES = {
    "attempt_again": ((80, 662, 222, 694), HERE / "tpl_attempt_again.png", 35.0),
    "result_ok": ((255, 662, 402, 694), HERE / "tpl_result_ok.png", 25.0),
    "result_ok_single": ((180, 662, 300, 694), HERE / "tpl_result_ok_single.png", 25.0),
    "dokkan_pass_ok": ((168, 544, 312, 580), HERE / "tpl_dokkan_pass_ok.png", 20.0),
    "items_accepted_ok": ((168, 537, 312, 573), HERE / "tpl_items_accepted_ok.png", 20.0),
    "ok_popup": ((168, 412, 312, 448), HERE / "tpl_ok_popup.png", 25.0),
    "age_restriction": ((160, 258, 330, 292), HERE / "tpl_age_restriction.png", 25.0),
    "friend_req": ((170, 212, 310, 238), HERE / "tpl_friend_req.png", 25.0),
    "event_list_btn": ((366, 616, 424, 650), HERE / "tpl_event_list_btn.png", 25.0),
    "clear_reward": ((50, 480, 175, 496), HERE / "tpl_clear_reward.png", 25.0),
    "item": ((370, 628, 440, 658), HERE / "tpl_item.png", 30.0),
    "phase": ((44, 2, 96, 14), HERE / "tpl_phase.png", 40.0),
    "ko": ((130, 325, 350, 405), HERE / "tpl_ko.png", 25.0),
    "cutscene_skip": ((400, 6, 472, 38), HERE / "tpl_cutscene_skip.png", 25.0),
    "battle_results": ((55, 22, 230, 46), HERE / "tpl_battle_results.png", 25.0),
    "mission_ok": ((160, 575, 320, 620), HERE / "tpl_mission_ok.png", 25.0),
    "mission_completed": ((130, 168, 350, 192), HERE / "tpl_mission_completed.png", 15.0),
    "give_up": ((60, 250, 420, 385), HERE / "tpl_give_up.png", 20.0),
}


def box_diff(im: Image.Image, box: tuple[int, int, int, int], tpl_path: Path) -> float:
    """Mean per-channel absolute difference between im[box] and template."""
    tpl = Image.open(tpl_path).convert("RGB")
    d = ImageChops.difference(im.crop(box), tpl)
    return sum(ImageStat.Stat(d).mean) / 3.0


def match_template(im: Image.Image, name: str) -> bool:
    """Return True if im matches the named template within its threshold."""
    box, path, thresh = TEMPLATES[name]
    if not path.exists():
        return False
    if box_diff(im, box, path) < thresh:
        return True
    # 721-row captures are sometimes shifted down by one row (TROUBLESHOOTING D).
    if im.height == 721:
        x0, y0, x1, y1 = box
        return box_diff(im, (x0, y0 + 1, x1, y1 + 1), path) < thresh
    return False


def _is_grey(p: tuple[int, int, int]) -> bool:
    return abs(p[0] - p[1]) < 20 and abs(p[1] - p[2]) < 20 and 100 < p[0] < 220


def _is_orange(p: tuple[int, int, int]) -> bool:
    return p[0] > 200 and 85 < p[1] < 180 and p[2] < 45


def two_button_dialog(im: Image.Image) -> int | None:
    """Detect a centered Cancel/No (grey left) + OK/Yes (orange right) dialog.

    Covers Friend Request, Continue-with-Dragon-Stone (left=No), Give Up
    (left=Cancel, right=OK), and other confirmation popups. Uses 7-point
    horizontal geometry (left grey button, dark gap at x=240, right orange
    button) to avoid false positives on character grids and team prep screens.
    Excludes the Age Restriction dialog so callers never tap Cancel or Open.
    """
    if im.size not in SUPPORTED_SCREEN_SIZES:
        return None
    if match_template(im, "age_restriction"):
        return None
    for y in range(380, 600, 2):
        if (
            all(_is_grey(im.getpixel((x, y))) for x in (85, 95, 212))
            and all(_is_orange(im.getpixel((x, y))) for x in (265, 385, 395))
            and max(im.getpixel((240, y))) < 60
        ):
            return y
    return None


def safe_action(im: Image.Image) -> tuple[str, tuple[int, int] | None]:
    """Classify a 480x720/721 RGB game viewport and return (label, safe_tap_xy).

    Safety guarantees:
    - age_restriction: returns ("age_restriction", None); never taps Cancel or Open.
    - stage_result: returns OK ((328, 677) on 2-button, (240, 677) on single-OK),
      never Attempt Again.
    - friend_request / dialog_cancel_ok: returns left Cancel/No (150, y), never
      accepts Dragon Stone Continue or unknown confirmations.
    - give_up: template "give_up" (Abandon Quest, from ag_w46_abandon.png) is the
      ONLY proof that the right button is Give Up; callers may tap OK
      (328, y) ONLY immediately after pressing No on Continue-with-Dragon-Stone.
    """
    # Tap coordinates are game-local. Refuse full-window or cropped images so
    # title-bar offsets and partial views can never produce a misplaced tap.
    if im.size not in SUPPORTED_SCREEN_SIZES:
        return "other", None
    if match_template(im, "age_restriction"):
        return "age_restriction", None
    if match_template(im, "attempt_again") and match_template(im, "result_ok"):
        return "stage_result", (328, 677)
    if match_template(im, "result_ok_single"):
        return "stage_result", (240, 677)
    if match_template(im, "dokkan_pass_ok"):
        return "dokkan_pass_popup", (240, 562)
    if match_template(im, "items_accepted_ok"):
        return "ok_popup", (240, 555)
    if match_template(im, "ok_popup"):
        return "ok_popup", (240, 430)
    if match_template(im, "friend_req"):
        y = two_button_dialog(im) or 463
        return "friend_request", (150, y)
    if match_template(im, "mission_ok") and match_template(im, "mission_completed"):
        return "ok_popup", (240, 597)  # stage mission reward popup, single OK
    y = two_button_dialog(im)
    if y is not None:
        return "dialog_cancel_ok", (150, y)
    if match_template(im, "event_list_btn"):
        return "event_stage_list", None
    if match_template(im, "clear_reward"):
        return "clear_reward", (240, 400)
    if match_template(im, "battle_results"):
        return "clear_reward", (240, 400)
    if match_template(im, "ko"):
        return "ko_transition", (454, 658)
    if match_template(im, "cutscene_skip"):
        return "cutscene_skip", (436, 22)
    if match_template(im, "item"):
        if match_template(im, "phase"):
            return "battle", None
        return "stage", None
    if band(im):  # Rank Up / Link Skill / Clear Reward notice: centre tap closes it
        return "clear_reward", (240, 400)
    return "other", None


def classify_screen(im: Image.Image) -> str:
    """Classify a 480x720 RGB screenshot into a known screen state."""
    return safe_action(im)[0]


if __name__ == "__main__":
    for p in sorted(HERE.glob("*.png")):
        if p.name.startswith("tpl_"):
            continue
        try:
            im = Image.open(p).convert("RGB")
        except Exception:
            continue
        if im.size != (480, 720):
            continue
        label, tap = safe_action(im)
        if label != "other":
            print(f"{p.name:18s} -> {label:18s} tap={tap}")
