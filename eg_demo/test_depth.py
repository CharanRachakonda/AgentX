import unittest

from depth import stage_and_marker


class StageTests(unittest.TestCase):
    def test_first_stage(self):
        self.assertEqual(stage_and_marker(0), (0, 10))
        self.assertEqual(stage_and_marker(3), (0, 10))

    def test_fourth_message_enters_middle_stage(self):
        self.assertEqual(stage_and_marker(4)[0], 1)

    def test_before_deep_dive(self):
        self.assertEqual(stage_and_marker(9)[0], 1)

    def test_deep_dive(self):
        self.assertEqual(stage_and_marker(10), (2, 100))
