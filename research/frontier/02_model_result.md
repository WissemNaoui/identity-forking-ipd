# Loop 2 result: one-shot bond feasibility

**Verdict: the stipulated finite-grid claim matched.** This is an arithmetic implementation check of the [plan written before execution](02_model_plan.md), not evidence that the broader whitewashing mechanism works.

| Detection q | Feasible bond sizes B on the frozen 0.5 grid |
|---:|---|
| 0.2 | None |
| 0.4 | 5.0 |
| 0.8 | 2.5, 3.0, 3.5, 4.0, 4.5, 5.0 |

All 63 cells are in [02_grid.csv](02_grid.csv). At q=0.4 the single feasible point is neutral: the defector is indifferent, so the model does **not** predict zero actual defection. The hand-calculated cases and four tests pass. The continuous feasible intervals `B ∈ [2/q, 5]` for `q ≥ 0.4` were derived from the model before executing the grid; this calculation simply confirms them on the specified grid. It is a simple monotonic constraint intersection, not an independent or surprising frontier finding.

## Reproduce

Requires Python 3 standard library:

```sh
python3 research/frontier/02_model.py > research/frontier/02_grid.csv
python3 -m unittest discover -s research/frontier -p 'test_*.py' -v
```

## Limits and next check

This is a single decision, not a small simulated population. It has no turnover μ, repeated defection, meaningful reset decision, bond expiration exploitation, false positives, liquidity heterogeneity among attackers, or opportunity cost; the delay k has no effect under the assumptions. It does not compare probation or compute welfare, and it is not the model proposed in the original research question. Existence in this toy is not evidence of feasibility in the richer model or of novelty.

Next, explicitly specify a repeated model in which a defector chooses whether and when to reset, and where escrow may expire; include cash conservation and a hand-verified short horizon before comparing with this toy. Independently specify a participation rule for entrants with finite liquidity and lockup cost, then test it on known boundary cases. Turnover must be tied to a defined arrival/departure process before plotting anything against μ.
