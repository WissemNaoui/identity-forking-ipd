# Identity Forking in Iterated Social Dilemmas

> **Historical research artifact — claims superseded.** The manuscript's analytical timing and escrow claims do not match the implementation in important cases. See the [research audit](research/RESEARCH_AUDIT.md) and [anomaly log](anomalies.md). The original results remain available for inspection, not as validated evidence for the paper's conclusions.

Simulation code and data for **"Identity Forking in Iterated Social Dilemmas: Phase Transitions and Refundable Escrow Countermeasures"** by Wissem Naoui (ORCID: [0009-0005-1370-6103](https://orcid.org/0009-0005-1370-6103)). The [v1.0.0 archive](https://doi.org/10.5281/zenodo.25295470) is the original release and does not include the audit. No corrected archive has been published yet.

## Original claims (historical, not endorsed)

The following is the original README overview, retained as a record of the original claims, **not endorsed conclusions**:

> - Evaluates an evolutionary Iterated Prisoner's Dilemma ($N=100$, $G=60$, 50 random seeds per grid point) with **Discriminators**, **Opportunistic Forkers**, and a non-forking **ALLD** control.
> - Derives and verifies the cooperation collapse boundary $c^*(p) = \frac{T-R}{q} - \frac{R-P}{p}$.
> - Demonstrates why stranger-probation fails under high honest newcomer turnover $\mu$, whereas a refundable escrow bond $B > B^* = \frac{T-R}{q}$ preserves full cooperation ($\bar{C} = 1.000$).

The original figure is marked **SUPERSEDED**: its dashed curve is the paper's equation, not the code-compatible stationary rare-mutant boundary. The bond threshold and the meaning of generation-0 fitness are also qualified in the audit. These findings do not by themselves establish a corrected population-level collapse boundary.

## Audit: what we know now

The timing mismatch changes the idealized rare-mutant boundary; expiring escrow changes the applicable bond threshold; and generation-0 payoff differences are measured in a mixed population, not a rare-mutant experiment. See the [audit](research/RESEARCH_AUDIT.md) for the assumptions and counterexamples.

```sh
python3 research/exact_audit.py
python3 -m unittest discover -s tests -v
```

## Files

- `sim_identity_forking.py`: historical four-sweep experiment.
- `turnover_ablation.py`: historical turnover crossover sweep.
- `results_*.csv`: historical simulation outputs; the turnover ablation CSV is aggregated.
- `phase_transition_4panel.png`, `turnover_crossover.png`: historical figures.
- `research/exact_audit.py`: idealized rare-mutant diagnostics, not a full population replication.

## Historical simulations

The following commands require `pip install -r requirements.txt`. They rerun the original experiments and **overwrite** the tracked result CSVs and figures; use a separate copy if you want to preserve them. The phase figure will retain its superseded warning. The turnover figure and results remain historical, not corrected.

```sh
python3 sim_identity_forking.py
python3 turnover_ablation.py
```
