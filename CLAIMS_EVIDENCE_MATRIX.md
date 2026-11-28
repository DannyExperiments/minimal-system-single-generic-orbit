# Claims and evidence

| Claim | Status | Evidence and dependencies |
| --- | --- | --- |
| The marked orbit closure is compact, metrizable and minimal | Proved (internally reviewed) | [Proof §1](proof/PROOF.md). Coherent finite-coordinate marks, nested C blocks and uniform recurrence. |
| Two distinct invariant limits have a nonergodic mean, and every translate of the central point is generic for it | Proved (internally reviewed) | [Proof §2](proof/PROOF.md). Summable cylinder errors, uniform actual-block estimates and incomplete-pair bound. |
| Every generic point is a translate of the central point | Proved (internally reviewed) | [Proof §3](proof/PROOF.md). Biased-window exclusion and unique central offsets. |
| The countable generic set is properly Fσ | Proved (internally reviewed) | [Proof, consequence](proof/PROOF.md). Infinite minimality and the Baire category theorem. |
| Early biased windows exclude the affine prefix bounds | Partial formal verification | [Lean source and precise scope](formalization/README.md). No formalization of the ambient dynamical system is claimed. |
| Parameters and margins meet the recorded checks through 100 transitions | Computational diagnostic | [Replay](verification/check_parameters.py) and [receipt](receipts/parameter-check.txt). The all-level estimates are proved analytically. |
