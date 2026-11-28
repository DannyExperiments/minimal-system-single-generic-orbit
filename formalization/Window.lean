import Std.Tactic

namespace SingleGenericOrbit

/-- Every sufficiently long interval whose start is within one interval length
of the origin has frequency between one quarter and three quarters, provided
all prefix counts have the stated affine bounds. -/
theorem windowBounds (s : Nat → Nat) (b j l w : Nat)
    (bounds : ∀ m, 15 * m ≤ 32 * s m + b ∧ 32 * s m ≤ 17 * m + b)
    (near : j ≤ l) (long : 2 * b ≤ l) (inc : s (j + l) = s j + w) :
    l ≤ 4 * w ∧ 4 * w ≤ 3 * l := by
  have hj := bounds j
  have he := bounds (j + l)
  omega

/-- Arbitrarily long early windows with frequency below one quarter or above
three quarters rule out every uniform additive error in the prefix bounds. -/
theorem biasedWindowsExcludePrefixBounds (s : Nat → Nat)
    (bad : ∀ size : Nat, ∃ j l w : Nat,
      size ≤ l ∧ j ≤ l ∧ s (j+l) = s j + w ∧ (4*w < l ∨ 3*l < 4*w)) :
    ¬ ∃ b : Nat, ∀ m : Nat,
      15*m ≤ 32*s m + b ∧ 32*s m ≤ 17*m + b := by
  rintro ⟨b, bounds⟩
  obtain ⟨j,l,w,long,near,inc,bias⟩ := bad (2*b)
  have h := windowBounds s b j l w bounds near long inc
  omega

#print axioms windowBounds
#print axioms biasedWindowsExcludePrefixBounds

end SingleGenericOrbit
