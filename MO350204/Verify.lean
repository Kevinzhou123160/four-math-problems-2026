import Density

/-!
The target below repeats the proposition directly. It neither assumes nor
imports the LTS statement theorem.
-/

example :
    ¬ (∀ k : ℕ, Odd k → ∀ q : ℚ, 0 < q →
      ∃ a b c d : ℚ, 0 < a ∧ 0 < b ∧ 0 < c ∧ 0 < d ∧
        q = (a ^ k + b ^ k) / (c ^ k + d ^ k)) := PowerRatio.disproof

#print axioms PowerSum.injective_pow_add_three_mul_pow
#print axioms PowerRatio.three_not_representable
#print axioms PowerRatio.disproof
#print axioms PowerRatio.every_interval
