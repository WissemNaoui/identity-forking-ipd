# Loop: error recovery in win-stay, lose-shift

## Verdict

**Full 1993 evolutionary result / figure: inconclusive, not reproduced.** **Narrow mechanism check: matched** the prediction that two WSLS players recover after one isolated error while TFT players continue alternating without further errors. An exploratory noisy self-play simulation supports a narrower payoff comparison; it is not a replication of the paper's population result.

The article named in the request is Nowak and Sigmund, [“A strategy of win-stay, lose-shift that outperforms tit-for-tat in the Prisoner's Dilemma game”](https://doi.org/10.1038/364056a0), *Nature* 364, 56–58 (**1993**, not 1992). The publisher's accessible abstract identifies heterogeneous probabilistic strategies, selection and mutation and gives error correction and exploitation of unconditional cooperators as mechanisms. Its full figure, parameters and method were not available through the publisher preview during this run. Therefore a two-strategy self-play game is not presented as the original experiment, and a quantitative figure match cannot be assessed. A later open discussion of the mechanism is Imhof, Fudenberg & Nowak, [“Tit-for-tat or win-stay, lose-shift?”](https://pmc.ncbi.nlm.nih.gov/articles/PMC2460568/), 2007.

## Mechanism, check and oracle

- **Claim:** Starting from mutual cooperation, if exactly one player accidentally defects, then with no more errors two WSLS players restore mutual cooperation after the next round, whereas two TFT players alternate unilateral defection indefinitely.
- **Oracle:** hand-enumerate realized action pairs; `C` = cooperate, `D` = defect. Both choose simultaneously and react to realized preceding actions. WSLS repeats its own action following T or R, switches following P or S. TFT copies the other's last action.
- **Expected:** `CD → DD → CC → CC` for WSLS; `CD → DC → CD → DC ...` for TFT.
- **Result:** exact transitions match; tests exercise each step and payoff-outcome rule. This is a consistency check for a stipulated one-error path, not an independent replication of the evolutionary simulation. The mechanism was known from the literature before running; it was not a blinded prediction.

## Exploratory noisy self-play

We separately simulated self-play, not head-to-head competition: each pair uses the same rule; both start by intending cooperation, then each intended move independently flips with probability 0.01. Agents observe realized prior actions; both errors can occur in a round. Payoffs `(T,R,P,S)=(5,3,1,0)` and 1,000 rounds are **chosen diagnostic settings**, not asserted to be the 1993 figure settings. Python 3.11.2; 1,000 independently seeded pair runs per rule, seeds 10000–10999 for TFT and 20000–20999 for WSLS. Units: total payoff of both players divided by twice the number of rounds. Standard error is across independent pair runs; observations within a game are not treated as independent.

| Self-play rule | Mean payoff/player/round | Monte Carlo standard error |
|---|---:|---:|
| TFT | 2.302004 | 0.006703 |
| WSLS | 2.950443 | 0.000344 |

This comparison does not show that WSLS always beats TFT, nor that it wins a mixed evolutionary population. Finite horizons and initial conditions matter. It does not reproduce the central figure, and it does not test the exploitation mechanism or evolutionary robustness.

## Run

```sh
python3 research/nowak_sigmund_1993/check.py
python3 -m unittest discover -s research/nowak_sigmund_1993 -p 'test_*.py' -v
```

Next: obtain the primary full text and figure/parameters, then independently implement the specified population dynamics before comparing with its figure. Do not tune the diagnostic settings to manufacture agreement.
