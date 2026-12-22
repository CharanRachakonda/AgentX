import unittest

from depth import stage_and_marker


class ProgressTests(unittest.TestCase):
    def test_middle_marker_is_fifty_five(self):
        self.assertEqual(stage_and_marker(6), (1, 55))
