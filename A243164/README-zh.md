# A243164 两个猜想的研究说明

Kevinzhou123160 · 2026 年 12 月 31 日 · OpenAI Codex 辅助整理，待独立复核

记 $p_n$ 为第 $n$ 个素数。[OEIS 原始条目](https://github.com/oeis/oeisdata/blob/571197984aeda7b8b680fe3a1f6a43f9898cd441/seq/A243/A243164.seq) 的评论提出两问。

| 命题 | 证明状态 |
| --- | --- |
| 第一问。每个 $n>6$ 都有素数 $q<n$，使 $qn$ 是模 $p_n$ 的原根 | [独立的证明稿](A243164-i-companion.md) 引用狄利克雷 GRH 的外部形式化结果。已有 [senamakel 的先前工作](https://github.com/senamakel/conjectures-lean/pull/27)，这里补充任意非零乘数的数量下界 |
| 第二问。每个 $n>6$ 都能写成正整数之和 $k+m$，使 $km$ 是模 $p_n$ 的原根 | [完整数学证明稿](A243164-ii-proof.md) 不依赖 GRH。对大素数给出显式的解数下界，两套独立程序覆盖有限范围 |

[Left to Solve 的题面](https://lefttosolve.com/p/oeis-a243164/agent.txt) 只要求第一问。[孙智伟论文的猜想 3.25](https://arxiv.org/pdf/1402.6641#page=14) 还要求第二问中能取 $k$ 为素数，对应 [A243403](https://oeis.org/A243403)。此处没有证明这个额外条件。两稿都尚未进行完整 Lean 形式化。

## 第二问的核心论证

设 $p=p_n$、$L=\lfloor n/2\rfloor$，考虑 $F(k)=k(n-k)$。为避免短区间特征和估计中多出一个对数因子，取三角形权重
$$
w(k)=\frac1L\#\{(u,v)\in\{0,\ldots,L-1\}^2:1+u+v=k\}.
$$
权重总和为 $L$，单项不超过 $1$，且支撑集都满足 $1\le k<n$。按 $\widehat w(h)=p^{-1}\sum_k w(k)e^{-2\pi ihk/p}$ 归一化，卷积和正交性给出 $\sum_h|\widehat w(h)|=1$。对每个非主乘法特征 $\chi$，$F$ 有两个不同的单根，由 [Weil 界](https://arxiv.org/pdf/2604.02614#page=2) 和傅里叶反演，
$$
\left|\sum_k w(k)\chi(F(k))\right|\le 2\sqrt p.
$$

令 $t=\omega(p-1)$，取 $p-1$ 的前 $c$ 个不同素因子的积为 $e$，余下 $s=t-c$ 个素因子为 $q_i$。记 $\theta(e)=\varphi(e)/e$，$\delta=1-\sum_i 1/q_i$。对每个平方自由的 $d\mid p-1$，把 $F(k)$ 对所有素数 $r\mid d$ 都不是 $r$ 次幂的项加权相加，得到 $N_d$。按特征阶展开示性函数，有
$$
N_e\ge\theta(e)\left[L-(2^c-1)2\sqrt p\right],\qquad
|N_{eq_i}-\theta(q_i)N_e|\le\theta(e)\theta(q_i)2^c\,2\sqrt p.
$$
从通过核心条件的项中扣除未通过其余各项的数目。原根加权总数因此至少为
$$
\sum_i N_{eq_i}-(s-1)N_e
\ \ge\ \theta(e)\delta\bigl(L-2D\sqrt p\bigr),\qquad
D=2^c\left(2+\frac{s-1}{\delta}\right)-1.
$$

当 $p\ge2\times10^7$，有 $n=\pi(p)>p/\log p$。按不同素因子的总数分两类。

- 若 $t\le8$，取 $c=\min(t,2)$。余下的素数逐个不小于 $5,7,11,13,17,19$ 的相应项。故 $\delta\ge610847/1616615$，$D<60$，$\theta(e)\delta>1/8$，$2D\sqrt p/n<0.457$。
- 若 $t=9+j$，取 $c=2+j$。这时 $\delta>1/3$，$D<80\cdot2^j$，$\theta(e)\delta>1/[3(3+j)]$。利用 $p>2\cdot10^8\cdot29^j$，得 $2D\sqrt p/n<0.229$。

所以 $L-2D\sqrt p>n/25$。设 $j=\max(0,t-9)$，得到有序分拆数大于
$$
\frac{n}{75(3+j)}.
$$
同一估计适用于任意素数 $p\ge2\times10^7$、任意满足 $p/\log p\le N<p$ 的整数 $N$ 以及任意非零剩余类 $a$。只需用 $ak(N-k)$ 取代 $F(k)$，特征和多出一个模为 $1$ 的因子 $\chi(a)$。

## 有限范围

对于 $p_n<2\times10^7$，从 $k=\lfloor n/2\rfloor$ 向下找。对 $u=k(n-k)$，验证 $u\not\equiv0$、$u^{p_n-1}\equiv1$，并对每个素因子 $r\mid p_n-1$ 验证 $u^{(p_n-1)/r}\not\equiv1$，所有同余均以 $p_n$ 为模。这恰好等价于阶为 $p_n-1$。

[Python 程序](independent.py) 逐一检查了 $7\le n\le1\,270\,607$，无遗漏。另一个 [C# 程序](Check243164.cs) 从 $k=1$ 向上找，检查到 $p_n<10^8$，共 $5\,761\,449$ 个指标，全部通过。具体输出和复现步骤见 [README](README.md)。

[已有手稿](https://github.com/globalskymail-ctrl/oeis-proofs/blob/e3ef48169d296068163e4e0c57ee6fb725e190de/proofs/A240000-A249999/A243164.pdf) 对第二问给出充分大的 $n$ 的存在性。这里的关键进展是把理论界降至能逐个核验的范围，并给出统一数量下界。尚未核实这一全范围证明的优先权。
