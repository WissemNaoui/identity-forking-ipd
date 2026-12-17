# Loop 2: one-shot bond feasibility — plan written before execution

## Scope

This is an intentionally simplified **one-shot diagnostic**, not the requested dynamic population model. There is one potential defector, a continuum of prospective honest entrants, and one interaction per participant. There is no random matching, imitation, turnover, repeated resetting, post-refund defection, or probation. It cannot answer the broader adaptive-whitewashing question. In particular, refund delay `k` has no effect here because there is no discounting, capital opportunity cost, or action between deposit and refund. This is an upper-bound-style idealization of frictionless escrow, not a bound proved for all richer models.

## Rules fixed before running

- A bond `B ≥ 0` must be posted before a participant acts. An honest entrant's liquid wealth `L` is uniformly distributed on `[0,10]`; they participate iff `L ≥ B`. Participation is measured among all potential honest entrants. Deposited funds are returned to honest agents with certainty and can be locked for `k=2` periods at zero opportunity cost. Honest participation gives a strictly positive unspecified benefit over the outside option when the agent can afford the bond; otherwise it is infeasible.
- The prospective defector has unlimited liquidity. It may abstain, behave honestly, or defect once. Relative to honest behavior, defection yields gain `g=2`; detection occurs with probability `q` and forfeits `B`. Undetected deposits are refunded after `k=2`. In this diagnostic only, reset cost `c=0` and no repeat interaction is permitted. There are no false positives, fees, operating costs, time discounting or recovery of more than the bond.
- The defector chooses its best available action after observing policy. Its advantage relative to honest behavior is `max(0, g-qB)`; abstention is assumed not to yield more than the honest baseline. Indifference counts as **no positive advantage**, not strict deterrence. At equality an indifferent attacker might still defect.
- Honest participation is `max(0,1-B/10)` for nonnegative `B`. The requirement is at least 50%. The 50% benchmark is a diagnostic choice, not a welfare or policy target. There is no welfare or probation comparison.

## Frozen check

- **Claim:** Among the fixed grid `q ∈ {0.2, 0.4, 0.8}`, `B ∈ {0, 0.5, ..., 10}`, at least one pair yields zero positive defection advantage and honest participation ≥ 50%.
- **Falsifier:** Exhaustive evaluation of every grid cell under these stated rules finds none. This falsifies only the finite-grid claim, not the existence of feasible values outside the grid or the broader research question.
- **Hand oracle:** At `(q,B)=(0.4,5)`, `2 - qB = 0`, and `1-B/10 = 0.5`, so the point is feasible at equality. At `(0.2,5)`, advantage is `1`, so it is not. At `(0.8,2.5)`, advantage is `0` and participation is `0.75`.
- **Continuous prediction derived from these stipulated rules:** deterrence requires `B ≥ 2/q` for `q>0`; participation requires `B ≤ 5`. Thus the feasible interval is `[2/q,5]` when `q ≥ 0.4`, otherwise empty. At `q=0`, no bond deters a strictly positive one-shot gain. This is a direct consequence of assumptions, not a new theory or independently validated prediction. The grid is a numerical implementation check, not an empirical discovery.

**Outcome:** pending execution. The broader frontier's novelty and utility remain unresolved.
