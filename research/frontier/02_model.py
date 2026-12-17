"""One-shot feasibility calculation; exact arithmetic and no third-party dependencies."""
import csv
import sys
from fractions import Fraction as F


def evaluate(bond, detection):
    """Return attacker advantage, honest participation and joint feasibility."""
    if bond < 0 or not 0 <= detection <= 1:
        raise ValueError('bond must be nonnegative and detection must be in [0,1]')
    advantage = max(F(0), F(2) - detection * bond)
    participation = max(F(0), F(1) - bond / 10)
    return advantage, participation, advantage == 0 and participation >= F(1, 2)


def main():
    out = csv.writer(sys.stdout, lineterminator='\n')
    out.writerow(['q', 'bond', 'attacker_advantage', 'honest_participation', 'feasible'])
    for q in (F(1, 5), F(2, 5), F(4, 5)):
        for half in range(21):
            b = F(half, 2)
            advantage, participation, feasible = evaluate(b, q)
            out.writerow([f'{float(q):.1f}', f'{float(b):.1f}', f'{float(advantage):.2f}',
                          f'{float(participation):.2f}', int(feasible)])

if __name__ == '__main__':
    main()
