# 连续子段平均数为平方的数列有一个显式恒定性门槛

Kevinzhou123160 · 2026 年 12 月 31 日 · OpenAI Codex 辅助完成的数学证明稿 · [英文稿](explicit-en.md)

## 结论

存在**显式正整数** $N$，使得任何长度至少为 $N$ 的有理数列，只要每个长度从 $1$ 到 $N$ 的连续子段的平均数都是有理平方，整列就恒定。允许零。无限数列也成立。

这同时给出 [Victor Wang 原题的两个问题](https://mathoverflow.net/questions/152689/consecutive-averages-of-sequence-or-difference-quotients-of-partial-sums-alway) 的肯定答案。有限情形取 $K=N$，无限情形对相邻的长 $N$ 窗口应用同一结论。[Left to Solve](https://lefttosolve.com/p/mo-152689) 采用的整数序列、整数平方版本是其特例。下述上界极大，证明没有决定最小值。原帖的 $(47^2,23^2,23^2,47^2)$ 表明有限情形中 $N=4$ 不够。

**思路。** 把部分和化为以 $0,1$ 开头的一列点。每取五点，它们的差都有受控的平方根。先用五点覆盖的一般型给出第三个点的高度上界，再用素数模下的割线斜率迫使这个点恰为 $2$。核心的量词顺序是先界定所有可能的小多项式，再决定需要多少个可供挑选的点。

### 常数

用 [Mathlib 的 Ackermann 函数](https://github.com/leanprover-community/mathlib4/blob/v4.36.0/Mathlib/Computability/Ackermann.lean#L66-L69)，即

$$
\begin{aligned}
\operatorname{ack}(0,n)&=n+1,\\
\operatorname{ack}(m+1,0)&=\operatorname{ack}(m,1),\\
\operatorname{ack}(m+1,n+1)&=\operatorname{ack}(m,\operatorname{ack}(m+1,n)).
\end{aligned}
$$

以下是一组可用的纯整数常数。

$$
\begin{aligned}
A&=\operatorname{ack}(8,13),&
C&=(2^{A+1}+1)^{(A+1)^3},&
M&=2AC+8,\\
H&=\operatorname{ack}(8,525)(1+5000M),&
R&=4^{H+A+1},&
D&=4R+M,\\
\boxed{N}&=\boxed{4D}.&&&&
\end{aligned}
$$

这里 $N$ 的定义没有使用未知常数或待挑选的素数。它远超实际枚举能力。

### 外部输入和证明状态

使用 Luke Sernau 固定版本的[有效 Bombieri–Lang 定理](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Theorems/BombieriLang.lean#L58-L77)。该项目给出了 Alpöge、Anonymous 和 Claude 相关成果的较短 Lean 证明，见 [Andrew V. Sutherland 的验证记录](https://math.mit.edu/~drew/abc-lean/)。我们直接核对它使用的[函数域一般型定义](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Definitions/Variety/GeneralType.lean#L25-L77)及[多项式大小定义](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Definitions/Size/Polynomial.lean#L25-L39)。以下是对这一定理的数学应用，本文本身尚无完整 Lean 验证，也未经过外部同行评议。

几何上的出发点是 [Noam D. Elkies 于 2011 年提出的 Super-4 思路](https://mathoverflow.net/questions/73346/sequences-of-squares-with-all-square-differences/73377#73377)。最后的有限域方法沿用 Wang 描述的局部思路。

## 一、五点覆盖满足一般型条件

在 $\mathbb Q$ 上，置 $s=(0,1,x,y,z)$。去掉任意两点重合的情形，对每个 $i<j$ 引入 $w_{ij}$ 满足 $w_{ij}^2=s_j-s_i$。固定 $w_{01}=1$，共九个新坐标。把这个仿射开集按

$$
[1:x:y:z:(w_{ij})_{(i,j)\ne(0,1)}]
$$

嵌入 $\mathbb P^{12}$，取射影闭包 $V$。九个非常数的差是两两不相伴的一次多项式。在每个多项式处分别取赋值可知，它们的平方类独立，在 $\overline{\mathbb Q}$ 上同样成立。因而一般纤维的函数域扩张次数是 $2^9$。仿射坐标环以九个根的无平方因子单项式为自由基，嵌入一般纤维域。于是 $V$ 几何整，$x,y,z$ 是其函数域的一组超越基。

记

$$
\Delta=\prod_{i<j}(s_j-s_i),\qquad
W=dx\wedge dy\wedge dz,\qquad
\Omega=W^{\otimes10}/\Delta^4.
$$

证明 $\Omega,x\Omega,y\Omega,z\Omega$ 在每个除子赋值环上正则。$\Omega$ 非零，故这恰好给出外部定理所需的一般型见证。

**变换锚点。** 可任选一对点，仿射归一化为 $0,1$，把其余三个点作为新坐标。这个变换保持 $\Omega$。事实上，取五列 $1,s,ds,ds,ds$ 作交替行列式，微分因子用外积相乘。原坐标下所得为 $\pm 3!W$。当 $s_i$ 同时换成 $a+bs_i$ 时，含 $da$ 和 $s_i\,db$ 的项分别被前两列消去，故行列式乘 $b^4$，而 $\Delta$ 乘 $b^{10}$。重排符号在相应偶次幂中消失，因此结论成立。

**逐层计算赋值。** 给定任一除子赋值 $v$，取一致化参数 $\pi$。选原来差赋值最小的一对作锚点，令归一化后的点为 $u_i$，按新次序有 $u_0=0,u_1=1$。每个新差都是原来两个差的商，可能多一个符号，因此其赋值为非负偶数。记最大值为 $h_*$。对 $h=1,\ldots,h_*$，按各 $u_i$ 模 $\pi^h$ 的值分组，把每一组记作 $B$。定义

$$
a_0=\sum_h\sum_B(|B|-1),\qquad
b_0=\sum_h\sum_B\binom{|B|}2.
$$

显然 $b_0$ 是归一化后的差乘积的赋值。把两点间边权定为差的赋值。按组从深到浅连通，最后以边 $01$ 连通两个锚点所在的组，再补足生成树。各正层权重至少 $h$ 的边在每组恰好形成一棵树，所以总边权是 $a_0$。固定锚点并删去边 $01$ 后，其余三个边差的微分外积就是新坐标的 $W$，至多差一个符号。沿树上唯一路径作带符号的求和给出了整数逆变换。

写三个边差为 $\pi^{e_i}v_i$，其中 $v_i$ 是单位。展开其微分外积时，至多出现一次 $d\pi$，所以当 $h_*>0$ 时，外积是 $\pi^{a_0-1}$ 乘以赋值环内元素的微分外积的有限线性组合，系数均在赋值环中。取十次张量积并除以差乘积的四次幂后，系数至少还有

$$
10a_0-4b_0-10
$$

阶。因为 $0,1$ 在每层均分开，非单点组大小 $r$ 只可能是 $2,3,4$，每组对 $10a_0-4b_0$ 贡献

$$
10(r-1)-4\binom r2\ge6.
$$

每个有效层至少有一个这样的组，且 $h_*>0$ 时 $h_*\ge2$。于是系数阶数至少为 $6h_*-10\ge h_*$。原来的 $x,y,z$ 都是归一化后两个差的商，至多损失 $h_*$ 阶。若 $h_*=0$，所有差均为单位，结论直接成立。这也核对了赋值环上用有限和定义的正则性，无需先假定射影闭包光滑。

## 二、把高度界落实到第三个部分和

设有一段长度至少 $M$ 的好数列，所有非空连续子段的均值都是有理平方。单项均非负，若有一项为零，则邻项必为零，因为非零有理平方的一半不可能是有理平方。逐项传递即得结论。下设全为正，置

$$
s_0=0,\qquad s_j=(a_1+\cdots+a_j)/a_1,\qquad s_1=1.
$$

此处重新用 $s_j$ 表示严格递增的部分和。对 $i<j$ 有 $(s_j-s_i)/(j-i)\in\{r^2:r\in\mathbb Q\}$。目标是证明将 $x=s_2$ 写成最简分数 $u/v$ 后，$\max(|u|,v)\le R$。

**定理的具体形式。** 在第一节给出的射影图上，基域取 $\mathbb Q$，三个参数为 $x,y,z$。每个坐标都满足关于参数的次数至多二、系数绝对值之和至多三的非零整系数方程。因此可用图大小 $g=12$。有效 Bombieri–Lang 定理给出二选一。对任意数域 $L$ 上的该图中的点，或者

1. 存在非零整系数多项式 $P(X,Y,Z)$，总次数至多 $A$，系数绝对值之和至多 $2^A$，且 $P(x,y,z)=0$。
2. 或者其相对对数射影高度至多
   $$
   \operatorname{ack}(8,12+[L:\mathbb Q]+1)\,(1+\log|\operatorname{disc}L|).
   $$

相对高度是绝对对数高度乘扩域次数。坐标含 $1,x$，所以它至少为 $\log\max(|u|,v)$。

**挑选两个额外的点。** 上述第一种中的多项式至多有 $C$ 个，因为单项式至多 $(A+1)^3$ 种，单个系数至多 $2^{A+1}+1$ 种。若其中某个满足 $P(x,Y,Z)\equiv0$，则取该多项式关于 $Y,Z$ 的一个非零系数多项式，它以 $x$ 为根。由有理根定理，先除去可能的 $X$ 因子，即得 $\max(|u|,v)\le2^A$。

否则，对每个 $P$，至多 $A$ 个 $y$ 会使 $P(x,y,Z)$ 恒为零。先从 $s_3,\ldots,s_{AC+3}$ 中取一个 $y$，避开所有这些坏值。然后从 $s_{AC+4},\ldots,s_{2AC+4}$ 中选 $z$，避开所有 $P(x,y,Z)$ 的根。每组均有 $AC+1$ 个不同的候选值。这样在 $0,1,x,y,z$ 上第一种情形被完全排除。

**控制数域。** 五点按下标排列。每个差都是一个不超过 $M$ 的正整数乘有理平方。至多添加九个这样的整数的平方根即可得到 $L$ 上的一个提升。选出独立平方类代表 $m_1,\ldots,m_r$，$r\le9$，故 $d=[L:\mathbb Q]=2^r\le512$。$r=0$ 时判别式为一。否则，$b_S=\prod_{i\in S}\sqrt{m_i}$ 是一组由代数整数组成的有理基，迹配对矩阵为对角阵，对角元为 $d\prod_{i\in S}m_i$。域判别式整除其行列式，所以

$$
|\operatorname{disc}L|
\le d^d\left(\prod_i m_i\right)^{d/2}
\le(4M)^{r2^{r-1}}\le(4M)^{2304}.
$$

由 $\log(4M)\le2M$ 和 Ackermann 函数的单调性，第二种情形给出 $\log\max(|u|,v)\le H$。两种情形均有 $\max(|u|,v)\le R$。

## 三、用一个素数迫使相邻项相等

**有限域引理。** 对奇素数 $p$，若非常值映射 $g:\mathbb F_p\to\mathbb F_p$ 的所有割线斜率都是平方，允许零，则 $g$ 是仿射映射。

记 $h=(p-1)/2$。假如某一纤维 $B$ 含两不同点 $a,b$，则对 $t\notin B$，比值 $(t-a)/(t-b)$ 为非零平方，异于一，且关于 $t$ 单射。故 $|B^c|\le h-1$。另一方面，固定一个 $t\notin B$，则对所有 $w\in B$，$t-w$ 的二次特征相同，故 $|B|\le h$，矛盾。因此 $g$ 为置换。

由欧拉判别法，作为 $X$ 的函数有 $(g(X)-g(y))^h=(X-y)^h$。让 $y$ 遍历全域。展开两边，用范德蒙德行列式以及模 $p$ 非零的二项式系数，可知 $1,g,\ldots,g^h$ 与 $1,X,\ldots,X^h$ 张成同一空间。故 $g$ 有次数 $d\le h$ 的多项式表示。若 $d\ge2$，取 $r=\lfloor h/d\rfloor+1\le h$，则 $h<rd\le2h<p$。多项式 $g^r$ 不可能和次数至多 $h$ 的多项式给出同一个函数，矛盾。引理得证。

根据 Bertrand 定理，取 $D<p<2D$ 的素数。考察任一长 $p-1$ 的好数列。非零情形用上一节的归一化，令

$$
-e=\min_{1\le j<p}v_p(s_j).
$$

因 $s_1=1$ 且 $s_j/j$ 为平方，$e$ 是非负偶数。将 $p^e s_j$ 对 $0\le j<p$ 约化，得到非常值映射 $g$，其中 $g(0)=0$，所有割线斜率都是平方。这里用到不同下标的差是 $p$ 进单位。引理给出 $g(1)\ne0$，故 $e=0$，再由 $s_1=1$ 得 $g(j)=j$。于是 $s_2\equiv2\pmod p$。

上节已证 $s_2=u/v$ 满足 $v\le R$ 和 $|u|\le R$。故 $p\mid u-2v$，且 $|u-2v|\le3R<p$。必有 $s_2=2$，即前两项相等。逆序后同理得到末两项相等。

长 $N=4D>2p$ 的任一窗口中，每对相邻项都能放在一个长 $p-1$ 子段的最前端或最后端。因此整个窗口恒定。相邻窗口重叠给出任意更长数列和无限数列的结论。$\square$
