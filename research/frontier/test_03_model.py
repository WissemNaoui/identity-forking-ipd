import importlib.util
import unittest
from fractions import Fraction as F
from pathlib import Path

spec = importlib.util.spec_from_file_location('outside_model', Path(__file__).with_name('03_model.py'))
model = importlib.util.module_from_spec(spec)
spec.loader.exec_module(model)

class OutsideOptionTests(unittest.TestCase):
    def test_planned_hand_cases(self):
        self.assertEqual(model.evaluate(F(2), F(1)), (F(0), F(4, 5), False))
        self.assertEqual(model.evaluate(F(1), F(1)), (F(1), F(9, 10), False))
        self.assertEqual(model.evaluate(F(4), F(1, 2)), (F(0), F(0), False))

    def test_outside_option_boundary(self):
        self.assertEqual(model.evaluate(F(2), F(1))[1], F(4, 5))
        self.assertEqual(model.evaluate(F(21, 10), F(1))[1], 0)

    def test_full_grid_has_no_feasible_cell(self):
        self.assertFalse(any(model.evaluate(F(b, 2), F(q, 10))[2] for q in range(1,11) for b in range(21)))

    def test_invalid(self):
        for b, q in [(F(-1), F(1)), (F(1), F(-1)), (F(1), F(2))]:
            with self.assertRaises(ValueError):
                model.evaluate(b, q)

if __name__ == '__main__':
    unittest.main()
