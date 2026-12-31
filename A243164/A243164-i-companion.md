# A prime multiplier for every nonzero residue

**Companion note on OEIS A243164(i), with a Dirichlet GRH input**  
Kevinzhou123160 · Research draft for independent review · 31 December 2026  
Prepared with assistance from OpenAI Codex.

## Scope and prior work

This note concerns [the Left to Solve target](https://lefttosolve.com/p/oeis-a243164/agent.txt) and the first conjecture in the [OEIS file](https://github.com/oeis/oeisdata/blob/571197984aeda7b8b680fe3a1f6a43f9898cd441/seq/A243/A243164.seq). The [unconditional proof for part (ii)](A243164-ii-proof.md) does not use this note.

An earlier [Lean project by senamakel](https://github.com/senamakel/conjectures-lean/pull/27) already considers the same conjecture under GRH. Its [status report of 26 November 2026](https://github.com/senamakel/conjectures-lean/blob/693e1697ee784267211f0ef7298055acafc6c3b4/conjectures/sun-a243164-grh/STATUS.md) describes the reduction and numerical verification separately. This companion gives a direct calculation with a uniform lower bound for every nonzero multiplier. No priority is claimed.

**Analytic hypothesis.** Assume that all zeros of Dirichlet $L$-functions in the open critical strip have real part $1/2$, including the Riemann zeta case. An external formal source for this input is Luke Sernau's [Theorems.generalizedRiemannHypothesis](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Theorems/Riemann.lean), with [Andrew V. Sutherland's verification record](https://math.mit.edu/~drew/abc-lean/). We state the dependence explicitly. The proof here has not been checked in Lean.

**Theorem under the indicated input.** For every integer $n\ge7$ there is a prime $q<n$ for which $nq$ generates $\mathbb F_{p_n}^\times$. In fact, if $p\ge10^8$ is prime, $x$ is an integer with $p/\log p\le x<p$, $a\in\mathbb F_p^\times$ and $j=\max(0,\omega(p-1)-9)$, then
$$
\#\{q<x:q\text{ prime and }aq\text{ generates }\mathbb F_p^\times\}
>\frac{x}{100(3+j)\log x}.
$$

## Proof for the large primes

Let $p,x,a,j$ be as in the quantitative assertion. All logarithms are natural. We have $x>5\cdot10^6$ by monotonicity of $p/\log p$. Weight each positive integer $m<x$ by $v(m)=\Lambda(m)(1-m/x)$, where $\Lambda$ is the von Mangoldt function. By [McGown, Treviño and Trudgian, Lemma 1, equations (3) and (4)](https://campus.lakeforest.edu/trevino/GrosswaldGRH.pdf#page=3), the analytic hypothesis gives
$$
\sum_{m<x}v(m)\ge x/2-\sqrt{x}/20-3
> x/2-0.1\sqrt{x}\log p,
$$
and for nonprincipal $\chi\bmod p$,
$$
\left|\sum_{m<x}v(m)\chi(am)\right|\le C(p,x)\sqrt{x}\log p
<0.8\sqrt{x}\log p.
$$
Indeed, $\chi(a)$ has modulus one, and their constant is
$$
C(p,x)=\frac23\left(1+\frac2{\sqrt x}+\frac3{x^{3/2}}\right)
\left(1+\frac5{3\log p}\right)+
\frac{\log x+2}{\sqrt x\log p}.
$$
Using $\sqrt{x}>2000$ and $18<\log p$ and $\log x<\log p$, it is bounded above by
$\frac23(1.002)(1+5/54)+(1+2/18)/2000<0.8$.

Use the choice of $e,\delta,D$ and the elementary sieve in [§§2–3 of the proof for part (ii)](A243164-ii-proof.md). The only data used in that sieve are nonnegative weights, a lower bound for the principal sum and an absolute upper bound for every nonprincipal sum. Here every $am$ in the support is nonzero since $x<p$. Replacing $L$ and $2\sqrt p$ in (3) there gives the following lower bound for the sum of $v(m)$ over those $m$ for which $am$ is primitive,
$$
\theta(e)\delta\left[\frac x2-(0.1+0.8D)\sqrt{x}\log p\right].
$$

A primitive value $aq^b$ need not make $aq$ primitive. We therefore remove all prime powers with $b\ge2$. For each prime $q\le\sqrt{x}$ their total contribution is at most $\lfloor\log x/\log q\rfloor\log q\le\log x$. The total loss is at most $\sqrt{x}\log x$. Thus the remaining weighted prime sum $V$ satisfies
$$
V\ge \theta(e)\delta\,x
\left[\frac12-\left(0.1+0.8D+\frac1{\theta(e)\delta}\right)
\frac{\log p}{\sqrt{x}}\right].
$$

If $t=\omega(p-1)\le8$, then $D<60$ and $\theta(e)\delta>1/8$. Since $y/(\log y)^3$ increases for $y>e^3$,
$$
\frac{\sqrt{x}}{\log p}\ge\sqrt{\frac{p}{(\log p)^3}}
>\sqrt{\frac{10^8}{19^3}}>120.
$$
The bracket is greater than $1/2-56.1/120>0.03$.

If $t=9+j$, $j\ge0$, then $D<80\cdot2^j$ and $\theta(e)\delta>1/[3(3+j)]$. Since $p>2\cdot10^8\cdot29^j$,
$$
\frac{\sqrt{x}}{\log p}
>\sqrt{\frac{2\cdot10^8\cdot29^j}{(20+4j)^3}}>158\cdot2^j.
$$
For the last step, the value at $j=0$ exceeds $158$ and the squared ratio between successive values is at least $29(20/24)^3>4$. Also
$0.1+64\cdot2^j+3(3+j)\le73.1\cdot2^j$ by $2^j\ge1+j$. The bracket is greater than $1/2-73.1/158>0.03$.

In both cases $V>0.03\,x\theta(e)\delta>x/[100(3+j)]$. Each prime contributes at most $\log x$, proving the bound on the number of primes.

## Specialization to the sequence

For $p=p_n\ge10^8$, [Rosser and Schoenfeld, (3.5)](https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf#page=6) gives $p/\log p<n=\pi(p)<p$. Set $a=x=n$. For $p_n<10^8$, the [C# check](Check243164.cs) described in [README.md](README.md) tests each prime $q<n$ in increasing order until it finds a generator $nq$ by the exact order test of §4 in the proof of part (ii). The [recorded run](Check243164.log) found such a prime at every index $7\le n\le5\,761\,455$. The largest least prime was $211$ at $n=1\,361\,090$. An [independent Python implementation](prime_multiplier.py) searches primes downwards from just below $n$. Its [run](prime_multiplier.log) passed over the same full finite range and found the maximum distance between $n$ and its largest witness to be $810$, at $n=4\,145\,179$. This finishes the proof under the indicated input. $\square$

## Conclusion for the posted conjecture

The two external results [Theorems.riemannHypothesis and Theorems.generalizedRiemannHypothesis](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Theorems/Riemann.lean#L21-L34) supply the analytic input above. In the character estimate take the modulus to be $p$ and take each nonprincipal Dirichlet character modulo $p$. The second result places every zero in the open critical strip on the line $\Re s=1/2$ for each such character. The first gives the zeta case used in the estimate of the principal sum. Thus, invoking those results and the cited explicit estimates, we get the assertion of [A243164(i)](https://github.com/lefttosolve2/open-math-agents/blob/8038069a5cdd8e638ee84430b9197a6748ec6545/statements/oeis-a243164.lean) for all $n>6$. Here $p_1=2$, and generation of the nonzero residue group is equivalent to multiplicative order $p_n-1$. For example, at $n=7$ the prime $q=2$ works since $14^8\equiv-1\pmod{17}$.

The [verification record](https://math.mit.edu/~drew/abc-lean/) concerns the external Lean library. The sieve, numerical estimates and the computer-assisted finite part of this application are presented here for independent review.
