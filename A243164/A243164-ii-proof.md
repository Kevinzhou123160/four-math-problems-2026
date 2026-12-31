# Primitive roots among products of two summands

**An unconditional proof of the second conjecture in OEIS A243164**  
Kevinzhou123160 · Research draft for independent review · 31 December 2026  
Prepared with assistance from OpenAI Codex.

## Statement and scope

Write $p_n$ for the $n$-th prime. For a prime $p$, let $\omega(p-1)$ count the distinct prime factors of $p-1$.

**Theorem.** Every integer $n\ge7$ has a decomposition $n=k+m$ into positive integers such that $km$ generates $\mathbb F_{p_n}^{\times}$. Moreover, if $p=p_n\ge 20\,000\,000$ and $j=\max(0,\omega(p-1)-9)$, the number of ordered decompositions with this property is greater than
$$
\frac{n}{75(3+j)}.
$$

The existence assertion is precisely part (ii) of the comments in [OEIS A243164](https://oeis.org/A243164) as recorded in the [OEIS data file](https://github.com/oeis/oeisdata/blob/571197984aeda7b8b680fe3a1f6a43f9898cd441/seq/A243/A243164.seq). The [Left to Solve statement for A243164](https://lefttosolve.com/p/oeis-a243164/agent.txt) concerns part (i), which asks for a prime $q<n$ with $qn$ a primitive root. The second assertion in [Sun, Conjecture 3.25](https://arxiv.org/pdf/1402.6641#page=14), corresponding to [A243403](https://oeis.org/A243403), imposes primality of $k$ in the theorem above. These two prime-restricted problems are outside the theorem.

An [earlier manuscript on A243164](https://github.com/globalskymail-ctrl/oeis-proofs/blob/e3ef48169d296068163e4e0c57ee6fb725e190de/proofs/A240000-A249999/A243164.pdf) gives eventual existence in part (ii) by completing a character sum on an interval. The argument below uses a triangular weight with Fourier coefficients of total absolute value one. A sieve over the distinct prime divisors of $p-1$ then gives a small explicit threshold. Two finite computations cover the remaining indices. The argument uses no hypothesis on zeros of $L$-functions.

## 1. A weighted character bound

Fix $n\ge 7$, write $p=p_n$, $L=\lfloor n/2\rfloor$ and $F(k)=k(n-k)$. Since $n<p$, the residues $0,n$ are distinct. Define a function on $\mathbb F_p$ by
$$
w(k)=\frac1L\#\{(a,b)\in \{0,\ldots,L-1\}^2:1+a+b\equiv k\pmod p\}.
$$
Its support is the interval $1\le k\le 2L-1\le n-1$, on which $F(k)\ne0$. Also $0\le w(k)\le1$ and $\sum_k w(k)=L$.

Write $e_p(x)=\exp(2\pi i x/p)$ and $\widehat w(h)=p^{-1}\sum_k w(k)e_p(-hk)$. By the product formula and additive character orthogonality,
$$
\sum_{h\in\mathbb F_p}|\widehat w(h)|
=\frac{1}{pL}\sum_{h\in\mathbb F_p}
\left|\sum_{a=0}^{L-1}e_p(-ha)\right|^2=1.
$$

Extend each multiplicative character by zero at zero. For each nonprincipal character $\chi$ the complete sums satisfy
$$
\left|\sum_{k\in\mathbb F_p}\chi(F(k))e_p(hk)\right|\le2\sqrt p.
$$
Indeed, use the prime-modulus Weil bound as stated by [Cochrane and Granville, equations (1.3)–(1.4)](https://arxiv.org/pdf/2604.02614#page=2). The multiplicative polynomial has two simple roots, hence is not a constant times a power of order $\operatorname{ord}\chi>1$. The additive polynomial has degree at most one, so the parameter $D_p$ there is at most three. At $h=0$ the stronger bound $\sqrt p$ also follows directly from the Jacobi sum $\chi(n^2)J(\chi,\chi)$.

Fourier inversion and the displayed norm identity give, for every nonprincipal $\chi$,
$$
\left|\sum_{k\in\mathbb F_p}w(k)\chi(F(k))\right|\le 2\sqrt p. \tag{1}
$$

## 2. An elementary primitive-root sieve

We give the sieve calculation explicitly, following the principle used in [McGown, Treviño and Trudgian, §3](https://arxiv.org/abs/1508.05182). For any squarefree $d\mid p-1$ call $x\in\mathbb F_p^\times$ *$d$-free* if $x$ is not a $q$-th power for any prime $q\mid d$. Put $\theta(d)=\varphi(d)/d$. Then
$$
{\bf1}_{d\text{-free}}(x)=
\theta(d)\sum_{r\mid d}\frac{\mu(r)}{\varphi(r)}
\sum_{\operatorname{ord}\chi=r}\chi(x).
\tag{2}
$$
For prime $q\mid p-1$, the sum over the characters of order $q$ equals $q-1$ on $q$-th powers and $-1$ otherwise, by orthogonality in the cyclic group. This proves (2) for $q$. Multiplying these prime identities gives (2) because characters of relatively prime orders combine uniquely.

Let $N_d$ be the sum of $w(k)$ over $k$ in the support with $F(k)$ $d$-free. Write $t=\omega(p-1)$, choose $1\le c\le t$, and let $e$ be the product of the $c$ smallest distinct primes dividing $p-1$. List the remaining primes as $q_1,\ldots,q_s$ with $s=t-c$. Set
$$
\delta=1-\sum_{i=1}^s\frac1{q_i},\qquad
D=2^c\left(2+\frac{s-1}{\delta}\right)-1.
$$
We will always choose $\delta>0$. An empty list gives $\delta=1$ and $D=2^c-1$.

There are $\varphi(r)$ characters of order $r$ for $r\mid p-1$. Equations (1) and (2) therefore give
$$
N_e\ge \theta(e)\left(L-(2^c-1)\,2\sqrt p\right),
$$
$$
\left|N_{eq_i}-\theta(q_i)N_e\right|
\le\theta(e)\theta(q_i)2^c\,2\sqrt p.
$$
In the second inequality only divisors $r$ divisible by $q_i$ survive. There are exactly $2^c$ of them.

Put $R=\operatorname{rad}(p-1)$. The $R$-free elements are exactly the primitive roots. On the set of $e$-free values, the indicator of passing all $s$ remaining tests is at least one minus the number of failed tests. Thus
$$
\begin{aligned}
N_R &\ge \sum_{i=1}^s N_{eq_i}-(s-1)N_e \\
&=\delta N_e+\sum_{i=1}^s\bigl(N_{eq_i}-\theta(q_i)N_e\bigr)\\
&\ge \theta(e)\delta\left(L-2D\sqrt p\right), \tag{3}
\end{aligned}
$$
using $\sum_i\theta(q_i)=s-1+\delta$. This includes $s=0$.

## 3. Explicit bounds for $p\ge20\,000\,000$

All logarithms are natural. By [Rosser and Schoenfeld, (3.5), p. 69](https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf#page=6),
$$
n=\pi(p)>p/\log p.
$$
Here $n>10^6$, and $(\log x)/\sqrt x$ decreases for $x>e^2$.

**Case A, $t\le8$.** Take $c=\min(2,t)$. For $t\ge2$, the unsieved primes after the first two are bounded below, in increasing order, by the corresponding members of $5,7,11,13,17,19$. Consequently
$$
\delta\ge1-\left(\frac15+\frac17+\frac1{11}+\frac1{13}+\frac1{17}+\frac1{19}\right)
=\frac{610847}{1616615}>\frac38.
$$
The same lower bound holds trivially for $t=1$. Since $s\le6$,
$$
D\le7+\frac{20\cdot1616615}{610847}=\frac{36608229}{610847}<60,
\qquad \theta(e)\delta>\frac18,
$$
where $\theta(e)\ge(1-1/2)(1-1/3)=1/3$. Hence
$$
\frac{2D\sqrt p}{n}<120\frac{\log p}{\sqrt p}
<\frac{120\cdot17}{4472}<0.457.
$$

**Case B, $t=9+j$, $j\ge0$.** Take $c=2+j$ and $s=7$. Using the previous six primes and $23$ gives
$$
\delta\ge\frac{12432866}{37182145}>\frac13,\qquad
D+1<80\cdot2^j.
$$
The $i$-th smallest prime factor is at least $i+1$, so
$$
\theta(e)\ge\prod_{i=1}^c\frac{i}{i+1}=\frac1{c+1},\qquad
\theta(e)\delta>\frac1{3(3+j)}.
$$
The product of the first nine primes is $223092870$ and every subsequent prime is at least $29$. Thus $p>2\cdot10^8\cdot29^j$. By monotonicity,
$$
\frac{2D\sqrt p}{n}
<160\cdot 2^j\frac{\log p}{\sqrt p}
<\frac{160(20+4j)}{14000}\left(\frac25\right)^j
\le\frac{3200}{14000}<0.229.
$$
The last inequality before the numerical comparison holds because $(20+4j)(2/5)^j$ decreases from $20$.

In both cases, $L\ge n/2-1/2$ implies $L-2D\sqrt p>n/25$. With $j=\max(0,t-9)$ the lower bound $\theta(e)\delta>1/[3(3+j)]$ holds in both cases. Now (3) proves $N_R>n/[75(3+j)]$. Since $w(k)\le1$, the ordinary number of successful $k$ is at least $N_R$. This proves the quantitative assertion.

**Corollary (uniformity in the sum and the multiplier).** Fix a prime $p\ge20\,000\,000$ and put $j=\max(0,\omega(p-1)-9)$. For every integer $N$ with $p/\log p\le N<p$ and every $a\in\mathbb F_p^\times$, there are more than $N/[75(3+j)]$ integers $k$ with $1\le k<N$ for which $ak(N-k)$ is a primitive root modulo $p$.

Indeed, replace $n$ by $N$ throughout §§1–3. Multiplying $F$ by $a$ multiplies each character sum by $\chi(a)$, of modulus one. The bound on $N$ replaces the only use of the prime-counting inequality. The final numerical inequalities remain strict by the strict upper bounds on $D$ in each case.

## 4. The finite range

For $7\le n$ with $p_n<20\,000\,000$, [independent.py](independent.py) enumerates the primes in increasing order by the sieve of Eratosthenes. It computes the prime factors of $(p_n-1)/2$ by a separate factor sieve and includes the prime $2$ explicitly for $p_n-1$. For each index it tests $k$ from $\lfloor n/2\rfloor$ downwards. Symmetry under $k\leftrightarrow n-k$ makes this interval sufficient.

Given $u=k(n-k)\bmod p$ with $1\le k<n$, the test is
$$
u\ne0,\quad u^{p-1}\equiv1\pmod p,\quad
u^{(p-1)/q}\not\equiv1\pmod p\quad\text{for every prime }q\mid p-1.
$$
This is equivalent to order $p-1$, since a proper divisor of $p-1$ divides at least one $(p-1)/q$. The [Python run](independent.log) found a witness for every index $7\le n\le1\,270\,607$, ending at $p_n=19\,999\,999$. The greatest distance of the first witness from $\lfloor n/2\rfloor$ was $46$.

A second implementation, [Check243164.cs](Check243164.cs), uses a compressed odd-number sieve to factor $p-1$ and searches from $k=1$ upwards. Its [run](Check243164.log) covered all $5\,761\,449$ indices $7\le n\le5\,761\,455$, ending at $p_n=99\,999\,989$. The greatest least witness $k$ was $50$. All products in modular arithmetic are below $10^{16}<2^{63}$. This program also checks the separate prime-restricted assertion (i) in its finite range.

The first run alone covers every index below the analytic threshold. Together with §3 this proves the theorem. $\square$

The [reproduction notes](README.md) give the commands for both checks. This is a mathematical proof with elementary finite verification. It has not undergone independent peer review or a full Lean formalization.
