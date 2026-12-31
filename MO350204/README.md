# MO 350204 · Ratios of sums of like powers

Kevinzhou123160 · 31 December 2026 · Prepared with OpenAI Codex

[中文证明](Proof.zh.md) · [English proof](Proof.en.md) · [Verification](verification.txt)

**The universal assertion is false.** For every odd integer $k\ge 2^{2^{2^{324}}}$, the ratio of two sums of two rational $k$-th powers cannot equal 3. This follows directly from the known injectivity of $x^k+3y^k$ over the rational plane. At each such exponent both attainable and unattainable positive rational values are dense.

**全称命题为假。** 对任意满足显式下界的奇指数，3 都不能写成两个同次幂之和的比值。证明使用已知多项式单射定理。每个这样的指数下，能表示与不能表示的值分别都在正有理数中稠密。

The Lean files verify the large-exponent counterexample and the density corollary.

## Reproducing the Lean proof

- [PowerRatio.lean](PowerRatio.lean) proves the signed counterexample and the negation of the exact universal proposition.
- [Density.lean](Density.lean) proves the interval assertion for positive rational endpoints.
- [Verify.lean](Verify.lean) repeats the original negated type and prints the axioms.
- [verification.txt](verification.txt) records the local runs. The dependency tree is large. This is a standalone Lean project that requires Arithmetic beyond Mathlib.

A clean Lake project can use the supplied toolchain and dependency pins with these commands.

```sh
lake update
lake exe cache get
lake build PowerRatio Density Verify
lake env lean Verify.lean
lake env leanchecker -v --fresh PowerRatio
```

Local verification used the pinned Lean binaries with cached imports on LEAN_PATH. The fresh Lake installation instructions above are for reproducibility.

## Sources and changes

The [LTS formal statement](https://github.com/lefttosolve2/open-math-agents/blob/2a13c439d4d9d460dbccff65159e21e60401ab45/statements/mo-350204.lean) is credited to @jarrettbranch. This adaptation negates its quantified proposition and independently supplies the proof. The following notice applies to the statement.

> Left to Solve (https://lefttosolve.com)  
> Copyright 2026 Guillaume Baud and the Left to Solve contributors.

See [Apache 2.0](Apache-2.0.txt) and the [upstream notice](https://github.com/lefttosolve2/open-math-agents/blob/2a13c439d4d9d460dbccff65159e21e60401ab45/NOTICE). The external [Arithmetic](https://github.com/lsernau/abc-lean/tree/6b1a33c1a32933e35fb9584b09ac00f74f4eea16) library is linked as a dependency. See [its acknowledgments](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/ATTRIBUTION.md) for the work of Alpöge et al. and Luke Sernau. Prepared with OpenAI Codex on 31 December 2026.
