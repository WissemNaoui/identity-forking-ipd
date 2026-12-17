import importlib.util
import unittest
from fractions import Fraction as F
from pathlib import Path

spec = importlib.util.spec_from_file_location('frontier_model', Path(__file__).with_name('02_model.py'))
model = importlib.util.module_from_spec(spec)
spec.loader.exec_module(model)

class FrontierModelTests(unittest.TestCase):
    def test_hand_cases(self):
        self.assertEqual(model.evaluate(F(5), F(2, 5)), (F(0), F(1, 2), True))
        self.assertEqual(model.evaluate(F(5), F(1, 5)), (F(1), F(1, 2), False))
        self.assertEqual(model.evaluate(F(5, 2), F(4, 5)), (F(0), F(3, 4), True))

    def test_zero_detection_and_insufficient_liquidity(self):
        self.assertEqual(model.evaluate(F(10), F(0)), (F(2), F(0), False))
        self.assertEqual(model.evaluate(F(11), F(1)), (F(0), F(0), False))

    def test_grid_against_separately_stated_inequalities(self):
        for q in [F(1, 5), F(2, 5), F(4, 5)]:
            for half in range(21):
                b = F(half, 2)
                self.assertEqual(model.evaluate(b, q)[2], 2 <= q*b and b <= 5)

    def test_input_validation(self):
        for b, q in [(F(-1), F(1, 2)), (F(1), F(-1)), (F(1), F(2))]:
            with self.assertRaises(ValueError):
                model.evaluate(b, q)

if __name__ == '__main__':
    unittest.main()
