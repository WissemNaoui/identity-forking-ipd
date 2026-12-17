import os
import time
import multiprocessing as mp
from concurrent.futures import ProcessPoolExecutor
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

T, R, P, S = 5.0, 3.0, 1.0, 0.0
PAYOFF_LUT = np.array([P, T, S, R], dtype=np.float64)


def run_batch_seeds(task_args):
    (
        p, c, q, n_agents, n_gens, rounds_per_gen,
        init_forker_frac, init_alld_frac, turnover_mu,
        bond, refund_rounds, probation_rounds, beta, n_seeds, base_seed
    ) = task_args

    rng = np.random.default_rng(base_seed)
    S_cnt = n_seeds
    N = n_agents
    rows = np.arange(S_cnt)[:, None]

    n_fork = int(N * init_forker_frac)
    n_alld = int(N * init_alld_frac)
    strat_template = np.zeros(N, dtype=np.int8)
    strat_template[:n_fork] = 1
    strat_template[n_fork:n_fork + n_alld] = 2

    strat = np.tile(strat_template, (S_cnt, 1))
    init_perm = np.argsort(rng.random((S_cnt, N)), axis=1)
    strat = strat[rows, init_perm]

    n_turn = int(round(N * turnover_mu))
    coop_sum = np.zeros(S_cnt, dtype=np.float64)
    gen0_invasion = np.zeros(S_cnt, dtype=np.float64)
    reset_dur_samples = []

    for gen in range(n_gens):
        payoffs = np.zeros((S_cnt, N), dtype=np.float64)
        flagged = np.zeros((S_cnt, N), dtype=bool)
        probation = np.zeros((S_cnt, N), dtype=np.int32)
        has_bond = np.zeros((S_cnt, N), dtype=bool)
        escrow_left = np.zeros((S_cnt, N), dtype=np.int32)
        time_since_flag = np.zeros((S_cnt, N), dtype=np.int32)

        if gen >= 1 and n_turn > 0:
            turn_idx = np.argsort(rng.random((S_cnt, N)), axis=1)[:, :n_turn]
            strat[rows, turn_idx] = 0
            flagged[rows, turn_idx] = False
            time_since_flag[rows, turn_idx] = 0
            probation[rows, turn_idx] = probation_rounds
            if bond > 0.0:
                payoffs[rows, turn_idx] -= bond
                has_bond[rows, turn_idx] = True
                escrow_left[rows, turn_idx] = refund_rounds

        total_coop_gen = np.zeros(S_cnt, dtype=np.float64)

        for _ in range(rounds_per_gen):
            perm = np.argsort(rng.random((S_cnt, N)), axis=1)
            i_idx = perm[:, 0::2]
            j_idx = perm[:, 1::2]

            trust_j = (~flagged[rows, j_idx]) & (probation[rows, j_idx] == 0)
            trust_i = (~flagged[rows, i_idx]) & (probation[rows, i_idx] == 0)

            act_i = ((strat[rows, i_idx] == 0) & trust_j).astype(np.int8)
            act_j = ((strat[rows, j_idx] == 0) & trust_i).astype(np.int8)

            total_coop_gen += act_i.sum(axis=1) + act_j.sum(axis=1)

            payoffs[rows, i_idx] += PAYOFF_LUT[act_i * 2 + act_j]
            payoffs[rows, j_idx] += PAYOFF_LUT[act_j * 2 + act_i]

            unjust_def = np.zeros((S_cnt, N), dtype=bool)
            unjust_def[rows, i_idx] = (act_i == 0) & trust_j
            unjust_def[rows, j_idx] = (act_j == 0) & trust_i

            newly_flagged = (~flagged) & unjust_def & (rng.random((S_cnt, N)) < q)
            flagged |= newly_flagged

            if bond > 0.0:
                has_bond[newly_flagged] = False
                escrow_left[newly_flagged] = 0

            time_since_flag[flagged] += 1
            probation[probation > 0] -= 1

            if bond > 0.0:
                active_bond = has_bond & (~flagged)
                escrow_left[active_bond] -= 1
                refund_mask = active_bond & (escrow_left <= 0)
                if np.any(refund_mask):
                    payoffs[refund_mask] += bond
                    has_bond[refund_mask] = False

            wants_fork = (strat == 1) & flagged & (rng.random((S_cnt, N)) < p)
            if np.any(wants_fork):
                reset_dur_samples.append(time_since_flag[wants_fork])
                flagged[wants_fork] = False
                time_since_flag[wants_fork] = 0
                probation[wants_fork] = probation_rounds
                payoffs[wants_fork] -= c
                if bond > 0.0:
                    payoffs[wants_fork] -= bond
                    has_bond[wants_fork] = True
                    escrow_left[wants_fork] = refund_rounds

        if gen >= n_gens // 2:
            coop_sum += total_coop_gen / (N * rounds_per_gen)

        if gen == 0:
            is_fork = strat == 1
            is_disc = strat == 0
            mean_fork = (payoffs * is_fork).sum(axis=1) / np.maximum(is_fork.sum(axis=1), 1)
            mean_disc = (payoffs * is_disc).sum(axis=1) / np.maximum(is_disc.sum(axis=1), 1)
            gen0_invasion = (mean_fork - mean_disc) / rounds_per_gen

        models = rng.integers(0, N, size=(S_cnt, N))
        diff = (payoffs[rows, models] - payoffs) / rounds_per_gen
        adopt_prob = 1.0 / (1.0 + np.exp(-np.clip(beta * diff, -20.0, 20.0)))
        adopt = rng.random((S_cnt, N)) < adopt_prob
        strat = np.where(adopt, strat[rows, models], strat)

    if reset_dur_samples:
        rep_half_life = float(np.median(np.concatenate(reset_dur_samples)))
    else:
        rep_half_life = np.inf

    steady_gens = n_gens - (n_gens // 2)
    coop_per_seed = coop_sum / steady_gens
    fork_frac_per_seed = (strat == 1).mean(axis=1)
    alld_frac_per_seed = (strat == 2).mean(axis=1)

    rows_out = []
    for s in range(S_cnt):
        rows_out.append({
            "p": p,
            "c": c,
            "seed": s,
            "coop_rate": float(coop_per_seed[s]),
            "invasion_fitness": float(gen0_invasion[s]),
            "rep_half_life": rep_half_life,
            "final_forker_frac": float(fork_frac_per_seed[s]),
            "final_alld_frac": float(alld_frac_per_seed[s]),
        })
    return rows_out


def sweep_parallel(
    p_vals, c_vals, n_seeds=50, q=0.4, n_agents=100, n_gens=60,
    rounds_per_gen=30, init_forker_frac=0.1, init_alld_frac=0.1,
    turnover_mu=0.0, bond=0.0, refund_rounds=5, probation_rounds=0, beta=1.0
):
    tasks = []
    idx = 0
    for p in p_vals:
        for c in c_vals:
            tasks.append((
                float(p), float(c), q, n_agents, n_gens, rounds_per_gen,
                init_forker_frac, init_alld_frac, turnover_mu,
                bond, refund_rounds, probation_rounds, beta, n_seeds, 10000 + idx
            ))
            idx += 1

    ctx = mp.get_context("fork") if "fork" in mp.get_all_start_methods() else None
    n_workers = min(os.cpu_count() or 2, len(tasks))

    all_rows = []
    with ProcessPoolExecutor(max_workers=n_workers, mp_context=ctx) as ex:
        for chunk in ex.map(run_batch_seeds, tasks):
            all_rows.extend(chunk)
    return pd.DataFrame(all_rows)


if __name__ == "__main__":
    t0 = time.perf_counter()
    p_vals = np.linspace(0.1, 1.0, 10)
    c_vals = np.linspace(0.0, 4.0, 9)

    configs = [
        ("Baseline (No Churn, ALLD Control)", "results_baseline.csv",
         dict(turnover_mu=0.0, bond=0.0, probation_rounds=0)),
        ("Turnover Only (mu=10%, No Fix)", "results_turnover.csv",
         dict(turnover_mu=0.10, bond=0.0, probation_rounds=0)),
        ("2005 Fix: Probation k=3 (mu=10%)", "results_probation.csv",
         dict(turnover_mu=0.10, bond=0.0, probation_rounds=3)),
        ("Our Fix: Refundable Bond B=3 (mu=10%)", "results_bond.csv",
         dict(turnover_mu=0.10, bond=3.0, refund_rounds=5, probation_rounds=0)),
    ]

    dfs = {}
    for label, csv_name, kw in configs:
        ts = time.perf_counter()
        df = sweep_parallel(p_vals, c_vals, n_seeds=50, **kw)
        df.to_csv(csv_name, index=False)
        dfs[label] = df
        hl = df["rep_half_life"].replace(np.inf, np.nan).median()
        print(
            f"[{time.perf_counter() - ts:5.1f}s] {label} | "
            f"Mean Coop={df['coop_rate'].mean():.3f} | "
            f"Forker={df['final_forker_frac'].mean():.3f} | "
            f"ALLD={df['final_alld_frac'].mean():.3f} | "
            f"InvFit={df['invasion_fitness'].mean():.3f} | t_1/2={hl}"
        )

    print(f"Total elapsed time for 4 sweeps (18,000 sims): {time.perf_counter() - t0:.1f}s")

    fig, axes = plt.subplots(2, 2, figsize=(11.5, 8.5), sharex=True, sharey=True)
    p_line = np.linspace(0.1, 1.0, 200)
    c_crit = (T - R) / 0.4 - (R - P) / p_line

    for ax, (label, _, _) in zip(axes.ravel(), configs):
        df = dfs[label]
        piv = df.groupby(["c", "p"])["coop_rate"].mean().unstack()
        im = ax.imshow(
            piv.values, origin="lower", aspect="auto",
            extent=[p_vals[0], p_vals[-1], c_vals[0], c_vals[-1]],
            vmin=0.0, vmax=1.0, cmap="viridis"
        )
        ax.plot(p_line, c_crit, "w--", lw=1.8, label=r"Analytical $c^*(p)$")
        ax.set_ylim(c_vals[0], c_vals[-1])
        ax.set_title(label, fontsize=11)
        ax.legend(loc="upper left", fontsize=9)

    axes[1, 0].set_xlabel("Fork Probability ($p$)")
    axes[1, 1].set_xlabel("Fork Probability ($p$)")
    axes[0, 0].set_ylabel("Identity Cost ($c$)")
    axes[1, 0].set_ylabel("Identity Cost ($c$)")
    fig.colorbar(im, ax=axes.ravel().tolist(), label="Mean Cooperation Rate", shrink=0.85)
    fig.text(0.5, 1.02, "SUPERSEDED — analytical overlay does not match simulation",
             ha="center", va="bottom", color="darkred", fontsize=15, weight="bold")
    plt.savefig("phase_transition_4panel.png", dpi=300, bbox_inches="tight")
    print("Saved phase_transition_4panel.png")
