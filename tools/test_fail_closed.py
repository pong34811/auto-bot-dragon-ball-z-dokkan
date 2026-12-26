"""Offline regression tests: an unknown screen is never tapped (fail closed).

Synthetic screenshots and committed templates only; this never touches the live game.
usage: py -3.13 tools/test_fail_closed.py
"""
import contextlib
import io
import os
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

from PIL import Image

import auto
import dk
import play_stage
import screen
import ts_farm
import story_run

def unknown_screen():
    im = Image.new("RGB", (480, 720), (35, 44, 55))
    assert screen.safe_action(im)[0] == "other", "synthetic fixture must be unknown"
    return im


def synthetic_screen(*template_names):
    im = Image.new("RGB", (480, 720), (35, 44, 55))
    for name in template_names:
        box, path, _ = screen.TEMPLATES[name]
        tpl = Image.open(path).convert("RGB")
        im.paste(tpl, (box[0], box[1]))
    return im


def age_screen_with_buttons():
    """Synthetic Age Restriction dialog including the grey Cancel / orange Open row,
    so generic two-button matching would hit it if the age guard were missing."""
    im = synthetic_screen("age_restriction")
    for x in (85, 95, 212):
        im.putpixel((x, 466), (160, 160, 160))
    for x in (265, 385, 395):
        im.putpixel((x, 466), (235, 130, 20))
    im.putpixel((240, 466), (20, 20, 20))
    return im


def no_sleep(_seconds):
    pass


class UnknownScreenIsNeverTapped(unittest.TestCase):
    def test_auto_main_stops_without_tapping(self):
        taps = []
        with mock.patch.object(auto, "classify", return_value=("other", None)), \
             mock.patch.object(auto.dk, "tap", side_effect=lambda x, y: taps.append((x, y))), \
             mock.patch.object(auto.dk, "shot", lambda *a, **k: None), \
             mock.patch.object(auto.time, "sleep", no_sleep):
            auto.main(steps=3, gap=0, idle_stop=2)
        self.assertEqual(taps, [])

    def test_age_restriction_dialog_stops_without_tapping(self):
        im = Image.new("RGB", (480, 720), (35, 44, 55))
        im.paste(Image.open(auto.AGE_TEMPLATE).convert("RGB"), auto.AGE_BOX[:2])
        self.assertEqual(auto.classify_image(im), ("age_restriction", None))
        taps = []
        with mock.patch.object(auto, "classify", return_value=("age_restriction", None)), \
             mock.patch.object(auto.dk, "tap", side_effect=lambda x, y: taps.append((x, y))), \
             mock.patch.object(auto.dk, "shot", lambda *a, **k: None), \
             mock.patch.object(auto.time, "sleep", no_sleep):
            auto.main(steps=3, gap=0, idle_stop=2)
        self.assertEqual(taps, [])
        self.assertIsNone(auto.LAST)

    def test_screen_age_restriction_returns_no_tap_even_with_two_buttons(self):
        im = synthetic_screen("age_restriction")
        # Simulate the Cancel (grey) / Open (orange) button row so generic dialog matching would hit
        for x in (85, 95, 212):
            im.putpixel((x, 466), (160, 160, 160))
        for x in (265, 385, 395):
            im.putpixel((x, 466), (235, 130, 20))
        im.putpixel((240, 466), (20, 20, 20))
        self.assertEqual(screen.safe_action(im), ("age_restriction", None))
        self.assertEqual(screen.classify_screen(im), "age_restriction")
        self.assertIsNone(screen.two_button_dialog(im))
        self.assertIsNone(auto.two_button_dialog(im))

    def test_give_up_stops_on_age_restriction_without_tapping(self):
        taps = []
        with mock.patch.object(play_stage, "img", age_screen_with_buttons), \
             mock.patch.object(play_stage.dk, "tap", side_effect=lambda x, y: taps.append((x, y))), \
             mock.patch.object(play_stage.time, "sleep", no_sleep):
            play_stage.give_up()
        self.assertEqual(taps, [])

    def test_settle_stops_on_age_restriction_without_tapping(self):
        taps = []
        with mock.patch.object(ts_farm, "img", age_screen_with_buttons), \
             mock.patch.object(ts_farm.dk, "tap", side_effect=lambda x, y: taps.append((x, y))), \
             mock.patch.object(ts_farm.time, "sleep", no_sleep):
            self.assertFalse(ts_farm.settle(max_steps=3))
        self.assertEqual(taps, [])

    def test_story_auto_watch_stops_on_age_restriction_without_tapping(self):
        import story_auto
        taps = []
        with mock.patch.object(story_auto.play_stage, "img", age_screen_with_buttons), \
             mock.patch.object(story_auto.dk, "tap", side_effect=lambda x, y: taps.append((x, y))), \
             mock.patch.object(story_auto.time, "sleep", no_sleep):
            self.assertEqual(story_auto.watch(limit_s=10), "STOP")
        self.assertEqual(taps, [])

    def test_story_loop_start_stops_on_age_restriction_without_tapping(self):
        import story_loop
        taps = []
        with mock.patch.object(story_loop.play_stage, "img", age_screen_with_buttons), \
             mock.patch.object(story_loop.dk, "tap", side_effect=lambda x, y: taps.append((x, y))), \
             mock.patch.object(story_loop.time, "sleep", no_sleep):
            self.assertFalse(story_loop.start(250, 168, 4))
        # only the blind precondition taps (stage/difficulty/supporter/team/Start);
        # no Cancel tap on the age dialog after Start
        self.assertEqual(taps, [(240, 250), (240, 168), (240, 168), (260, 180), (385, 688)])

    def test_lead_farm_stops_on_age_restriction_without_tapping(self):
        import lead_farm
        age = age_screen_with_buttons()
        taps = []
        try:
            self.assertEqual(lead_farm._classify_image(age), ("age_restriction", None))
            with mock.patch.object(lead_farm, "img", return_value=age), \
                 mock.patch.object(lead_farm.auto, "main",
                                   lambda *a: setattr(lead_farm.auto, "LAST", None)), \
                 mock.patch.object(lead_farm.dk, "tap", side_effect=lambda x, y: taps.append((x, y))), \
                 mock.patch.object(lead_farm.time, "sleep", no_sleep):
                self.assertEqual(lead_farm.battle(), "stuck")
                self.assertFalse(lead_farm.after_result())
            self.assertEqual(taps, [])
        finally:
            dk.shot = lead_farm._shot              # undo import-time monkeypatches
            auto.classify_image = lead_farm._classify

    def test_settle_stops_without_tapping(self):
        taps = []
        with mock.patch.object(ts_farm, "img", unknown_screen), \
             mock.patch.object(ts_farm.dk, "tap", side_effect=lambda x, y: taps.append((x, y))), \
             mock.patch.object(ts_farm.time, "sleep", no_sleep):
            self.assertFalse(ts_farm.settle(max_steps=3))
        self.assertEqual(taps, [])

    def test_give_up_stops_without_tapping(self):
        taps = []
        with mock.patch.object(play_stage, "img", unknown_screen), \
             mock.patch.object(play_stage.dk, "tap", side_effect=lambda x, y: taps.append((x, y))), \
             mock.patch.object(play_stage.time, "sleep", no_sleep):
            play_stage.give_up()
        self.assertEqual(taps, [])

    def test_post_result_cleanup_stops_without_tapping(self):
        taps = []
        with mock.patch.object(play_stage, "img", unknown_screen), \
             mock.patch.object(play_stage.dk, "tap", side_effect=lambda x, y: taps.append((x, y))), \
             mock.patch.object(play_stage.dk, "shot", lambda *a, **k: None), \
             mock.patch.object(play_stage.time, "sleep", no_sleep), \
             mock.patch.object(play_stage.auto, "main",
                               lambda *a: setattr(play_stage.auto, "LAST", "result")):
            play_stage.run(168, 1)
        blind = [p for p in taps if p in ((240, 95), (240, 400))]
        self.assertEqual(blind, [], taps)

    def test_story_back_to_list_stops_without_tapping(self):
        taps = []
        with mock.patch.object(story_run, "screen", return_value="other"):
            with mock.patch.object(story_run.dk, "tap", side_effect=lambda x, y: taps.append((x, y))):
                with mock.patch.object(story_run.time, "sleep", no_sleep):
                    self.assertFalse(story_run.back_to_list())
        self.assertEqual(taps, [])

    def test_story_run_stops_when_stage_not_cleared(self):
        taps, runs = [], []
        with mock.patch.object(story_run, "back_to_list", return_value=True), \
             mock.patch.object(story_run, "top_is_new", return_value=True), \
             mock.patch.object(story_run, "screen", return_value="difficulty"), \
             mock.patch.object(story_run.play_stage, "run",
                               side_effect=lambda *a: runs.append(a) or False), \
             mock.patch.object(story_run.dk, "tap", side_effect=lambda x, y: taps.append((x, y))), \
             mock.patch.object(story_run.time, "sleep", no_sleep):
            story_run.main(5)
        self.assertEqual(runs, [(168, 1)])   # defeat/out-of-STA: stop, never retry the loop
        self.assertEqual(taps, [(240, 190)])

    def test_story_run_continues_only_after_a_clear(self):
        runs = []
        with mock.patch.object(story_run, "back_to_list", return_value=True), \
             mock.patch.object(story_run, "top_is_new", side_effect=[True, False]), \
             mock.patch.object(story_run, "screen", return_value="difficulty"), \
             mock.patch.object(story_run.play_stage, "run",
                               side_effect=lambda *a: runs.append(a) or True), \
             mock.patch.object(story_run.dk, "tap", lambda x, y: None), \
             mock.patch.object(story_run.time, "sleep", no_sleep):
            story_run.main(5, team=4)
        self.assertEqual(runs, [(168, 4)])   # cleared once, then no NEW stage: stop

    def test_play_stage_team_2_taps_x139_y180(self):
        # team=2 ต้องแตะแท็บที่ x=139, y=180 (ต่อจากหลักฐานภาพ ag_today_prep.png)
        taps = []
        dummy = Image.new("RGB", (480, 720))
        with mock.patch.object(play_stage.dk, "tap", side_effect=lambda x, y: taps.append((x, y))), \
             mock.patch.object(play_stage.dk, "shot", lambda *a, **k: None), \
             mock.patch.object(play_stage, "img", return_value=dummy), \
             mock.patch.object(play_stage.time, "sleep", no_sleep), \
             mock.patch.object(play_stage.auto, "main",
                               lambda *a: setattr(play_stage.auto, "LAST", "result")), \
             mock.patch.object(play_stage.auto, "LAST", "result"):
            play_stage.run(168, 2)
        self.assertIn((139, 180), taps, taps)


class KnownScreensStillGetTheirSafeTap(unittest.TestCase):
    def test_dokkan_pass_popup_taps_its_ok(self):
        im = synthetic_screen("dokkan_pass_ok")
        self.assertEqual(auto.classify_image(im), ("close", (240, 562)))

    def test_ko_transition_closes(self):
        im = synthetic_screen("ko")
        self.assertEqual(screen.safe_action(im), ("ko_transition", (454, 658)))
        self.assertEqual(auto.classify_image(im), ("close", (454, 658)))

    def test_cutscene_skip_closes(self):
        im = synthetic_screen("cutscene_skip")
        self.assertEqual(screen.safe_action(im), ("cutscene_skip", (436, 22)))
        self.assertEqual(auto.classify_image(im), ("close", (436, 22)))

    def test_stage_result_is_ok_not_attempt_again(self):
        im = synthetic_screen("attempt_again", "result_ok")
        self.assertEqual(screen.safe_action(im), ("stage_result", (328, 677)))
        self.assertEqual(auto.classify_image(im), ("result", (328, 677)))

    def test_single_ok_stage_result(self):
        im = synthetic_screen("result_ok_single")
        self.assertEqual(screen.safe_action(im), ("stage_result", (240, 677)))
        self.assertEqual(auto.classify_image(im), ("result", (240, 677)))


def _local_shot(name):
    """Saved screenshots are not committed; these checks run only where they exist."""
    p = dk.HERE / name
    return Image.open(p).convert("RGB") if p.exists() else None


class PrimeBattleFork(unittest.TestCase):
    def check(self, name, label, near=None):
        im = _local_shot(name)
        if im is None:
            self.skipTest(f"{name} not present")
        got, xy = auto.classify_image(im)
        self.assertEqual(got, label)
        if near:
            self.assertLess(abs(xy[0] - near[0]) + abs(xy[1] - near[1]), 15, xy)

    def test_two_arrow_fork_taps_left_arrow(self):
        self.check("ag_goku_furious_limit_move_selection_20261221.png", "n_more_tiles_fork", (165, 395))
        self.check("claude_q9.png", "n_more_tiles_fork", (162, 387))

    def test_move_cards_screen_is_not_a_fork(self):
        self.check("ag_trunks_run9_fork_unresolved_20261221.png", "stage")

    def test_busy_board_keeps_old_fork_rule(self):
        self.check("fork1.png", "fork", (317, 397))

    def test_notice_band_on_720_and_721_captures(self):
        # 721-row captures used to be rejected by band(): story_auto.py looped on Clear Reward.
        for h in (720, 721):
            im = Image.new("RGB", (480, h), (90, 160, 90))
            im.paste((10, 10, 10), (0, 324, 480, 446))
            for y in (324, 445):
                im.paste((240, 240, 40), (0, y, 480, y + 1))
            self.assertEqual(screen.safe_action(im), ("clear_reward", (240, 400)), h)
            self.assertEqual(auto.classify_image(im), ("close", (240, 400)), h)
            im.paste((90, 160, 90), (0, 330, 480, 440))  # two lines, no dark band: not a notice
            self.assertEqual(screen.safe_action(im), ("other", None), h)

    def test_result_on_721_capture_shifted_one_row(self):
        # Real result screen: result_ok diff is 26 at offset 0 (limit 25), 17 at +1.
        self.check("_bardock_run1_result.png", "result", (328, 677))

    def _main_result_taps(self, classified):
        taps = []
        with mock.patch.object(auto, "classify", return_value=classified), \
             mock.patch.object(auto.dk, "tap", side_effect=lambda x, y: taps.append((x, y))), \
             mock.patch.object(auto.dk, "shot", lambda *a, **k: None), \
             mock.patch.object(auto.time, "sleep", no_sleep):
            auto.main(steps=3, gap=0, idle_stop=1)
        return taps

    def test_mission_popup_on_720_and_721_captures(self):
        ok = Image.open(screen.TEMPLATES["mission_ok"][1]).convert("RGB")
        done = Image.open(screen.TEMPLATES["mission_completed"][1]).convert("RGB")
        for h, dy in ((720, 0), (721, 0), (721, 1)):
            im = Image.new("RGB", (480, h))
            im.paste(ok, (160, 575 + dy))
            self.assertEqual(screen.safe_action(im), ("other", None))  # OK button alone is not enough
            im.paste(done, (130, 168 + dy))
            self.assertEqual(screen.safe_action(im), ("ok_popup", (240, 597)))
            self.assertEqual(auto.classify_image(im), ("close", (240, 597)))

    def test_main_stops_when_fork_arrow_does_not_move(self):
        # The same arrow on screen after a tap means the tap did nothing: one tap, then stop.
        self.assertEqual(self._main_result_taps(("n_more_tiles_fork", (165, 395))), [(165, 395)])
        self.assertEqual(self._main_result_taps(("fork", (317, 397))), [(317, 397)])

    def test_main_taps_safe_action_result_coords(self):
        # both stage_result forms: main() taps the coord safe_action gave, never a fixed spot
        self.assertEqual(self._main_result_taps(("result", (328, 677))), [(328, 677)])
        self.assertEqual(auto.LAST, "result")
        self.assertEqual(self._main_result_taps(("result", (240, 677))), [(240, 677)])
        self.assertEqual(auto.LAST, "result")

    def test_main_repeated_dialog_stops_without_328(self):
        # เริ่มที่จอสองปุ่ม (เช่น Give Up?) สองครั้งติด -> หยุดทันที, ไม่มีการแตะ 328 บนหน้า Continue? (= เสีย Dragon Stone)
        taps = []
        with mock.patch.object(auto, "classify", side_effect=[("dialog", 463), ("dialog", 463)]), \
             mock.patch.object(auto.dk, "tap", side_effect=lambda x, y: taps.append((x, y))), \
             mock.patch.object(auto.dk, "shot", lambda *a, **k: None), \
             mock.patch.object(auto.time, "sleep", no_sleep):
            auto.main(steps=5, gap=0, idle_stop=9)
        self.assertEqual(taps, [(150, 463)])
        self.assertTrue(all(x != 328 for x, _ in taps), taps)

    def test_main_result_without_coords_never_taps(self):
        self.assertEqual(self._main_result_taps(("result", None)), [])
        self.assertIsNone(auto.LAST)

    def test_confirm_tap_modes(self):
        # (kind, screen label, expected taps, expected result): optional warning that never
        # showed must not stop the flow; a one-button popup is tapped; unknown confirms are not
        cases = [
            ("dialog", ("dialog_cancel_ok", (150, 466)), [(328, 466)], True),
            ("dialog", ("other", None), [], False),
            ("optional", ("other", None), [], True),
            ("optional", ("age_restriction", None), [], False),
            ("single", ("other", None), [(240, 457)], True),
            ("single", ("dialog_cancel_ok", (150, 466)), [], False),
        ]
        for kind, action, want_taps, want in cases:
            taps = []
            x = 240 if kind == "single" else 328
            with mock.patch.object(auto.dk, "shot", lambda *a, **k: None), \
                 mock.patch.object(auto.Image, "open", return_value=Image.new("RGB", (480, 720))), \
                 mock.patch.object(auto.screen, "safe_action", return_value=action), \
                 mock.patch.object(auto.dk, "tap", side_effect=lambda x, y: taps.append((x, y))):
                got = auto.confirm_tap(x, "t", kind, 457)
            self.assertEqual((taps, got), (want_taps, want), (kind, action))


class WsaFrozenTests(unittest.TestCase):
    def _png_bytes(self):
        buf = io.BytesIO()
        Image.new("RGB", (480, 720), (35, 44, 55)).save(buf, "PNG")
        return buf.getvalue()

    def test_shot_retries_screencap_twice_then_fallback(self):
        calls = []

        def fake_run(*a, **kw):
            calls.append(kw)
            raise subprocess.TimeoutExpired(cmd="adb", timeout=kw.get("timeout"))

        with tempfile.TemporaryDirectory() as td, \
             mock.patch.object(dk, "frame", return_value=(0, 0, 480, 720, 0)), \
             mock.patch.object(dk.subprocess, "run", side_effect=fake_run), \
             mock.patch.object(dk, "_window_image",
                               return_value=Image.new("RGB", (480, 720), (1, 2, 3))) as fb:
            out = os.path.join(td, "shot.png")
            dk.shot(out)
            with Image.open(out) as im:
                size = im.size
        self.assertEqual(fb.call_count, 1)
        self.assertEqual([c.get("timeout") for c in calls], [20, 20])
        self.assertEqual(size, (480, 720))

    def test_safe_shot_reraises_wsa_frozen_immediately(self):
        import lead_farm
        calls = []

        def boom(*a, **k):
            calls.append(1)
            raise dk.WsaFrozenError("WSA_FROZEN")

        lead_farm._shot = boom
        try:
            with self.assertRaises(dk.WsaFrozenError):
                lead_farm._safe_shot()
            self.assertEqual(len(calls), 1, "WsaFrozenError ต้องส่งต่อทันที ไม่ลองซ้ำ 20 รอบ")
        finally:
            lead_farm._shot = dk.shot

    def test_shot_succeeds_on_second_screencap_attempt(self):
        results = [subprocess.TimeoutExpired(cmd="adb", timeout=20),
                   mock.Mock(stdout=self._png_bytes())]
        with tempfile.TemporaryDirectory() as td, \
             mock.patch.object(dk, "frame", return_value=(0, 0, 480, 720, 0)), \
             mock.patch.object(dk.subprocess, "run", side_effect=results), \
             mock.patch.object(dk, "_window_image") as fb:
            out = os.path.join(td, "shot.png")
            dk.shot(out)
            with Image.open(out) as im:
                size = im.size
        fb.assert_not_called()
        self.assertEqual(size, (480, 720))

    def test_shot_raises_wsa_frozen_when_no_route_works(self):
        with tempfile.TemporaryDirectory() as td, \
             mock.patch.object(dk, "frame", return_value=(0, 0, 480, 720, 0)), \
             mock.patch.object(dk.subprocess, "run",
                               side_effect=subprocess.TimeoutExpired(cmd="adb", timeout=20)), \
             mock.patch.object(dk, "_window_image", side_effect=RuntimeError("no window")):
            with self.assertRaisesRegex(dk.WsaFrozenError, "WSA_FROZEN"):
                dk.shot(os.path.join(td, "shot.png"))

    def test_story_auto_cli_stops_on_wsa_frozen(self):
        import story_auto
        taps, out = [], io.StringIO()
        with mock.patch.object(sys, "argv", ["story_auto.py"]), \
             mock.patch.object(story_auto, "watch", side_effect=dk.WsaFrozenError("WSA_FROZEN")), \
             mock.patch.object(story_auto.dk, "tap", side_effect=lambda x, y: taps.append((x, y))), \
             contextlib.redirect_stdout(out):
            story_auto.cli()
        self.assertIn("STOP WSA_FROZEN", out.getvalue())
        self.assertEqual(taps, [])

    def test_story_loop_cli_stops_on_wsa_frozen(self):
        import story_loop
        out = io.StringIO()
        with mock.patch.object(sys, "argv", ["story_loop.py", "4", "440:166"]), \
             mock.patch.object(story_loop, "start", side_effect=dk.WsaFrozenError("WSA_FROZEN")), \
             mock.patch.object(story_loop.story_auto, "watch") as watch, \
             contextlib.redirect_stdout(out):
            story_loop.cli()
        self.assertIn("STOP WSA_FROZEN", out.getvalue())
        watch.assert_not_called()


if __name__ == "__main__":
    unittest.main()
