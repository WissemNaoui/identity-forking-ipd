# Loop 3 plan — outside option and lockup cost

Written before running the new grid. This is a fixed local exploratory protocol, **not a public preregistration**. It builds on Loop 2, which already had uniform wealth and an affordability-based participation constraint; the additions are an explicit outside option and linear opportunity cost. Any subsequent change to the plan or parameter values must be separately recorded.

## Model and assumptions

Single entry and one action, not a repeated game or simulation of turnover or whitewashing. Honest entrant wealth W is uniformly distributed on [0,10], unchanged from Loop 2. A mandatory bond B is fully refundable to honest entrants after k=2 periods, with no false positive. No borrowing is available. Honest entry yields benefit 1 relative to a zero baseline, minus total lockup opportunity cost 0.1B; outside option is 0.8. An entrant participates iff W ≥ B and 1 - 0.1B ≥ 0.8; ties enter. The rate is P(W ≥ B) times this payoff condition. Benefit, outside option and cost are fixed model assumptions, not measured data. There is no dynamic updating, no additional wealth benefit from holding outside assets, and k only matters through the stipulated total cost rate 0.1; it is not independently varied.

The attacker has unlimited liquidity and pays no lockup cost, an intentionally conservative asymmetry; it chooses between a single defection, cooperation and abstention. Relative to cooperation, one defection earns 2 and forfeits B with detection probability q. Abstention is assumed not to exceed cooperation's payoff. Positive deviation advantage is max(0, 2-qB). No positive advantage counts as deterrence but allows defection at indifference. Other dishonest actions, repeated choices, reset costs and bond expiration are not modeled.

## Frozen grid and success criterion

- q ∈ {0.1, 0.2, ..., 1.0}; B ∈ {0, 0.5, ..., 10}; include all 210 cells.
- Feasible means attacker advantage ≤ 0 and honest participation ≥ 0.90. This is a diagnostic threshold, not an empirical or normative target.
- **Claim:** No cell on this frozen grid is feasible.
- **Falsifier:** Any one cell is feasible by both conditions under the rules above. A grid result does not establish conclusions outside the grid; the full continuous parameter domain can be checked analytically for this toy.
- **Hand oracle:** At q=1, B=2 yields zero attacker advantage and participation 0.8 (outside payoff equal); it is infeasible. At q=1, B=1 yields participation 0.9 and positive attacker advantage 1. At q=0.5, B=4 yields no attacker advantage but zero participation because honest net payoff is below the outside option.
- **Analytic prediction:** For B≥0, honest participation ≥0.9 requires B≤1 (and the outside-option constraint B≤2). No positive attacker advantage requires B≥2/q ≥2 for q≤1. Their intersection is empty in the entire physically allowed q∈[0,1] range. Affordability is binding under the 90% participation target; the outside option further excludes entrants at larger B but is not the first binding constraint. This prediction is derived mechanically from chosen assumptions and is not a novelty claim.

**Next:** execute exact-arithmetic grid and independent hand-case tests; report results and limitations without tuning.
