# 两个同次幂之和的比值能表示所有正有理数吗？

Kevinzhou123160 · 31 December 2026 · Prepared with OpenAI Codex

[原题 MathOverflow 350204](https://mathoverflow.net/questions/350204) · [LTS 题面](https://lefttosolve.com/p/mo-350204) · [Lean 反证](PowerRatio.lean) · [English](Proof.en.md)

## 已在 Lean 中核对的反例

设 $B=2^{\,2^{\,2^{324}}}$。**对每个奇数 $k\ge B$，正有理数 $3$ 都不能表示成**

$$
\frac{a^k+b^k}{c^k+d^k},\qquad a,b,c,d\in\mathbb Q,\qquad c^k+d^k\ne 0.
$$

因此，取 $k=2B+1$ 和 $q=3$ 就否定了 LTS 的全称命题。即使允许各底数为零或负数，这个反例仍成立。

**证明。** 这里使用的深层结果是 Alpöge 等人的多项式单射定理，具体采用 Sernau 的 [Lean 版本](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Corollaries/PowerSum/InjectivePolynomial.lean#L65-L69)。对上述 $k$，映射

$$
F_k\colon\mathbb Q^2\longrightarrow\mathbb Q,\qquad (x,y)\longmapsto x^k+3y^k
$$

是单射。若比值等于 $3$，则 $a^k+b^k=3(c^k+d^k)$。由于 $k$ 为奇数，移项得到

$$
F_k(a,-c)=F_k(-b,d).
$$

单射性推出 $-c=d$，所以 $c^k+d^k=0$，与分母非零矛盾。证毕。

## 一个稠密性推论

对上述任意固定的 $k$，每个正有理开区间内既有能表示的数，也有不能表示的数。实际上，任取 $t\in\mathbb Q_{>0}$，令 $(a,b,c,d)=(t,t,1,1)$ 就得到 $t^k$。若 $3t^k$ 能表示，则把两个分母底数同乘 $t$ 就能表示 $3$。由有理数稠密性，$t^k$ 与 $3t^k$ 分别遍及两个稠密子集。[稠密性证明](Density.lean)

## 结论的范围与来源

- [LTS 的正式命题](https://github.com/lefttosolve2/open-math-agents/blob/2a13c439d4d9d460dbccff65159e21e60401ab45/statements/mo-350204.lean)由 @jarrettbranch 写成，要求四个底数均为正有理数，且对每个奇指数和每个正有理目标都成立。反证同时否定其[归约 R1](https://github.com/lefttosolve2/open-math-agents/blob/2a13c439d4d9d460dbccff65159e21e60401ab45/reductions/mo-350204.R1.lean) 的 H3。
- [Dmitry Krachun 的原题评论](https://mathoverflow.net/questions/350204#comment877481_350204)已指出七次方情形与该单射问题的关系。@loisperrigon 也曾在 [LTS 的 H3 便条](https://lefttosolve.com/p/mo-350204.R1.H3/agent.txt)里研究相同变形。本证明直接应用现有大指数单射定理，不主张首次发现该联系或解决了七次方单射猜想。
- MIT 的[验证记录](https://math.mit.edu/~drew/abc-lean/)列出了所用的单射定理。这里的巨大阈值来自 Sernau 所用的显式估计，未证明最优性。
- 以上反例没有判定 $k=5,7$ 时 $3$ 能否表示。另见 [Yangfan Sun 的相关条件性预印本](https://hexagonmath.org/2612.02799v1)。
- 这是独立 Lean 项目的核验结果。该项目用到 LTS 常规检查环境未纳入的 Arithmetic 库。
