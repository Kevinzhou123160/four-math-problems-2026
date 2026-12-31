import New.Corollaries.PowerSum.InjectivePolynomial

/-!
# A counterexample to the universal assertion in MathOverflow 350204

The positive-rational formulation follows @jarrettbranch's statement
`statements/mo-350204.lean` in lefttosolve2/open-math-agents, Apache-2.0.
The injection is from Sernau's rewriting of the Alpöge et al. result.
The argument below is a direct application.  No assertion for k = 5 or 7
is made, and the threshold is not intended to be sharp.
-/

namespace PowerRatio

/-- The signed variant with nonzero denominator also fails at 3.
The auxiliary m keeps Lean from evaluating the tower of powers of two. -/
theorem three_not_representable {m k : ℕ} (hm : 324 ≤ m)
    (large : 2 ^ 2 ^ 2 ^ m ≤ k) (odd : Odd k)
    {a b c d : ℚ} (hne : c ^ k + d ^ k ≠ 0) :
    (3 : ℚ) ≠ (a ^ k + b ^ k) / (c ^ k + d ^ k) := by
  intro eq
  have h := (eq_div_iff hne).mp eq
  have hc : (a, -c) = (-b, d) := by
    apply PowerSum.injective_pow_add_three_mul_pow hm large odd
    change a ^ k + 3 * (-c) ^ k = (-b) ^ k + 3 * d ^ k
    rw [odd.neg_pow, odd.neg_pow]
    linarith
  have hd : -c = d := congrArg Prod.snd hc
  apply hne
  rw [← hd, odd.neg_pow, add_neg_cancel]

/-- Negation of the exact quantifier pattern of OMA.S_mo_350204.main. -/
theorem disproof :
    ¬ (∀ k : ℕ, Odd k → ∀ q : ℚ, 0 < q →
      ∃ a b c d : ℚ, 0 < a ∧ 0 < b ∧ 0 < c ∧ 0 < d ∧
        q = (a ^ k + b ^ k) / (c ^ k + d ^ k)) := by
  intro h
  obtain ⟨m, hm⟩ : ∃ m : ℕ, 324 ≤ m := ⟨324, le_rfl⟩
  obtain ⟨k, large, odd⟩ : ∃ k : ℕ, 2 ^ 2 ^ 2 ^ m ≤ k ∧ Odd k :=
    ⟨2 * 2 ^ 2 ^ 2 ^ m + 1, by omega, odd_two_mul_add_one _⟩
  obtain ⟨a, b, c, d, _, _, hc, hd, eq⟩ := h k odd 3 (by norm_num)
  exact three_not_representable hm large odd
    (add_pos (pow_pos hc k) (pow_pos hd k)).ne' eq

end PowerRatio
