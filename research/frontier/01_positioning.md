# Loop 1: positioning a deterrence–participation frontier

**Date:** 2026-12-17
**Status:** exploratory search, not a systematic review or preregistration. The audit's proposed study design is a planning document, not a registered confirmatory protocol.

## Claim and verdict

- **Candidate claim to investigate:** In the literature checked, has anyone characterized the feasibility and welfare trade-off between refundable deposits and newcomer probation, when monitoring is imperfect, liquidity is heterogeneous, and a whitewasher can adapt its actions and resets?
- **Falsifier for a novelty claim:** a prior work specifying those ingredients and deriving or computing the same feasible set and welfare comparison under substantially comparable assumptions.
- **Verdict: inconclusive on novelty.** No exact match was identified in this limited search. That is not evidence of absence; substantial pieces of the broad deterrence–entry trade-off are already established. Do not claim a new frontier until a broader search and full-text checks have been completed.
- **Broad-claim check:** “Whitewashing deterrence trades off against newcomer burden” is already established in the works below and is not an original claim.

## What frontier would mean here

This is a proposed estimand, **not a result**: for each policy, the set of policy parameters and environments in which (1) the best available adaptive deviator does not gain over honest behavior, and (2) honest entrant participation reaches a stated minimum. Compare policies by expected net welfare **including excluded entrants' outside options**, monitoring errors, and capital lockup; identify Pareto-efficient tradeoffs where appropriate. Deterrence, participation and welfare are distinct. Initial candidate axes: bond size, detection quality, liquidity distribution, and turnover; do not assume a (B, μ) plot must contain a boundary or prove policy dominance. This description is not yet a complete model: attacker action space, honest choices, funding, false alarms, timing, discounting, payoffs and policy implementation must be fixed before any quantitative experiment.

## Evidence examined

| Work and access | What it already does | Relevance / limit of this check |
|---|---|---|
| Friedman & Resnick (2001), [The Social Cost of Cheap Pseudonyms](https://doi.org/10.1111/j.1430-9134.2001.00173.x); [1999 working paper](https://www.freehaven.net/anonbib/cache/cheap-pseudonyms.pdf), abstract and introduction | Repeated random matching, identity resets, entry deterrence and a welfare cost of distrusting entrants; explicitly discusses monetary entry fees and exclusion in heterogeneous populations. | The fee–entry trade-off and newcomer probation are not novel. A fee is not automatically equivalent to a refundable deposit with capital lockup and noisy forfeiture. This pass did not establish every later section's coverage of such a mechanism. |
| Feldman, Papadimitriou, Chuang & Stoica (2006), [Free-Riding and Whitewashing in Peer-to-Peer Systems](https://doi.org/10.1109/JSAC.2006.872882); [accessible paper](https://www.mapleprimes.com/DocumentFiles/212903_Answer/Fig_2.pdf), abstract and introductory model; [2004 precursor, §5](https://netecon.seas.harvard.edu/PINS04/Papers/feldman_04.pdf) | Heterogeneous willingness to contribute, exclusion and service penalties, whitewashing, turnover and social performance; the precursor explicitly uses type-neutral turnover. | Closely anticipates turnover and newcomer costs. Behavioral generosity heterogeneity is not the same as heterogeneous liquidity. Full 2006 article has not been exhaustively checked for an equivalent comparison. |
| Seradji & Fallah (2017), [A Bayesian Game of Whitewashing in Reputation Systems](https://doi.org/10.1093/comjnl/bxx018); publisher abstract | Incomplete-information multistage game; finds conditions on pseudonym cost and newcomer reputation supporting cooperation over whitewashing. | Very close strategic baseline. Abstract does not establish whether it includes refundable bonds or capital constraints; full article requires checking. Do not infer absence from the abstract. |
| Zeynalvand et al. (2021), [A Blockchain-Enabled Quantitative Approach to Trust and Reputation Management with Sparse Evidence](https://www.ifaamas.org/Proceedings/aamas2021/pdfs/p1707.pdf), extended abstract §§1–2 | Uses transaction fees and influencer publicity as a “whitewashing deposit” and simulates attack cost. | This is an accumulated publicity/transaction-cost construct, not necessarily a refundable escrow posted and forfeited by an entrant. It demonstrates close modern terminology, not a direct implementation of the proposed bond–probation welfare comparison. Full papers cited there remain unchecked. |

## Search record and limitations

Searches performed 2026-12-17 using web search with phrases covering: “whitewashing reputation security deposit liquidity constraint collateral newcomer participation detection false positive”; “whitewashing attacks refundable deposits imperfect monitoring entry costs welfare reputation systems”; and the titles and authors of Friedman–Resnick and Feldman et al. Results include 2021 work above and other potentially relevant papers; this was targeted discovery, **not exhaustive**. Publisher/working-paper abstracts and accessible passages are identified in the table; no full-text conclusion should be attributed to a paper read only in abstract. Search engines, institutional access, and adjacent fields (mechanism design, credit constraints, deposits and false positives) limit coverage.

The existing research audit had already suggested the idea; this is retrospective exploratory positioning, not a claim fixed before reading the papers. The idea has not been shown novel, useful, or publishable. The 1993-paper search limitation in an earlier loop was lack of accessible full text, **not** proof that its method was unspecified. Two incomplete reconstructions do not establish that classic papers in general cannot be reproduced.

## Next loop: minimal model design

Write a small, explicitly scoped model, including action timing, agent choices, budget and payoff accounting, and assumptions needed for each comparison. Fix one diagnostic case *before running it*, with a hand-computable benchmark and a falsifier. If there is no feasible region under that model, report it; if there is, report that result only for the specified assumptions. Do not call a model-derived boundary a literature gap or change parameters to make it appear. Before novelty claims, trace citations of the 2017 strategic paper and investigate deposit, collateral and liquidity-constrained participation literature more broadly.
