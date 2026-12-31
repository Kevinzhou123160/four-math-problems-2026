# A finite test for constancy using square consecutive averages

Kevinzhou123160 · 31 December 2026 · Prepared with OpenAI Codex · [中文](explicit-zh.md)

Research manuscript for independent review. The application of the external height theorem is a mathematical argument.

## Abstract

We give an explicit, though very large, absolute integer $N$ such that a list of $N$ rational numbers is constant if every nonempty consecutive block has a rational square as its average. Consequently, checking all lengths up to $N$ suffices for an infinite sequence. We use an effective Bombieri–Lang theorem on a threefold parametrizing five points with square differences. Unless the normalized second partial sum already has bounded height, two later partial sums can be chosen to avoid all exceptional polynomials simultaneously. The height theorem then gives a bound in this case as well. Reduction modulo a single large prime then forces equality.

## 1. Statement and constants

In [MathOverflow question 152689](https://mathoverflow.net/questions/152689), Victor Wang asked whether there is a finite length at which the condition on all block averages forces an integer list to be constant. He also asked whether finitely many test lengths suffice for an infinite sequence. The latter is the [Left to Solve target](https://github.com/lefttosolve2/open-math-agents/blob/a771b1e73dfbc18572df14c9a21f1e4437f5c667/statements/mo-152689.lean).

Write $\mathrm{ack}$ for the [Ackermann function in Mathlib](https://github.com/leanprover-community/mathlib4/blob/fc4f59e577feb1a4956671bc04ac18aaaf8cd842/Mathlib/Computability/Ackermann.lean#L66-L69), defined by

$$
\begin{aligned}
\mathrm{ack}(0,n)&=n+1,\\
\mathrm{ack}(m+1,0)&=\mathrm{ack}(m,1),\\
\mathrm{ack}(m+1,n+1)&=\mathrm{ack}(m,\mathrm{ack}(m+1,n)).
\end{aligned}
$$

Define positive integers

$$
\begin{aligned}
 A&=\mathrm{ack}(8,13), &
 C&=(2^{A+1}+1)^{(A+1)^3},\\
 M&=2AC+8, &
 H&=\mathrm{ack}(8,525)(1+5000M),\\
 R&=4^{H+A+1}, &
 D&=4R+M,\qquad N=4D.
\end{aligned}
$$

**Theorem.** Let $a_1,\ldots,a_N\in\mathbb Q$. Suppose that for all $0\le i<j\le N$,

$$
\frac{a_{i+1}+\cdots+a_j}{j-i}\in\{r^2:r\in\mathbb Q\}.
$$

Then all $a_i$ are equal. In particular any infinite rational sequence satisfying this condition on every block of length at most $N$ is constant.

For the Left to Solve statement take $K=N$ and regard each integer as a rational number. The condition that a sum of $k$ terms equals $k m^2$ with $m\in\mathbb Z$ implies that its average is a rational square, including when the sum is zero. Applying the theorem to consecutive windows starting at indices $0,1,\ldots$ shows that every term equals the term at index $0$.

This bound does not settle the smallest possible length. Wang's example $(47^2,23^2,23^2,47^2)$ shows that four terms do not suffice in the finite question. The only deep arithmetic input is the explicit height theorem stated below. The geometric verification of its hypotheses is given directly in terms of differentials on the function field.

## 2. Arithmetic input

An integer polynomial has *size at most* $g$ if its total degree is at most $g$ and the sum of the absolute values of its coefficients is at most $2^g$. A relation of size at most $g$ on a tuple is a nonzero integer polynomial of that size vanishing at the tuple. We use the [definitions of polynomial size and algebraicity](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Definitions/Size/Polynomial.lean#L22-L39) in Luke Sernau's presentation of the arithmetic results of Alpöge et al.

We invoke [Theorems.bombieri_lang_effective](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Theorems/BombieriLang.lean#L58-L77) in the following specialization. Let $V\subset\mathbb P^d_{\mathbb Q}$ be an integral projective variety whose function field is of general type over $\mathbb Q$. On the chart with first coordinate nonzero, choose three algebraically independent affine coordinates $x,y,z$. Suppose $d\le g$ and every affine coordinate $w$, including the constant coordinate $1$, satisfies a relation of size at most $g$ on $(w,x,y,z)$. For a point $P$ in that chart over a number field $L$, at least one of the following holds.

* The coordinate values $(x(P),y(P),z(P))$ satisfy a relation of size at most $\mathrm{ack}(8,g+1)$.
* The logarithmic projective height relative to $L$ satisfies

$$
 h_L(P)\le \mathrm{ack}(8,g+[L:\mathbb Q]+1)\bigl(1+\log|\mathrm{disc} L|\bigr).
$$

Logarithms are natural. The relative logarithmic height here is $[L:\mathbb Q]$ times the absolute logarithmic height. In particular, if two coordinates of $P$ are $1$ and a rational $u/v$ in lowest terms with $v>0$, then

$$
\log\max(|u|,v)\le h_L(P).
$$

Indeed, [projecting to this pair](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/Height/Combination.lean#L80-L84) cannot increase any local coordinate maximum, and the [absolute logarithmic height of a rational number](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/Height/Absolute.lean#L363-L367) is $\log\max(|u|,v)$.

## 3. The five-point threefold

Put $(s_0,s_1,s_2,s_3,s_4)=(0,1,x,y,z)$. In affine space adjoin the nine functions

$$
w_{ij}^2=s_j-s_i,\qquad 0\le i<j\le4,\quad(i,j)\ne(0,1).
$$

We fix $w_{01}=1$. Let $V\subset\mathbb P^{12}$ be the projective closure of this affine variety, in coordinates $[1:x:y:z:(w_{ij})_{(i,j)\ne(0,1)}]$ with the nine indicated pairs.

The nine right-hand sides are distinct nonassociate irreducible linear polynomials over $\overline{\mathbb Q}$. Valuation at each corresponding hyperplane shows that their square classes are independent in $\overline{\mathbb Q}(x,y,z)^\times$ modulo squares. Thus the generic algebra obtained by adjoining their square roots is a field of degree $2^9$. The affine coordinate ring is free over the polynomial ring with basis the squarefree monomials in the nine new coordinates, by successive division by monic quadratics. It therefore injects into this generic field, also after extending constants to $\overline{\mathbb Q}$. This proves geometric integrality. The functions $x,y,z$ form a transcendence basis for $K=\mathbb Q(V)$.

The chart has size at most $g=12$. Each of the nine displayed equations is quadratic with sum of absolute coefficient values at most three. For the constant coordinate and the three parameters use the linear equations $W-1$, $W-X$, $W-Y$, $W-Z$.

### General type

For the geometric terminology we use the exact [function-field definitions of divisorial valuation, regularity and general type](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Definitions/Variety/GeneralType.lean#L25-L76). Put

$$
\Delta=\prod_{0\le i<j\le4}(s_j-s_i),\qquad
\omega=\frac{(dx\wedge dy\wedge dz)^{\otimes10}}{\Delta^4}.
$$

This is nonzero by separability and the transcendence basis above. We prove that $\omega,x\omega,y\omega,z\omega$ are regular on every divisorial valuation ring of $K/\mathbb Q$. Here regular means expressible as a finite sum of tensors of wedges of differentials of elements of the ring, with coefficients in the ring.

Fix such a ring $\mathcal O$, with normalized valuation $v$ and uniformizer $\pi$. To see discreteness directly, the divisorial hypothesis gives a field $F\subset\mathcal O$ with $\mathrm{trdeg}_F K\le1$. The valuation is nontrivial and trivial on $F$, so any element $t$ of positive value is transcendental over $F$. The extension $K/F(t)$ is finite because $K$ is finitely generated. The restricted value group is generated by $v(t)$ and has finite index in the full group by the valuation degree inequality. Thus $\mathcal O$ is a [discrete valuation ring](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Lib/Valuation/Divisorial/Basic.lean#L110-L118).

Choose two of the five functions whose difference has minimum valuation and renormalize them to $0,1$ by an affine transformation. Label the resulting functions $u_0=0,u_1=1,u_2,u_3,u_4$. Then all differences are integral and their valuations are even, since every original difference is a square up to sign, and the new differences are quotients of old ones.

The expression for $\omega$ is invariant under this change of anchors. One way to see this is to take the alternating determinant with columns $1,s,ds,ds,ds$, taking the exterior product of the last three factors in column order. Explicitly this is

$$
\sum_{\sigma\in S_5}\mathrm{sgn}(\sigma)\,s_{\sigma(1)}\,ds_{\sigma(2)}\wedge ds_{\sigma(3)}\wedge ds_{\sigma(4)},
$$

where the permutations act on the indices $0,1,2,3,4$. At normalized anchors it is $\pm 3!$ times the wedge of the three free coordinate differentials. Under $s_i\mapsto a+b s_i$ it scales by $b^4$, even for variable $a,b$, since the contributions from $da$ and $s_i\,db$ repeat the first two columns. The product of ten differences scales by $b^{10}$. The powers in $\omega$ cancel these factors and any permutation signs.

Write $q=\max_{i<j}v(u_j-u_i)$. If $q=0$, the expression is regular immediately, and the original coordinates are integral since each is a ratio of normalized differences. Suppose $q>0$, so $q\ge2$. For $1\le h\le q$, partition the five labels into clusters $\mathcal C_h$ by congruence of the $u_i$ modulo $\pi^h$. All clusters have size at most four because $0$ and $1$ are separated. Define

$$
 B=\sum_{h=1}^q\sum_{S\in\mathcal C_h}(|S|-1),
 \qquad
 E=\sum_{h=1}^q\sum_{S\in\mathcal C_h}\binom{|S|}{2}
   =v\left(\prod_{i<j}(u_j-u_i)\right).
$$

Give edge $ij$ weight $v(u_j-u_i)$. There is a spanning tree of total weight $B$ containing the weight-zero edge $01$. Build it from the deepest clusters upwards, joining previously formed trees within each larger cluster. After level one, join the two components of $0,1$ using $01$ and complete the tree with weight-zero edges. At each positive level $h$ the edges of weight at least $h$ form spanning trees on exactly its clusters, giving the asserted weight by summing over levels.

For the three edges other than $01$, let their signed differences be $b_1,b_2,b_3$, with $b_j=\pi^{e_j}c_j$, $c_j\in\mathcal O^\times$ and $\sum_j e_j=B$. With the two anchors fixed, the change from free coordinates to these differences is affine with integral inverse given by signed sums along paths. Hence

$$
du_2\wedge du_3\wedge du_4=\pm db_1\wedge db_2\wedge db_3.
$$

Expanding $db_j=\pi^{e_j}dc_j+e_j\pi^{e_j-1}c_j\,d\pi$, the second term being omitted for $e_j=0$, every surviving wedge contains at most one $d\pi$. The wedge is thus $\pi^{B-1}$ times a sum of integral coefficients times wedges of differentials of integral elements. After taking the tenth tensor power and dividing by the fourth power of the product of differences, the coefficients have valuation at least $10B-10-4E$.

At every active level there is a cluster of size $s$ between two and four, and

$$
10(s-1)-4\binom s2\ge6
$$

for each such size. Singletons contribute zero. Consequently

$$
10B-10-4E\ge6q-10\ge q.
$$

Each original coordinate $x,y,z$ is a quotient of two normalized differences and has valuation at least $-q$. The expansions therefore certify regularity of all four forms, including at valuations above collisions and infinity. This proves general type in the stated function-field sense.

## 4. A bound for the first two terms

Consider any list of at least $M$ terms for which every nonempty consecutive average is a rational square. Every term is a nonnegative rational square. If one term is zero, any neighbor must also be zero, since half of a nonzero rational square cannot be a rational square. The entire list is then zero. Henceforth assume all terms are positive and write

$$
S_0=0,\qquad S_j=\frac{a_1+\cdots+a_j}{a_1}.
$$

These numbers are strictly increasing, with $S_1=1$. For every $i<j$ there is an $r_{ij}\in\mathbb Q$ such that

$$
S_j-S_i=(j-i)r_{ij}^2.
$$

This uses the fact that $a_1$ itself is a nonzero rational square.

We claim that, writing $x=S_2=u/v$ in lowest terms with $v>0$, we have

$$
\max(|u|,v)\le R.
$$

Let $\mathcal P$ be the set of all nonzero integer polynomials in $X,Y,Z$ of size at most $A$. It has at most $C$ members, since there are at most $(A+1)^3$ possible monomials and each coefficient is an integer between $-2^A$ and $2^A$.

If some $P\in\mathcal P$ has $P(x,Y,Z)=0$ identically, choose a nonzero coefficient of $P$ viewed as a polynomial in $Y,Z$ over $\mathbb Z[X]$. This coefficient vanishes at $x$. After removing a power of $X$, it still vanishes at $x\ne0$ and has nonzero constant and leading coefficients of absolute value at most $2^A$. The rational root theorem gives $\max(|u|,v)\le2^A$, as required.

Otherwise, for each $P\in\mathcal P$, choose one nonzero coefficient of $P(x,Y,Z)$ as a polynomial in $Z$. This coefficient is a polynomial in $Y$ of degree at most $A$. Altogether these coefficients exclude at most $AC$ values of $Y$. Hence we may take

$$
 y=S_j,\qquad 3\le j\le AC+3,
$$

so that every $P(x,y,Z)$ is nonzero. These univariate polynomials again exclude at most $AC$ values. We may therefore take

$$
 z=S_k,\qquad AC+4\le k\le 2AC+4,
$$

with $P(x,y,z)\ne0$ for every $P\in\mathcal P$. Both ranges contain $AC+1$ indices and lie below $M$.

The five partial sums with indices $0,1,2,j,k$ give a point of our chart over a field $L$ obtained by adjoining to $\mathbb Q$ at most nine square roots of positive integers at most $M$. Indeed, for each pair of indices $i<i'$ the required square root is $r_{ii'}\sqrt{i'-i}$, and the pair $0,1$ needs no extension. Thus $[L:\mathbb Q]\le512$ and

$$
 |\mathrm{disc}\,L|\le(4M)^{2304}.
$$

For the latter bound, in any nontrivial step $E=F(\sqrt d)$ the relative discriminant divides the ideal $(4d)$ of $\mathcal O_F$ by the discriminant of the basis $1,\sqrt d$ of the order $\mathcal O_F[\sqrt d]$. The discriminant tower formula gives

$$
 |\mathrm{disc}\,E|^{1/[E:\mathbb Q]}
 \le |\mathrm{disc}\,F|^{1/[F:\mathbb Q]}(4M)^{1/2}.
$$

Iterating gives the stated exponent $9\cdot512/2$.

The chosen triple avoids the first alternative of the effective Bombieri–Lang theorem with $g=12$. Since $12+512+1=525$, monotonicity of the Ackermann function and $\log(4M)\le2M$ give

$$
\log\max(|u|,v)
  \le \mathrm{ack}(8,525)\bigl(1+2304\log(4M)\bigr)
  \le H.
$$

This proves the claim, since $\max(2^A,\exp H)<R$. The bound holds for the start of every positive list of length at least $M$ satisfying the square condition.

## 5. Rigidity modulo a prime

**Lemma.** Let $p$ be an odd prime. If $g:\mathbb F_p\to\mathbb F_p$ is nonconstant and

$$
 \frac{g(t)-g(u)}{t-u}
$$

is a square, possibly zero, for every $t\ne u$, then $g$ is affine with nonzero slope.

**Proof.** Write $h=(p-1)/2$. Suppose a fiber $B$ contains two distinct elements $a,b$. For each $t$ outside $B$, the ratio $(t-a)/(t-b)$ is a nonzero square different from $1$, by dividing two nonzero slopes. This ratio determines $t$ uniquely, so at most $h-1$ elements lie outside $B$. On the other hand, fix one such $t$, which exists by nonconstancy. All $t-u$ for $u\in B$ have the same quadratic character as the common nonzero numerator $g(t)-g(u)$. Thus $|B|\le h$, a contradiction. Hence $g$ is a permutation.

By Euler's criterion, for each $y\in\mathbb F_p$ we have an equality of functions of $X$,

$$
 (g(X)-g(y))^h=(X-y)^h.
$$

The polynomials $(T-c)^h$, with $c$ ranging over $\mathbb F_p$, span the polynomials in $T$ of degree at most $h$. Indeed any $h+1$ distinct choices of $c$ give an invertible coefficient matrix by the Vandermonde determinant, since all the binomial coefficients in row $h$ are nonzero modulo $p$. As $g$ is a permutation, it follows that

$$
 \mathrm{span}\{1,g,\ldots,g^h\}=\mathrm{span}\{1,X,\ldots,X^h\}
$$

in the vector space of functions on $\mathbb F_p$. In particular $g$ is represented by a polynomial of degree $d\le h$. If $d\ge2$, take $r=\lfloor h/d\rfloor+1$. Then $r\le h$ and $h<rd\le2h<p$. The $r$th power of the representing polynomial has degree $rd$ and agrees on $\mathbb F_p$ with a polynomial of degree at most $h$, which contradicts uniqueness in degrees below $p$. Thus $d=1$. $\square$

## 6. Proof of the theorem

Choose a prime $D<p<2D$ by Bertrand's postulate. We first show that every list of length $p-1$ satisfying the square condition has equal first two terms. The zero case was settled above. In the positive case $p-1\ge M$, so the height bound of Section 4 applies to $x=S_2$.

Write

$$
 -e=\min_{1\le j\le p-1}v_p(S_j).
$$

We have $e\ge0$ since $S_1=1$, and $e$ is even since $S_j/j$ is a rational square and $p\nmid j$ in this range. For the representatives $j=0,\ldots,p-1$, set

$$
 g(j)=p^e S_j\bmod p.
$$

This is a nonconstant map on $\mathbb F_p$ since $S_0=0$ and some scaled partial sum is a unit. For $i<j$, the slope is the reduction of $(p^{e/2}r_{ij})^2$, whose square root is $p$-integral because $j-i$ is a unit and the scaled partial sums are integral. The lemma implies that $g$ is affine. Since $g(0)=0$, we must have $g(1)\ne0$. Thus $e=0$, giving $g(1)=1$ and $g(j)=j$.

In particular $x=u/v\equiv2\pmod p$, so $p$ divides $u-2v$. But

$$
 |u-2v|\le3R<D<p.
$$

It follows that $x=2$, proving $a_1=a_2$.

Now $N=4D>2p$. Every adjacent pair in a list of $N$ terms is the first or last pair of some consecutive sublist of length $p-1$. Both the square condition and the length are preserved by reversal, so the preceding argument applies from either end and proves equality of every adjacent pair. This proves the finite assertion. Applying it to each consecutive window of $N$ terms proves the infinite assertion. $\square$

## 7. Omitting all short lengths

The shift argument suggested by Wang also gives a result with a lower cutoff.

**Corollary.** Fix any positive integer $\ell$. It suffices to test the lengths from $\ell$ through $(\ell+1)N$, inclusive, on any infinite rational sequence or any rational list of length at least $(\ell+1)(N+1)$.

**Proof.** For each $d\in\{\ell,\ell+1\}$, partition any $Nd$ consecutive terms into $N$ blocks of length $d$. The list of their means satisfies the theorem, since the average of any $t$ consecutive block means equals the mean of the corresponding $td$ terms. Thus all these block sums agree.

In the finite case, fix the residue class of the starting index of any pair of adjacent $d$-blocks. Beginning at the first positive index in this class, the available list admits at least $N$ full blocks, since the initial loss is at most $d-1$. Every adjacent pair of full blocks in the class belongs to some string of $N$ full blocks. The same conclusion is immediate in the infinite case.

With $T$ denoting the forward shift, we have shown that the two polynomials

$$
 P_d(T)=(1+T+\cdots+T^{d-1})(T^d-1),\qquad d=\ell,\ell+1,
$$

annihilate the sequence wherever defined. Their greatest common divisor over $\mathbb Q$ is $T-1$, because the only common root is $1$ and it is simple in both. The Euclidean algorithm expresses $T-1$ as a polynomial combination of the two with each product of degree less than $\deg P_\ell+\deg P_{\ell+1}=4\ell$. Thus each entry equals its successor whenever at least $4\ell$ consecutive entries are available starting there. In the finite case apply this also to the reversed list. Since its length exceeds $8\ell$, every pair is covered. $\square$

## Context and verification status

In [his 2011 answer on sets with pairwise square differences](https://mathoverflow.net/a/73377), Noam D. Elkies proposed studying general type for the projective “Super-4” variety. Our threefold realizes this configuration after normalizing two points and choosing the square roots. The reduction modulo a prime takes up the finite-field approach mentioned in [Wang's original question](https://mathoverflow.net/questions/152689). The arithmetic input is cited in the precise form of [Sernau's Lean development](https://github.com/lsernau/abc-lean/tree/6b1a33c1a32933e35fb9584b09ac00f74f4eea16), with fixed revisions linked above. The argument applying it here is a mathematical manuscript for independent review and has not been formalized in Lean.
