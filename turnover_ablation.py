import time
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sim_identity_forking import run_batch_seeds

if __name__ == "__main__":
    t0 = time.perf_counter()
    mu_vals = np.linspace(0.0, 0.50, 7)

    curves = [
        ("No Fix", dict(bond=0.0, probation_rounds=0)),
        ("Probation (k=3)", dict(bond=0.0, probation_rounds=3)),
        ("Probation (k=5)", dict(bond=0.0, probation_rounds=5)),
        ("Refundable Bond (B=5.5 > B*)", dict(bond=5.5, refund_rounds=5, probation_rounds=0)),
    ]

    records = []
    for name, kw in curves:
        for i, mu in enumerate(mu_vals):
            rows = run_batch_seeds((
                0.9, 0.2, 0.4, 100, 60, 15,
                0.1, 0.1, float(mu),
                kw.get("bond", 0.0), kw.get("refund_rounds", 5),
                kw.get("probation_rounds", 0), 1.0, 50, 5000 + i
            ))
            df_mu = pd.DataFrame(rows)
            records.append({
                "mechanism": name,
                "mu": mu,
                "coop_mean": df_mu["coop_rate"].mean(),
                "coop_std": df_mu["coop_rate"].std(),
                "forker_mean": df_mu["final_forker_frac"].mean(),
            })

    df_slice = pd.DataFrame(records)
    df_slice.to_csv("results_turnover_ablation.csv", index=False)
    print(f"Finished 1D turnover ablation in {time.perf_counter() - t0:.1f}s")

    plt.figure(figsize=(7.5, 4.8))
    for name, _ in curves:
        sub = df_slice[df_slice["mechanism"] == name]
        se = sub["coop_std"] / np.sqrt(50)
        plt.plot(sub["mu"], sub["coop_mean"], marker="o", lw=2, label=name)
        plt.fill_between(sub["mu"], sub["coop_mean"] - 1.96 * se, sub["coop_mean"] + 1.96 * se, alpha=0.15)

    plt.xlabel("Honest Newcomer Turnover Rate ($\\mu$)")
    plt.ylabel("Mean Cooperation Rate ($\\pm 95\\%$ CI)")
    plt.title("Welfare Cost of Stranger Probation vs. Refundable Bond ($p=0.9, c=0.2$)")
    plt.ylim(0.0, 1.05)
    plt.grid(alpha=0.3)
    plt.legend()
    plt.savefig("turnover_crossover.png", dpi=300, bbox_inches="tight")
    print("Saved turnover_crossover.png")
