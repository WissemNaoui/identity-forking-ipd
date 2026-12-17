"""One-shot toy: wealth affordability, outside option and bond lockup."""
import csv
import sys
from fractions import Fraction as F


def evaluate(bond, q):
    if bond < 0 or not 0 <= q <= 1:
        raise ValueError('bond must be nonnegative; q must be in [0,1]')
    wealth_rate = max(F(0), 1 - bond / 10)
    payoff_ok = F(1) - bond / 10 >= F(4, 5)
    participation = wealth_rate if payoff_ok else F(0)
    advantage = max(F(0), F(2) - q * bond)
    return advantage, participation, advantage == 0 and participation >= F(9, 10)


def main():
    out = csv.writer(sys.stdout, lineterminator='\n')
    out.writerow(['q', 'bond', 'attacker_advantage', 'honest_participation', 'feasible'])
    for tenth in range(1, 11):
        q = F(tenth, 10)
        for half in range(21):
            bond = F(half, 2)
            a, p, feasible = evaluate(bond, q)
            out.writerow([f'{float(q):.1f}', f'{float(bond):.1f}', f'{float(a):.2f}', f'{float(p):.2f}', int(feasible)])

if __name__ == '__main__':
    main()
