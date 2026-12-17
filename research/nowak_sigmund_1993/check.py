"""Illustrative noisy self-play check, not a reconstruction of the 1993 figure."""
import random

PAY = {(1, 1): (3, 3), (1, 0): (0, 5), (0, 1): (5, 0), (0, 0): (1, 1)}


def next_action(rule, own, other):
    if rule == 'tft':
        return other
    if rule == 'wsls':
        return int(own == other)
    raise ValueError(rule)


def simulate(rule, seed, rounds, error):
    rng = random.Random(seed)
    a = b = 1
    total = 0
    for _ in range(rounds):
        # a and b are intended actions; both use realized preceding outcomes.
        ra = a ^ (rng.random() < error)
        rb = b ^ (rng.random() < error)
        score = PAY[ra, rb]
        total += sum(score)
        a, b = next_action(rule, ra, rb), next_action(rule, rb, ra)
    return total / (2 * rounds)


def mean_and_se(values):
    n = len(values)
    mean = sum(values) / n
    var = sum((x - mean) ** 2 for x in values) / (n - 1)
    return mean, (var / n) ** 0.5


def main():
    # Exploratory settings, not claimed to be those of the 1993 figure.
    n, rounds, error = 1000, 1000, 0.01
    print('rule,runs,rounds,error,mean_payoff_per_player_round,mc_standard_error')
    for rule, base in [('tft', 10000), ('wsls', 20000)]:
        mean, se = mean_and_se([simulate(rule, base + i, rounds, error) for i in range(n)])
        print(f'{rule},{n},{rounds},{error},{mean:.6f},{se:.6f}')

if __name__ == '__main__':
    main()
