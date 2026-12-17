# Identity Forking in Iterated Social Dilemmas

> **Research integrity notice:** The manuscript’s analytical timing and escrow claims do not match the implementation in important cases. See [research/RESEARCH_AUDIT.md](research/RESEARCH_AUDIT.md) for reproducible counterexamples, limitations, and a proposed research plan. The original scripts and outputs are retained as historical artifacts.

Simulation code and CSV data for **"Identity Forking in Iterated Social Dilemmas: Phase Transitions and Refundable Escrow Countermeasures"** by Wissem Naoui (ORCID: [0009-0005-1370-6103](https://orcid.org/0009-0005-1370-6103)).

## Overview
- Evaluates an evolutionary Iterated Prisoner's Dilemma ($N=100$, $G=60$, 50 random seeds per grid point) with **Discriminators**, **Opportunistic Forkers**, and a non-forking **ALLD** control.
- Derives and verifies the cooperation collapse boundary $c^*(p) = \frac{T-R}{q} - \frac{R-P}{p}$.
- Demonstrates why stranger-probation fails under high honest newcomer turnover $\mu$, whereas a refundable escrow bond $B > B^* = \frac{T-R}{q}$ preserves full cooperation ($\bar{C} = 1.000$).

## Quickstart

    pip install -r requirements.txt
    python3 sim_identity_forking.py
    python3 turnover_ablation.py

## Included Files
- `sim_identity_forking.py`: Parallelized 4-sweep $(p, c)$ experiment (18,000 simulations).
- `turnover_ablation.py`: Turnover crossover sweep ($\mu \in [0, 0.5]$).
- `results_*.csv`: Raw per-seed simulation outputs.
- `phase_transition_4panel.png`, `turnover_crossover.png`: Paper figures.
