# Proof of Svinin's forward gcd conjecture

`note.tex` contains the complete typeset source and its bibliography. Build
it with Tectonic 0.17.0 (`tectonic note.tex`) or with two passes of
`pdflatex note.tex`. No external bibliography file is needed.

Run `python3 verify.py` to check the mod-7 cycle and first-zero criterion on all 46,656 unit seeds, the five polynomial
identities underlying the ratio transition, the two mod-8 chart transitions,
and the valuation recurrences coefficient by coefficient. The script also
checks the initial segment through index 100 by exact integer arithmetic.
The note gives the induction that extends the residue and valuation
arguments to every forward index.

The pinned `LaurentSystemGcdPowerOfTwo.result` declaration proves existence,
integrality, and the power-of-two and monotonicity assertions for the positive
rational forward orbit. `LaurentSystemResidueChart.chart_transition` proves
the residue transition and ratio valuations. Forward uniqueness follows by
successive division. The general prime criterion, backward example, sharp bounds and equality cases have written proofs.

The note is licensed under CC BY 4.0.
