import PowerRatio
import Mathlib.Algebra.Order.Archimedean.Basic

/-! # Dense sets of attainable and unattainable ratios at a fixed large odd exponent -/

namespace PowerRatio

def represented (k : ℕ) (q : ℚ) : Prop :=
  ∃ a b c d : ℚ, 0 < a ∧ 0 < b ∧ 0 < c ∧ 0 < d ∧
    q = (a ^ k + b ^ k) / (c ^ k + d ^ k)

theorem positive_power_mem {k : ℕ} {t : ℚ} (ht : 0 < t) :
    represented k (t ^ k) := by
  refine ⟨t, t, 1, 1, ht, ht, by norm_num, by norm_num, ?_⟩
  rw [one_pow]
  ring

theorem three_mul_not_mem {m k : ℕ} (hm : 324 ≤ m) (large : 2 ^ 2 ^ 2 ^ m ≤ k)
    (odd : Odd k) {t : ℚ} (ht : 0 < t) : ¬ represented k (3 * t ^ k) := by
  rintro ⟨a,b,c,d,_,_,hc,hd,e⟩
  have hn := (add_pos (pow_pos hc k) (pow_pos hd k)).ne'
  have hn' := (add_pos (pow_pos (mul_pos ht hc) k) (pow_pos (mul_pos ht hd) k)).ne'
  apply three_not_representable hm large odd (a := a) (b := b) hn'
  rw [eq_div_iff hn', mul_pow, mul_pow, ← mul_add, ← mul_assoc]
  exact (eq_div_iff hn).mp e

/-- Both sets meet each nonempty, strictly positive rational interval. -/
theorem every_interval {m k : ℕ} (hm : 324 ≤ m) (large : 2 ^ 2 ^ 2 ^ m ≤ k)
    (odd : Odd k) {x y : ℚ} (hx : 0 < x) (hxy : x < y) :
    (∃ q : ℚ, x < q ∧ q < y ∧ represented k q) ∧
    (∃ q : ℚ, x < q ∧ q < y ∧ ¬ represented k q) := by
  have hk : k ≠ 0 := odd.pos.ne'
  obtain ⟨t, ht, h₁, h₂⟩ := exists_rat_pow_btwn (K := ℚ) hk hxy (hx.trans hxy)
  have ha : x / 3 < y / 3 := by linarith
  obtain ⟨u, hu, h₃, h₄⟩ :=
    exists_rat_pow_btwn (K := ℚ) hk ha (show 0 < y / 3 by linarith)
  simp only [Rat.cast_id] at h₁ h₂ h₃ h₄
  exact ⟨⟨t ^ k, h₁, h₂, positive_power_mem ht⟩,
    ⟨3 * u ^ k, by linarith, by linarith, three_mul_not_mem hm large odd hu⟩⟩

end PowerRatio
