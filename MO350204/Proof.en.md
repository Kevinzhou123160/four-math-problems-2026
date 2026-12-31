# A counterexample for ratios of two sums of like powers

Kevinzhou123160 · 31 December 2026 · Prepared with OpenAI Codex

[MathOverflow 350204](https://mathoverflow.net/questions/350204) · [Left to Solve](https://lefttosolve.com/p/mo-350204) · [Lean proof](PowerRatio.lean) · [中文](Proof.zh.md)

## The counterexample

Put $B=2^{\,2^{\,2^{324}}}$. **For every odd integer $k\ge B$, the number $3$ cannot be written as**

$$
\frac{a^k+b^k}{c^k+d^k},\qquad a,b,c,d\in\mathbb Q,\qquad c^k+d^k\ne 0.
$$

In particular, the pair $k=2B+1$, $q=3$ refutes the universally quantified statement on Left to Solve. The counterexample works even if the bases may be negative or zero.

**Proof.** The main input is the polynomial injection theorem of Alpöge et al., in [Sernau's Lean formulation](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Corollaries/PowerSum/InjectivePolynomial.lean#L65-L69). For these $k$, the map

$$
F_k\colon\mathbb Q^2\longrightarrow\mathbb Q,\qquad (x,y)\longmapsto x^k+3y^k
$$

is injective. A representation of $3$ would give $a^k+b^k=3(c^k+d^k)$. As $k$ is odd, rearrangement gives

$$
F_k(a,-c)=F_k(-b,d).
$$

Injectivity forces $-c=d$, and therefore $c^k+d^k=0$, a contradiction. $\square$

## A density corollary

Fix any such $k$. Each strictly positive rational interval contains both an attainable value and an unattainable value. For any $t\in\mathbb Q_{>0}$, the tuple $(t,t,1,1)$ gives $t^k$. If $3t^k$ had a representation, multiplying both denominator bases by $t$ would give a representation of $3$. The sets of all $t^k$ and of all $3t^k$ are each dense in the positive reals. See the [formal proof](Density.lean) for the version with rational endpoints.

## Scope and attribution

- [The LTS statement](https://github.com/lefttosolve2/open-math-agents/blob/2a13c439d4d9d460dbccff65159e21e60401ab45/statements/mo-350204.lean), by @jarrettbranch, requires four positive rational bases for every odd exponent and every positive rational target. The counterexample also refutes H3 in the [existing reduction](https://github.com/lefttosolve2/open-math-agents/blob/2a13c439d4d9d460dbccff65159e21e60401ab45/reductions/mo-350204.R1.lean).
- [Dmitry Krachun's comment](https://mathoverflow.net/questions/350204#comment877481_350204) already observed the link to injectivity at exponent seven. @loisperrigon considered the same rearrangement in the [H3 notes](https://lefttosolve.com/p/mo-350204.R1.H3/agent.txt). This short proof applies an existing large-exponent theorem. No priority claim is made.
- The [verification page hosted at MIT](https://math.mit.edu/~drew/abc-lean/) lists the injection theorem. The threshold comes from Sernau's explicit estimate and is not claimed to be optimal.
- Whether $3$ is attainable at $k=5$ or $7$ is untouched by this argument. See also [Yangfan Sun’s related conditional preprint](https://hexagonmath.org/2612.02799v1).
- The Lean project uses Arithmetic, an external dependency outside the standard LTS checker. Verification was local.
