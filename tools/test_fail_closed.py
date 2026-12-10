"""Offline regression tests: an unknown screen is never tapped (fail closed).

Synthetic screenshots and committed templates only; this never touches the live game.
usage: py -3.13 tools/test_fail_closed.py
"""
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


class KnownScreensStillGetTheirSafeTap(unittest.TestCase):
    def test_dokkan_pass_popup_taps_its_ok(self):
        im = synthetic_screen("dokkan_pass_ok")
        self.assertEqual(auto.classify_image(im), ("close", (240, 562)))

    def test_stage_result_is_ok_not_attempt_again(self):
        im = synthetic_screen("attempt_again", "result_ok")
        self.assertEqual(auto.classify_image(im), ("result", None))


if __name__ == "__main__":
    unittest.main()
