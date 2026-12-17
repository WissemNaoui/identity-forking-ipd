import random
import unittest
from loop import play, tft, friedman, joss_table3

class Tests(unittest.TestCase):
    def test_table3(self):
        self.assertEqual(play(tft, joss_table3, random.Random(0)), (236, 241))

    def test_tft_self(self):
        self.assertEqual(play(tft, tft, random.Random(0)), (600, 600))

    def test_friedman_self(self):
        self.assertEqual(play(friedman, friedman, random.Random(0)), (600, 600))

    def test_score_orientation(self):
        always_defect = lambda own, other, turn, rng: False
        always_cooperate = lambda own, other, turn, rng: True
        self.assertEqual(play(always_defect, always_cooperate, random.Random(0)), (1000, 0))

if __name__ == '__main__':
    unittest.main()
