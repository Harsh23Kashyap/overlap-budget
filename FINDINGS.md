# Overlap Budget: an isolated risk-budget audit

This study reimplements the risk adjustment in Eq. 26 of Avery, da Silva and Jensen’s *Safe Bayesian Optimization with Counterfactual Policies*, arXiv v2. It combines component error budgets as in Eq. 25. It does not run SafeOpt-CPC, construct weighted exchangeability, or falsify the full theorem.

The protocol fixed 48 authored budget cells before scoring. Of these, 44 permit nonnegative adjusted budgets and four are retained as infeasible. Twelve cells have zero component error as a null control. All arithmetic is rational; no original benchmark data or models are used.

| Rule | Saved joint laws | Laws above target | Cells admitting a breach | Largest excess |
|---|---:|---:|---:|---:|
| Eq. 26 | 552 | 100 | 30 | 3/68, about 4.412 percentage points |
| Ordinary union bound | 553 | 0 | 0 | 0 |
| No adjustment | 588 | 544 | 32 | 3/20, or 15 percentage points |

The Eq. 26 independence controls have zero breaches. Counts describe a finite authored census, not real-world frequencies. A separate checker reconstructs 9,900 entries in 2 × (m + 1) atom tables across all 1,693 laws, checks the marginals and conditional probabilities, and rejects four planted corruptions. A same-environment bounded rerun is byte-identical. The first study run and checker both passed.

Default cell 20 has target α = 1/10, two components each with ε = 1/50, and combined e = 1/25. Eq. 26 permits surrogate rate a = 1/16. With disjoint events, the union risk is 41/400, exceeding the target by 1/400, or 0.25 percentage points. The four atom masses are [359/400, 1/16, 1/25, 0]. At independent overlap c = 1/400, the risk is exactly 1/10. The union control permits a = 3/50 and keeps worst-compatible risk at 1/10.

For abstract events A and B, P(A ∪ B) = a + (1 − a)P(B | not A). A conditional bound P(B | not A) ≤ e suffices for the product adjustment; independence is sufficient but not necessary. A marginal bound on B alone does not supply that conditional bound. We set the worst-compatible true event V = A ∪ B for this isolated audit. We do not establish that the full optimizer or its conformal calibration realizes these joint laws. The union bound and dependence arithmetic are standard, not new theory.

A deterministic sign illustration can realize this event decomposition: set U = 0, ω = 0, Y = −1 on A and 0 otherwise, and Ysoc = 1 on B and 0 otherwise. Then Y − U < 0 exactly on A, while Y − Ysoc < 0 exactly on A ∪ B. This does not construct a calibration set, weighted exchangeability or SafeOpt actions.

Raw census SHA-256: `98bd58b545f6d4fab5663954bbbd5fe44cdf435d4fd3be2f4f7105ff645bfeb3`.

The downloaded PDF and direct HTML agree on the theorem’s marginal wording. An earlier search rendering used different finite-horizon wording and was not adopted. UI review corrected a group-role accessibility warning and moved the actual finding onto the opening screen. Remaining manual checks are listed in QUALITY.md.
