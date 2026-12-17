import unittest
from check import next_action, simulate

class Tests(unittest.TestCase):
    def test_no_error_selfplay(self):
        for rule in ('tft', 'wsls'):
            self.assertEqual(simulate(rule, 0, 200, 0), 3)

    def test_single_error_recovery(self):
        # Realized first round CD, then no errors. TFT: DC, CD, ...;
        # WSLS: DD, CC, CC, ... . Actions are simultaneous.
        def step(rule, state):
            a, b = state
            return next_action(rule, a, b), next_action(rule, b, a)
        self.assertEqual(step('tft', (1, 0)), (0, 1))
        self.assertEqual(step('tft', (0, 1)), (1, 0))
        self.assertEqual(step('wsls', (1, 0)), (0, 0))
        self.assertEqual(step('wsls', (0, 0)), (1, 1))
        self.assertEqual(step('wsls', (1, 1)), (1, 1))

    def test_wsls_payoff_outcomes(self):
        self.assertEqual([next_action('wsls', *x) for x in ((1,1), (1,0), (0,1), (0,0))], [1,0,0,1])

    def test_repeatable(self):
        self.assertEqual(simulate('wsls', 42, 100, .01), simulate('wsls', 42, 100, .01))

if __name__ == '__main__':
    unittest.main()
