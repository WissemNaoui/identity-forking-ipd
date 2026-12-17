# Anomaly log

Historical audit; these entries record discrepancies discovered after the original work, not predictions registered in advance. See [the audit](research/RESEARCH_AUDIT.md) for assumptions, derivations, and reproducible checks.

- **Timing / Eq. (1):** Expected the paper's Eq. (1) to describe the code; found flagging followed by a possible fork in the same round, unlike the paper's flagged-round-first chain. Under the idealized stationary rare-mutant assumptions, the code-compatible cost boundary is higher by $(R-P)(1-p)/p$ (for $p,q>0$). This is not a demonstrated shift in the finite-population collapse boundary.
- **Expiring escrow:** Expected $B^*=5$ to deter the modeled mutant; found that for $p=1$, $c=0$, $q=0.4$, five-round expiry and the specified idealized stationary process, the non-positive-advantage threshold is $(T-R)/[q(1-(1-q)^k)] = 5.42158\ldots$, not 5. Equality is neutral, not strict deterrence. This is not a general threshold across all forking policies or parameter values.
- **Generation-0 fitness:** Expected a rare mutant in a discriminator population; found 10% forkers and 10% AllD initially. The reported generation-0 $\Delta\pi$ is a mixed-population payoff difference, not rare-mutant fitness.
