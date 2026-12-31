# Four problems on powers, averages, primitive roots and polygons

Kevinzhou123160 · 31 December 2026

These manuscripts and computational materials were prepared with OpenAI Codex. Each row links directly to a proposed proof or refutation of the corresponding statement. The verification described below is specific to each result. No claim of priority, external peer review or acceptance by Left to Solve is made.

| Question | Result | Verification |
| --- | --- | --- |
| [MathOverflow 350204](https://lefttosolve.com/p/mo-350204) | [The target 3 is impossible for every sufficiently large odd exponent](MO350204/Proof.en.md) · [中文](MO350204/Proof.zh.md) | [Standalone Lean disproof](MO350204/PowerRatio.lean) using Arithmetic, with [local verification](MO350204/verification.txt) |
| [MathOverflow 152689](https://lefttosolve.com/p/mo-152689) | [An explicit finite test forces constancy](MO152689/explicit-en.md) · [中文](MO152689/explicit-zh.md) | Mathematical proof applying effective Bombieri–Lang |
| [OEIS A243164](https://lefttosolve.com/p/oeis-a243164) | [A prime multiplier exists for every index above six](A243164/A243164-i-companion.md) · [中文](A243164/README-zh.md) | Mathematical proof using the external Dirichlet GRH theorem and two finite checks |
| [OEIS A288250](https://lefttosolve.com/p/oeis-a288250) | [The seven counts start with 16, refuting the proposed 6](A288250/README.md) | Exhaustive computer-assisted proof, source and [replay log](A288250/replay.log) |

For A243164, [the second OEIS conjecture](A243164/A243164-ii-proof.md) has a separate proof without GRH. Its character sieve is also used for the first conjecture. Only part (i) is the Left to Solve target. For A288250, the earlier correction at 22 and key ideas credited to @nixhound are detailed in [Provenance](A288250/README.md#provenance).

## Dependencies and reproducibility

The first three results cite different theorems in [Luke Sernau’s Lean library](https://github.com/lsernau/abc-lean/tree/6b1a33c1a32933e35fb9584b09ac00f74f4eea16), based on the work of Alpöge, Anonymous and Claude. [Andrew V. Sutherland’s independent checks](https://math.mit.edu/~drew/abc-lean/) concern that library. Only the first application here has a Lean proof. See the [Lean project instructions and statement attribution](MO350204/README.md), [primitive root computations](A243164/README.md) and [enumeration instructions](A288250/README.md#reproduction).

[SHA256SUMS](SHA256SUMS) lists the SHA-256 digest of each other tracked file. Use a checkout without newline conversion to compare digests.
