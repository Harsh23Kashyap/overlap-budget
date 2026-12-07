# Overlap Budget

An exact event ledger for inspecting the overlap assumption in a risk-budget calculation, inspired by Avery, Bruno Castro da Silva and Jensen’s arXiv preprint. It reimplements Eq. 26 in isolation, rather than the full SafeOpt-CPC algorithm.

Live website: https://harsh23kashyap.github.io/overlap-budget/

Change the target, component error budget, component count, budget rule and event overlap. Compare disjoint, independent and maximum-overlap laws. Inspect all four joint masses, the conditional failure probability and the union risk. Export a selected law as JSON/CSV, or download the complete census. All 48 cells and 1,693 laws are authored; four infeasible cells remain visible. The application replays saved results. No model or external inference runs.

## Reproduce

Python 3, standard library only:

```sh
python3 run.py
python3 check.py
python3 build.py
python3 -m http.server 8000 --directory website
```

Open localhost:8000. The checker independently reconstructs component atom tables and rejects four planted corruptions. The original protocol and input hashes were sealed before scoring. Same-environment byte reproduction passed; no fresh-environment reproduction is claimed.

See PROTOCOL.md, FINDINGS.md, SOURCES.md, QUALITY.md and PUBLICATION_MANIFEST.json. The original paper’s code link is redacted in the reviewed version, and no verified target repository was acquired. Its benchmarks were not run.

A compatible abstract law does not prove that SafeOpt realizes it. Conditional and marginal failure bounds are different assumptions. This is standard probability arithmetic, without a clinical recommendation, population-frequency estimate or claim that the full theorem is false.
