# Loop: first Prisoner's Dilemma tournament (partial)

**Verdict: inconclusive for the requested full-tournament replication.** An independently implemented published game matches; the tournament ranking was not reproduced. No external implementation or authors' code was used. The published results were already known before this loop, so this is not a blinded prediction.

## Claim and oracle

The proposed claim was that all 14 submitted strategies plus RANDOM, played in 200-round games in five round robins, reproduce Tit for Tat's first place and the published ordering. The falsifier would be a different first place or materially different ranking after a faithful implementation and checks. We could not implement all the rules faithfully from the available descriptions, so neither success nor failure of this claim has been established.

Source: Robert Axelrod, [“Effective Choice in the Prisoner's Dilemma”](https://esp.mit.edu/download/2dd80247-be60-4e73-b49d-91b5b6988ff0/S12850_axelrod_1980.pdf), *Journal of Conflict Resolution* 24 (1980), pp. 3–25, especially Tables 1–3 and pp. 7–12. Axelrod and Hamilton's [1981 Science paper](https://websites.umich.edu/axe/research/Axelrod%20and%20Hamilton%20EC%201981.pdf) summarizes the first tournament, but refers to the 1980 paper for details: 14 submitted entries **plus RANDOM**, 200 moves per game. The 1980 paper's Table 1 is the payoff matrix; **Table 2** contains the published first-tournament scores and ranking. The 1981 article's Figure 1 is the payoff matrix; its ecological discussion concerns the second tournament, not the first. The proposed “1981 Table 1” ranking oracle was therefore misidentified.

## Independent check

We transcribed the 1980 paper's Table 3 game as a deterministic sequence: JOSS makes exploitation choices at moves 6 and 25; thereafter the two players mutually defect. This tests turn order, retaliation and payoff bookkeeping against an independently published outcome. It does not attempt to infer the original RNG seed, recreate the five random games, or reproduce the tournament.

| Check | Published | Independent script | Verdict |
|---|---:|---:|---|
| Table 3, Tit for Tat vs JOSS, 200 moves | 236 / 241 | 236 / 241 | Match for this fixed path |

`loop.py` also runs a four-rule illustrative tournament (TFT, Friedman, JOSS, RANDOM), five games per pairing including self, with Python seed 1980. This is **not** a reproduction of Table 2: eleven entries are missing and the RNG is not the original. Friedman tops this subset. This does not contradict Tit for Tat's win against the original field.

| Rule | 1980 Table 2 published average (15 rules) | Our partial average (4 rules) |
|---|---:|---:|
| Tit for Tat | 504 | 466.9 |
| Friedman | 473 | 508.5 |
| JOSS | 304 | 286.4 |
| RANDOM | 276 | 346.8 |

The two columns have different opponents and sample realizations; numerical gaps are not replication errors. Table 2 reports averages rounded to whole points. For self-play, the script counts one focal player's payoff in each game rather than summing the two sides. The exact first-move random draw policy for JOSS is an implementation choice; it does not affect the fixed-path Table 3 check.

## The blocking specification gap

The 1981 paper does not spell out the original fourteen programs. The 1980 paper provides details for some strategies but describes Graaskamp as recognizing programs, acting in an “appropriate way,” and giving up when its score is “not very good” without specifying all thresholds and responses in those descriptions; Downing's long-run optimization also leaves implementation choices; other entries are not fully specified there. Inventing those choices, or substituting other strategies, would not be a faithful reconstruction and could change the ranking. We have not established that *no* primary source or archival submission can resolve these gaps.

## Reproduce this partial check

```sh
python3 research/axelrod1980/loop.py
python3 -m unittest discover -s research/axelrod1980 -p 'test_*.py' -v
```

Python 3 standard library only. Four tests cover the published fixed game, two self-play cases and payoff orientation. Random output is from `random.Random(1980)` and should be recorded with Python version for comparisons. Next: locate original submitted decision-rule specifications in primary archival material; if unavailable, document explicit reconstruction choices before implementing them and report sensitivity rather than call the result a faithful replication.
