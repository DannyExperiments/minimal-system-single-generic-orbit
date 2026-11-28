# A minimal system with a single orbit of generic points

[![Repository verification](https://github.com/DannyExperiments/minimal-system-single-generic-orbit/actions/workflows/verify.yml/badge.svg)](https://github.com/DannyExperiments/minimal-system-single-generic-orbit/actions/workflows/verify.yml)
[![Parameter diagnostic](https://github.com/DannyExperiments/minimal-system-single-generic-orbit/actions/workflows/parameters.yml/badge.svg)](https://github.com/DannyExperiments/minimal-system-single-generic-orbit/actions/workflows/parameters.yml)
[![Partial Lean check · biased windows](https://github.com/DannyExperiments/minimal-system-single-generic-orbit/actions/workflows/lean.yml/badge.svg)](https://github.com/DannyExperiments/minimal-system-single-generic-orbit/actions/workflows/lean.yml)
[![PDF build](https://github.com/DannyExperiments/minimal-system-single-generic-orbit/actions/workflows/pdf.yml/badge.svg)](https://github.com/DannyExperiments/minimal-system-single-generic-orbit/actions/workflows/pdf.yml)
[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24636060-blue)](https://doi.org/10.5281/zenodo.24636060)

Can a probability on a minimal system have countably infinitely many generic points? **Yes.** In the example here, they are precisely the integer translates of a single point. The system is a compact metrizable homeomorphism. The probability is invariant and nonergodic. A point is generic when its forward averages converge to the prescribed measure for every continuous observable. [Deka’s original question, p. 23](https://ruj.uj.edu.pl/server/api/core/bitstreams/6877d7ea-2501-4a20-88ab-e487d661420d/content#page=25)

[Read the paper (PDF)](paper/main.pdf) · [Full proof](proof/PROOF.md) · [LaTeX](paper/main.tex) · [Literature review](audits/PRIORITY.md)

## Follow the central blocks

![Marked central blocks and biased windows in the construction](figures/guide.gif)

Follow the unique marked C child from level 2 to level 0. Its forward tail contains equal-length A/B pairs whose averages approach the target. A point that leaves the central blocks at infinitely many levels must see long, strongly biased windows close enough to the origin to contradict genericity. The drawing uses schematic block widths.

At the first enlargement the explicit parameters give 195 zeros before the marked central word 01 and 195 copies of 01 after it. The very long zero prefix later helps detect off-center points. From the central origin, the forward tail instead encounters balanced pairs at each successive level.

## What was checked

The [mathematical audit](audits/MATHEMATICS.md) covers minimality, convergence for every continuous observable, exclusion of other generic points, and infinitude of the orbit. The [Lean check](formalization/README.md) proves the numerical biased-window implication. The [parameter diagnostic](verification/check_parameters.py) checks the exact integer arithmetic of the first 100 levels. The full existence theorem is an analytic proof. Internally reviewed, not peer reviewed.

This example also yields a dense generic set that is a countable union of closed sets and fails to be a countable intersection of open sets. [Kwietniak’s related question](https://mathoverflow.net/questions/481312/borel-complexity-of-the-set-of-generic-points-for-an-invariant-measure-in-a-mini)

[Reproduce the checks](REPRODUCIBILITY.md) · [Claims and evidence](CLAIMS_EVIDENCE_MATRIX.md) · [Citation metadata](CITATION.cff)
