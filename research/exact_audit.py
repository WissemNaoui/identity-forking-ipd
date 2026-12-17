"""Exact expectations for a rare always-defecting mutant against trusted residents.

Mirrors the original simulation's per-round order, not its population dynamics:
play, flag, forfeit, decrement/refund, fork/deposit. Bonds are absent initially,
as in generation 0. Payoffs are undiscounted cash flow; outstanding deposits are
not returned at the finite horizon, matching the original code.
"""
from collections import defaultdict
import csv
import sys


def expected_payoff(p, q, c, bond, refund_rounds, rounds):
    if not (0 <= p <= 1 and 0 <= q <= 1 and c >= 0 and bond >= 0 and refund_rounds >= 1 and rounds >= 1):
        raise ValueError('invalid parameters')
    # state: flagged, remaining escrow rounds (0 means no active bond)
    states = {(False, 0): 1.0}
    total = 0.0
    for _ in range(rounds):
        nxt = defaultdict(float)
        for (flagged, left), mass in states.items():
            total += mass * (1.0 if flagged else 5.0)
            flags = [(True, 1.0)] if flagged else [(True, q), (False, 1 - q)]
            for is_flagged, probability in flags:
                m = mass * probability
                if not m:
                    continue
                # Forfeiture only happens on *new* flags; cost was paid on deposit.
                remaining = 0 if is_flagged and not flagged else left
                if not is_flagged and remaining:
                    remaining -= 1
                    if remaining == 0:
                        total += m * bond
                forks = [(True, p), (False, 1 - p)] if is_flagged else [(False, 1.0)]
                for fork, probability2 in forks:
                    weight = m * probability2
                    if fork:
                        total -= weight * (c + bond)
                        nxt[(False, refund_rounds if bond else 0)] += weight
                    else:
                        nxt[(is_flagged, remaining)] += weight
        states = nxt
    return total / rounds


def code_stationary_payoff(p, q, c):
    """Infinite-horizon payoff with no bond, when p+q(1-p)>0."""
    d = p + q * (1 - p)
    if d == 0:
        raise ValueError('non-ergodic chain')
    return (p * 5 + q * (1 - p) * 1 - p * q * c) / d


def paper_stationary_payoff(p, q, c):
    return (p * 5 + q * 1 - p * q * c) / (p + q)


def main():
    writer = csv.writer(sys.stdout)
    writer.writerow(['p', 'q', 'c', 'bond', 'refund_rounds', 'horizon', 'exact_code_payoff', 'paper_no_bond_stationary', 'code_no_bond_stationary', 'resident_payoff'])
    # Fixed diagnostic cases, not tuned for desired outcomes.
    for p, q, c, bond, k, horizon in [(1, .4, 4, 0, 5, 30), (1, .4, 0, 5.1, 5, 30), (1, .4, 0, 5.1, 5, 1000), (1, .4, 0, 5.5, 5, 1000), (.5, .4, 0, 0, 5, 30), (.5, .4, 0, 0, 5, 1000)]:
        writer.writerow([p, q, c, bond, k, horizon, f'{expected_payoff(p,q,c,bond,k,horizon):.8f}', f'{paper_stationary_payoff(p,q,c):.8f}', f'{code_stationary_payoff(p,q,c):.8f}', 3])

if __name__ == '__main__':
    main()
