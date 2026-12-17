"""Partial independent reconstruction: Axelrod 1980, NOT the full tournament."""
import random

PAY = {(True, True): (3, 3), (True, False): (0, 5),
       (False, True): (5, 0), (False, False): (1, 1)}


def play(left, right, rng, rounds=200):
    a, b = [], []
    x = y = 0
    for turn in range(1, rounds + 1):
        ca, cb = left(a, b, turn, rng), right(b, a, turn, rng)
        pa, pb = PAY[ca, cb]
        x, y = x + pa, y + pb
        a.append(ca)
        b.append(cb)
    return x, y


def tft(own, other, turn, rng):
    return other[-1] if other else True


def friedman(own, other, turn, rng):
    return all(other)


def joss(own, other, turn, rng):
    return (not other or other[-1]) and rng.random() >= 0.1


def random_rule(own, other, turn, rng):
    return rng.random() < 0.5


def joss_table3(own, other, turn, rng):
    # The published Table 3 specifies the outcome, not the RNG seed.
    # Two exploitation draws, at turns 6 and 25; after that both defect.
    return (not other or other[-1]) and turn not in (6, 25)


def main():
    print('Table 3 deterministic path (TFT, JOSS):',
          play(tft, joss_table3, random.Random(0)), 'published: (236, 241)')
    rules = [('TFT', tft), ('Friedman', friedman), ('Joss', joss), ('Random', random_rule)]
    rng = random.Random(1980)
    totals = [0.0] * len(rules)
    # Each unordered pair including self plays five independent 200-turn games.
    # Self games contribute one focal score, not the sum of both players' scores.
    for i, (_, a) in enumerate(rules):
        for j in range(i, len(rules)):
            for _ in range(5):
                x, y = play(a, rules[j][1], rng)
                totals[i] += x / 5
                if i != j:
                    totals[j] += y / 5
    print('\nPartial illustrative tournament; NOT comparable to full published averages')
    print('strategy,score_per_game')
    for (name, _), score in sorted(zip(rules, totals), key=lambda x: -x[1]):
        print(f'{name},{score / len(rules):.1f}')


if __name__ == '__main__':
    main()
