# Seradji & Fallah (2017): access check

Date: 2026-12-17. **Verdict: full-text comparison inconclusive.**

[A Bayesian Game of Whitewashing in Reputation Systems](https://doi.org/10.1093/comjnl/bxx018), *The Computer Journal* 60(8), 1223–1237, develops an incomplete-information multistage game and identifies pseudonym costs and initial reputation supporting cooperation over whitewashing. The [publisher page](https://academic.oup.com/comjnl/article/60/8/1223/3064965) returned the abstract and an access/paywall notice, not the full article. Web searches by title, authors, DOI and PDF surfaced search-indexed excerpts from the publisher page; those describe players choosing cooperation, defection and whitewashing, but do not provide a reliable complete text for checking assumptions or proofs. Search-indexed extracts are not a substitute for full-text review.

| Requested question | What can be established now |
|---|---|
| Joint deterrence and honest participation frontier? | The abstract states deterrence conditions and newcomer initial reputation; it does not let us verify the requested participation/welfare frontier. Unknown. |
| Refundable bond rather than entry fee? | Not determinable from the accessible abstract. Unknown, not absent. |
| Liquidity heterogeneity / capital constraints? | Not determinable from the accessible abstract. Unknown, not absent. |

We cannot conclude that this project is novel or duplicated on these dimensions. Next: obtain a legitimate full copy from the user, institution or authors and compare the model, theorem conditions and figures. This is an access limitation, not evidence that the paper omits these features.

## Update: user-supplied article text

The user subsequently supplied the article text, including Sections 1–6 and Appendices A–D. The source is the user-provided transcription of Seradji & Fallah (2017), not a separately authenticated PDF; mathematical expressions in the pasted text have OCR/formatting damage. The prior access limitation above is retained as a historical record. The findings below concern the supplied text; verify symbol-level formulae against a clean publisher copy before relying on them.

| Question | Comparison with the supplied text |
|---|---|
| Deterrence and entry | **Yes, qualitatively and formally related.** Section 1 identifies excess entry costs and restrictive newcomer reputation as a welfare burden; §4, Theorem 4.1, states sufficient conditions for a perfect Bayesian equilibrium against whitewashing. It sets initial reputation to the lowest level that permits service and imposes a lower bound on identity cost. Section 6 states that nodes have sufficient incentive to join. Condition (1) states `R_ini = 1 − P₀ = 1 − Tr`; conditions (2)–(3) are not transcribed here because the supplied rendering is corrupted. Figure 5 varies identity cost with network benevolence, and Figure 6 compares whitewashing payoffs. These results are not the same as a quantified wealth-constrained participation rate or a bond-versus-probation welfare frontier. No exact equivalence analysis has been completed. |
| Refundable bond? | The stated mechanism is an identity acquisition cost `E_NC`, paid upon re-entry and charged to a whitewasher's payoff (e.g., §3.2 and Lemma 4.3). The supplied model does not describe posting and later refunding escrow, bond expiry, or forfeiture on detected defection. Do not equate that cost with a refundable deposit without additional assumptions. |
| Liquidity and outside options? | The supplied model distinguishes normal and selfish behavior and discusses limited resources and identity costs, but does not specify a distribution of liquid wealth, budget-constrained posting of collateral, a capital lockup opportunity cost, or an explicit outside-option-based entrant participation rate. The paper's statement that normal nodes have incentive to join should not be mistaken for such a distributional participation model. Section 4 explicitly notes that a one-time identity cost has no effect on overall payoff under its time-average criterion; consequently that criterion does not capture a one-time honest-entry burden in the long-run average. |
| Imperfect monitoring? | Section 3.1 states that “the network environment is noiseless” and assumes observed actions. The conclusion names noise leading to wrong trust judgments as future work. The paper's probabilistic newcomer acceptance is not the same as a false-negative or false-positive detection probability. |
| Adaptive attackers? | **Already present.** Sections 1 and 3–4 allow selfish players to cooperate, defect and whitewash and discuss sophisticated whitewashing strategies. The paper claims to consider all strategies; we have not independently verified the theorem or that its proof covers every possible deviation. Adaptive-whitewasher modeling alone is not a new contribution. |

**Scoped verdict:** The precise combination of refundable and expiring collateral, imperfect observation and wealth-constrained participation compared with probation is not the mechanism specified in this supplied paper. This does **not** establish that the combination or any frontier is novel across the literature, or that our one-shot toy reproduces, extends or disproves the 2017 equilibrium. In particular, a different model of detection and deposits requires its own incentive and participation analysis; the identity-cost theorem cannot simply be reused as an escrow theorem.

**Next:** Check other mechanism-design and collateral papers, including those citing Seradji & Fallah. If revisiting their theorem, obtain a clean copy to resolve the corrupted inequalities and verify the proof independently; do not cite the OCR formula as settled.
