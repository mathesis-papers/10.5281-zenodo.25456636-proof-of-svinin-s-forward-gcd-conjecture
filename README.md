# Proof of Svinin's forward gcd conjecture

**Authors:** Haobo Ma, Wenlin Zhang

We prove Svinin's conjecture (arXiv:2611.02309v1, Section 6, p. 10) that the gcd of the two terms at each forward index is a power of two with nondecreasing exponent. We determine exactly when the exponent increases and give sharp bounds for its deviation from n²/20. A three-step test explains why the determinant prime seven never divides either term.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25456637](https://doi.org/10.5281/zenodo.25456637)
- Concept DOI: [https://doi.org/10.5281/zenodo.25456636](https://doi.org/10.5281/zenodo.25456636)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [svinin-2026-forward-gcd](https://mathesis-omega-research.apps.chrono-ai.fun/papers/svinin-2026-forward-gcd?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Proof of Svinin's forward gcd conjecture. Mathesis, version 2. https://doi.org/10.5281/zenodo.25456637

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/ae599f3bba04137557a6b70442ad98013174860d/D5/S1/Recurrence/Algebraic/LaurentSystemGcdPowerOfTwo.lean) | No public receipt |
| Proposition (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/ae599f3bba04137557a6b70442ad98013174860d/D5/S1/Recurrence/Algebraic/LaurentSystemGcdPowerOfTwo.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
