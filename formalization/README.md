# Lean scope

Lean 4.30.0 with its shipped standard library checks the biased-window obstruction in natural-number arithmetic. Let s(m) count the ones in the first m symbols. If the prefix frequencies converge to a number in [31/64, 33/64], they eventually belong to [15/32, 17/32]. A fixed additive error b in the scaled counts absorbs all earlier prefixes.

The theorem windowBounds shows that with those affine bounds on every prefix, a window of length l starting at j ≤ l has frequency in [1/4, 3/4] whenever 2b ≤ l. The second theorem biasedWindowsExcludePrefixBounds takes the contrapositive for arbitrarily large biased windows. In the construction the window frequency is eventually below 1/4 or above 3/4 whenever the origin is outside the central block. These two formal lemmas support the exclusion step. Construction of the marked system, minimality, the measure limits, and the full orbit characterization are proved in the paper.

Run from this directory with the pinned lean binary:

    lean -DwarningAsError=true Window.lean

Both declarations report propext, Classical.choice, and Quot.sound. They use no custom axioms.
