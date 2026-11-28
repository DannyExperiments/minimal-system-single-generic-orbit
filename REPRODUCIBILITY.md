# Reproducibility

To check the frozen tree on Linux run `sha256sum -c SHA256SUMS.txt`. On macOS use `shasum -a 256 -c SHA256SUMS.txt`.

The integer diagnostic requires Python 3 and its standard library. From the repository root run `python3 -IB verification/check_parameters.py --levels 100`. Compare the output against receipts/parameter-check.txt.

The formalized arithmetic uses Lean 4.30.0 and the standard library. The command and expected theorem scope are given in [formalization/README.md](formalization/README.md). The source prints the axiom dependencies of both theorems.

The paper was built with Tectonic and BibTeX from paper/main.tex and paper/references.bib. A TeX Live system can rebuild it with `latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex` from the paper directory. A pinned GitHub workflow checks the bibliography and the rebuilt PDF. PDF metadata and fonts may vary with the TeX distribution.

The paper is the proof at all levels. Finite parameter checks extend no quantifier to infinity.
