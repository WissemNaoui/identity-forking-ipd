import unittest
from research.exact_audit import expected_payoff, code_stationary_payoff, paper_stationary_payoff

class ExactAuditTests(unittest.TestCase):
    def test_no_flag_always_gets_temptation(self):
        self.assertAlmostEqual(expected_payoff(1, 0, 0, 0, 5, 30), 5)

    def test_instant_reset_avoids_punishment(self):
        self.assertAlmostEqual(expected_payoff(1, .4, 4, 0, 5, 30), 3.4)
        self.assertLess(paper_stationary_payoff(1, .4, 4), 3)

    def test_finite_horizon_converges_to_correct_stationary(self):
        self.assertAlmostEqual(expected_payoff(.5, .4, 0, 0, 5, 10000), code_stationary_payoff(.5, .4, 0), delta=.001)

    def test_escrow_counterexample(self):
        self.assertGreater(expected_payoff(1, .4, 0, 5.1, 5, 1000), 3)

    def test_no_bond_when_no_flags(self):
        self.assertAlmostEqual(expected_payoff(.5, 0, 0, 5.5, 5, 30), 5)


class IndependentMonteCarloTests(unittest.TestCase):
    def test_escrow_expectation_against_direct_sampling(self):
        import random
        rng = random.Random(48713)
        n, horizon = 30000, 30
        total = 0.0
        for _ in range(n):
            flagged, remaining, payoff = False, 0, 0.0
            for _ in range(horizon):
                payoff += 1 if flagged else 5
                if not flagged and rng.random() < .4:
                    flagged, remaining = True, 0
                if not flagged and remaining:
                    remaining -= 1
                    if remaining == 0:
                        payoff += 5.1
                if flagged and rng.random() < .7:
                    flagged, remaining = False, 5
                    payoff -= 5.1 + .2
            total += payoff / horizon
        self.assertAlmostEqual(total / n, expected_payoff(.7, .4, .2, 5.1, 5, horizon), delta=.025)

if __name__ == '__main__':
    unittest.main()
