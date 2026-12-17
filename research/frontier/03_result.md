# Loop 3 result — outside option and lockup cost

**Verdict: matched the pre-run toy claim.** Of 210 fixed grid cells, none simultaneously has non-positive one-shot defection advantage and at least 90% honest participation. The hand cases in [the plan](03_plan.md) match; all four new tests pass. Plan saved before execution; not publicly preregistered. Toy model under illustrative assumptions, not a realistic frontier. All parameters are illustrative, not calibrated.

This result is fully explained by the pre-run inequalities: the 90% wealth requirement forces `B ≤ 1`, while deterring a gain of 2 requires `B ≥ 2/q ≥ 2` for `q ≤ 1`. The honest outside option separately requires `B ≤ 2`, so under the chosen 90% benchmark **wealth affordability is the binding constraint**, not the outside option. At `(q,B)=(1,2)`, honest net payoff equals the outside option and 80% can afford entry; at `(1,1)`, 90% enter but the attacker has a payoff advantage of 1. Equality counts as no positive advantage, not strict deterrence.

No boundary is visible *within* the allowed `q` range under this criterion: the intersection is empty everywhere, analytically as well as on the grid. This is not evidence that every possible bond mechanism, realistic system or policy tradeoff has an empty feasible set. Nor is it a publication or novelty result: the outcome is a direct consequence of assumed payoffs, uniform wealth, participation threshold, asymmetric attacker liquidity/costs and other rules.

Loop 2 already modeled participation through uniform wealth. This loop adds an outside option and cost of locked capital, but does not model dynamic populations, repeated or adaptive whitewashing, probation, false positives, time-varying liquidity, capital costs for the attacker, or welfare. The claimed “frontier” is an intersection of one-shot diagnostic constraints, not an empirically measured phenomenon.

## Reproduce

Python standard library only:

```sh
python3 research/frontier/03_model.py > research/frontier/03_grid.csv
python3 -m unittest discover -s research/frontier -p 'test_*.py' -v
```

The [full grid](03_grid.csv) contains all 210 cells, including failures. No parameter was changed after seeing results. The output is an uncalibrated check and is not confirmatory evidence. Further work needs a genuinely dynamic best-response model, a defined honest net-welfare metric and matched probation baseline, plus a broader prior-work check; these are not implemented here.
