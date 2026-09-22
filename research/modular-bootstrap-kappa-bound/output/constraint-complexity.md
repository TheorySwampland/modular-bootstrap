# 增长模取值网格的定量限制

本记录把 [固定有限 crossing 限制](finite-crossing-limit.md) 的非定量范数等价改为一致的 Vandermonde 估计。对于高度有统一上下界、不同高度及同高度相位仅有多项式接近的节点族，\(N\) 个节点的损失至多为 \(\exp(CN\log(N+1))\)。由此可推出：在 \(N=o(a)\) 范围内，持续保持正的相对修补障碍需要 \(N\log(N+1)\gtrsim a\)。这里只讨论明确控制几何的取值网格，不覆盖任意移动节点、导数泛函或全部模约束。

## 设定

固定 \(0<\kappa<\beta<1\)、\(p\ge10\)、\(\epsilon>0\)，并采用原结果中的 \(H_{a,p,J}\)、\(d\omega_J\)、\(\Omega_{\beta a}\)、真空普通源或阈值归零的固定-anchor 普通源。源不含负能量真空特征标。固定 anchor 在选择 \(a\) 和网格以前确定。

允许取值集合 \(\mathcal T_a\subset\mathbb H\) 随 \(a\) 改变。将其 \(S\) 端点和反射端点加入，然后按整数平移合并，得到

\[
\mathcal Z_a=
(\mathcal T_a\cup S\mathcal T_a\cup C\mathcal T_a\cup CS\mathcal T_a)/T,
\qquad Cz=-\bar z.
\tag{1}
\]

这里是取值差所需的有限端点集合，不是完整模轨道。设合并后节点为 \(z_j=x_j+iy_j\)，\(m\le N=N(a)\)，\(N\ge2\)。假定存在与 \(a,N\) 无关的常数

\[
0<y_*\le y_j\le Y<\infty,\qquad
c_y,c_x>0,\qquad A_y,A_x\ge0,
\tag{2}
\]

使

\[
y_i\ne y_j\Longrightarrow
|y_i-y_j|\ge c_y(N+1)^{-A_y},
\tag{3}
\]

\[
y_i=y_j,\quad i\ne j\Longrightarrow
|e^{2\pi ix_i}-e^{2\pi ix_j}|
\ge c_x(N+1)^{-A_x}.
\tag{4}
\]

条件 \(4\) 是圆周弦长的分离，不需要不同高度之间的相位分离。以下常数可以依赖 \(2\)–\(4\) 的固定参数及 \(\kappa,\beta,p,\epsilon\) 和固定 anchor，不能依赖实际节点位置或系数。

取

\[
g_z(E,J)=\sqrt{\operatorname{Im}z}
 e^{-2\pi\operatorname{Im}z\,E+2\pi i\operatorname{Re}z\,J},
\quad
V_a=\operatorname{span}_{\mathbb R}
\{\Re(g_\tau-g_{S\tau}),\Im(g_\tau-g_{S\tau}):\tau\in\mathcal T_a\}.
\]

令 \(D_{a,N,p}\) 为只强制 \(V_a\) 中约束的全外部相对修补极小值。它的精确对偶分母仍在所有整数自旋及全部 \(\Omega_{\beta a}^{c}\) 上积分。

## 显式结论

定义

\[
M=2\pi Y,\quad
h_0=\min\{1,\pi c_y e^{-M}\},\quad
z_0=\min\{1,c_x/2\},
\]

\[
h_N=h_0(N+1)^{-(A_y+1)},\qquad
z_N=z_0(N+1)^{-A_x},
\]

\[
K_N=\frac{\sqrt{y_*}}{4\max\{1,MN\}}
 h_N^{2(N-1)}z_N^{N-1}.
\tag{5}
\]

存在与 \(a,N\) 无关的 \(C,a_0<\infty\)，使只要

\[
a\ge a_0,\qquad
\frac Na\le r_\beta:=\min\{\tfrac12,\sqrt{1-\beta}\},
\tag{6}
\]

就有

\[
\boxed{
D_{a,N,p}\le
CNa^{p+4}K_N^{-1}
\exp\left[-\gamma_\kappa a+\frac{2\pi N^2}{a}\right],
\qquad\gamma_\kappa=2\pi(1-\sqrt\kappa)^2.}
\tag{7}
\]

特别地，写

\[
A_*=2A_y+A_x+2,
\qquad C_0=-2\log h_0-\log z_0\ge0,
\]

可将 \(7\) 放宽为

\[
\boxed{
D_{a,N,p}\le C'N^2a^{p+4}
\exp\left[-\gamma_\kappa a
+A_*(N-1)\log(N+1)+C_0(N-1)
+\frac{2\pi N^2}{a}\right].}
\tag{8}
\]

所以 \(N\log(N+1)=o(a)\) 时，\(D_{a,N,p}\to0\)。反过来，如果对全部充分大的 \(a\) 有 \(D_{a,N,p}\ge d>0\)，并且 \(N=o(a)\)，则

\[
\boxed{
\liminf_{a\to\infty}\frac{N(a)\log(N(a)+1)}a
\ge\frac{\gamma_\kappa}{A_*}>0.}
\tag{9}
\]

因此 \(N(a)=\Omega(a/\log a)\)。所有结论也可沿任意无界尺度序列陈述；在该序列上保留同样的节点假设、\(N=o(a)\) 和正障碍下界即可。式 \(9\) 中的系数来自下面的方便上界，没有最优性主张。

## Vandermonde 范数估计

若节点集合为空或 \(V_a=\{0\}\)，结论平凡。以下只考虑 \(m\ge1\)。

先证明任意复系数 \(b_j\) 都满足

\[
\boxed{
\sum_{J=0}^{m-1}\int_0^1
\left|\sum_{j=1}^{m}b_j\sqrt{y_j}
 e^{-2\pi y_jt+2\pi ix_jJ}\right|dt
\ge K_N\max_j|b_j|.}
\tag{10}
\]

### 逆矩阵界

若 \(w_1,\ldots,w_s\) 互异、\(|w_j|\le1\)、\(|w_i-w_j|\ge d\)，则 \(V_{\ell j}=w_j^\ell\)，\(0\le\ell\le s-1\)，满足

\[
\|V^{-1}\|_{\infty\to\infty}\le(2/d)^{s-1}.
\tag{11}
\]

因为 \(V^{-1}\) 的第 \(j\) 行由 Lagrange 多项式

\[
L_j(w)=\frac{\prod_{i\ne j}(w-w_i)}{\prod_{i\ne j}(w_j-w_i)}
\]

的系数组成，其系数绝对值之和至多

\[
\frac{\prod_{i\ne j}(1+|w_i|)}{\prod_{i\ne j}|w_j-w_i|}
\le(2/d)^{s-1}.
\]

单节点时右侧解释为 \(1\)。

### 相位方向

按相同高度分成 \(q\le m\) 组，取包含一个最大模系数 \(b_j\) 的组 \(G\)，其大小为 \(s\)。对该组的单位圆节点应用 \(11\)，某个 \(J_*\in\{0,\ldots,s-1\}\) 满足

\[
\left|\sqrt{y_G}\sum_{j\in G}b_je^{2\pi ix_jJ_*}\right|
\ge\sqrt{y_*}\,z_N^{N-1}\max_j|b_j|.
\tag{12}
\]

这里 \(0<z_N\le1\)，将指数 \(s-1\) 放大为 \(N-1\) 只会减小下界。

### 高度方向

在这一行写

\[
f(t)=\sum_{g=1}^{q}a_g e^{-2\pi y_gt},\qquad
A=\max_g|a_g|.
\]

若 \(q\ge2\)，在 \(t_\ell=\ell/(q-1)\)，\(0\le\ell\le q-1\)，采样，得到节点

\[
w_g=e^{-2\pi y_g/(q-1)}.
\]

中值定理和 \(3\) 给出

\[
|w_g-w_h|
\ge\frac{2\pi c_y e^{-M}}{q-1}(N+1)^{-A_y}
\ge2h_N.
\tag{13}
\]

因此 \(11\) 表明某个采样点 \(t_*\) 满足

\[
|f(t_*)|\ge h_N^{q-1}A\ge h_N^{N-1}A.
\tag{14}
\]

若 \(q=1\)，直接取 \(t_*=0\)，仍有 \(14\)。这一步没有积分采样近似；它是对精确指数多项式的代数逆矩阵估计。

另一方面

\[
\|f'\|_\infty\le MqA\le MNA.
\]

取 \(L=\max\{1,MN\}\) 和 \(\alpha=h_N^{N-1}\le1\)。在 \(t_*\) 的某一侧总能找到长度 \(\alpha/(2L)\le1/2\) 的区间包含于 \([0,1]\)，且其中 \(|f(t)|\ge\alpha A/2\)。所以

\[
\int_0^1|f(t)|dt\ge\frac{\alpha^2}{4L}A.
\tag{15}
\]

将 \(12\) 的下界代入 \(A\)，再保留总和中的 \(J_*\) 行，就得到 \(10\)。所有估计允许系数任意依赖 \(a,N\)，包括指数大的相互抵消。

## 全外部窗口

每个 \(v\in V_a\) 可写为

\[
v(E,J)=\sum_{j=1}^{m}c_jg_{z_j}(E,J).
\tag{16}
\]

与固定节点定理一样，保留 \(\sqrt{y_j}\) 在 \(g_{z_j}\) 内，则每个模轨道的系数之和为零。每个轨道最多只有一个不同模 \(T\) 的高度 \(>1\) 节点。因此高节点 \(h\) 的系数满足

\[
|c_h|\le\sum_{l\in L\cap\mathcal O_h}|c_l|,
\qquad L=\{l:y_l\le1\}.
\tag{17}
\]

对每个低节点 \(l\)，取

\[
E=E_l+t,\qquad E_l=a/y_l^2,\quad 0\le t\le1,
\qquad J=0,\ldots,m-1.
\]

由 \(6\)，这些点满足 \(E\ge a\ge2N>|J|\)，而

\[
\frac{E+\sqrt{E^2-J^2}}2
\ge E-\frac{J^2}{2E}
\ge a-\frac{N^2}{2a}
\ge\frac{1+\beta}{2}a>\beta a.
\tag{18}
\]

所以全部窗口都位于形状正确的 \(\Omega_{\beta a}^c\)，没有把它替换为圆形截断。

对于 \(|J|\le E\)，有

\[
\sqrt{E+J}+\sqrt{E-J}\ge2\sqrt E-\frac{J^2}{E^{3/2}}.
\tag{19}
\]

例如令 \(z=J/E\)，先用 \(\sqrt{1-z^2}\ge1-z^2\) 对左侧平方给出下界，再比较 \((2-z^2)^2\le4-2z^2\)，即可得到 \(19\)。因此窗口上

\[
2\pi\sqrt a\,\mathcal S(E,J)
\ge\frac{4\pi a}{y_l}-\frac{2\pi N^2}a.
\]

同时 \(d\omega_J\ge dE/E\)，且 \(E\le a(y_*^{-2}+1)\)，故存在一致的 \(c_w>0\) 使

\[
H_{a,p,J}(E)d\omega_J(E)
\ge c_w a^{-p-1}
\exp\left[\frac{4\pi a}{y_l}-\frac{2\pi N^2}a\right]dt.
\tag{20}
\]

可取 \(c_w=\epsilon[(3+y_*^{-2})^p(y_*^{-2}+1)]^{-1}\)。将 \(10\) 用于 \(b_j=c_je^{-2\pi y_jE_l}\)，得到完整分母

\[
\mathfrak D_a(v):=
\sum_J\int_{\Omega_{\beta a}^c}|v|H_{a,p,J}\,d\omega_J
\]

的一致下界

\[
\boxed{
\mathfrak D_a(v)\ge
c_w a^{-p-1}K_N|c_l|
\exp\left[\frac{2\pi a}{y_l}-\frac{2\pi N^2}a\right]
\qquad(l\in L).}
\tag{21}
\]

这里只从全分母中取部分非负积分作下界，没有截断原始对偶问题。

## 源与轨道平衡

沿用原始源界

\[
|q_{a,J}^{\rm vac}(E)|\le1100aE
 e^{2\pi\sqrt a\mathcal S(E,J)},
\qquad
\sum_J\int_{0<E\le R}E\,d\omega_J\le3R^2.
\]

定义

\[
M_\kappa(y)=\max_{0\le x\le\kappa}
(4\pi\sqrt x-2\pi yx).
\]

由 \(y_j\le Y\) 和 \(\mathcal S(E,J)\le2\sqrt E\)，有与节点位置无关的 \(C_s<\infty\) 使

\[
|\nu_a(g_{z_j})|\le C_s a^3 e^{aM_\kappa(y_j)}.
\tag{22}
\]

真空项的系数可取 \(3300\sqrt Y\,\kappa^2\)。固定 anchor 的项由正温度 \(y_*\) 的绝对热收敛一致控制，也能吸收入 \(C_s\)。这要求统一的正高度下界；仅有 \(y_j>0\) 而趋于零不能使用同一常数。

对低节点 \(l\)，由于 \(y_l\le1\) 和 \(\kappa<1\)，

\[
M_\kappa(y_l)-2\pi/y_l\le-\gamma_\kappa.
\tag{23}
\]

对高节点 \(h\)，\(M_\kappa(y_h)\le M_\kappa(1)\)。将 \(17\) 代入，再对所属轨道中的各低节点用 \(21\)，同样得到指数差至多 \(-\gamma_\kappa\)。每个轨道只有至多一个高节点，所以每个低系数在这个估计中最多出现两次。低节点数不超过 \(N\)，于是

\[
|\nu_a(v)|\le
\frac{2C_s}{c_w}N a^{p+4}K_N^{-1}
 e^{-\gamma_\kappa a+2\pi N^2/a}\mathfrak D_a(v).
\tag{24}
\]

逐个固定 \(a,N,\mathcal T_a\) 应用已有精确有限约束对偶即得 \(7\)。不存在交换 \(a\to\infty\) 与取值约束数极限的步骤。

## 必要增长率

由 \(5\)，

\[
K_N^{-1}=\frac{4\max\{1,MN\}}{\sqrt{y_*}}
\exp\{A_*(N-1)\log(N+1)+C_0(N-1)\},
\]

得到 \(8\)。若 \(N\log(N+1)=o(a)\)，则 \(6\) 自动在充分大 \(a\) 成立，且 \(8\) 的除线性负项外各项均为 \(o(a)\)，因此 \(D_{a,N,p}\to0\)。

若 \(D_{a,N,p}\ge d>0\) 且 \(N=o(a)\)，取 \(8\) 的对数并除以 \(a\)。多项式因子贡献为 \(o(1)\)，\(C_0N/a\to0\)，\(2\pi N^2/a^2\to0\)，故

\[
\gamma_\kappa\le
A_*\frac{N\log(N+1)}a+o(1),
\]

即 \(9\)。这只给必要增长率；满足它并不保证出现正障碍，也不保证有限约束解能扩展为模不变谱。

## 有理网格与范围

若原始节点全部位于一个固定紧子集 \(K\subset\mathbb H\)，且 \(x,y\) 的有理分母均至多为 \(C(N+1)^A\)，则有限端点集合 \(1\) 满足某组固定参数 \(2\)–\(4\)。理由是 \(S\) 与 \(C\) 保持端点在另一个固定紧子集中，且

\[
S(x+iy)=\frac{-x+iy}{x^2+y^2}
\]

把分子、分母多项式有界的有理数仍映为分子、分母多项式有界的有理数。两个不同有理数的距离至少是分母乘积的倒数；相位弦长用 \( |e^{2\pi ix}-e^{2\pi ix'}|\ge4\operatorname{dist}(x-x',\mathbb Z) \) 转换。节点合并消除精确相同的端点。这里 \(m\) 是有效合并节点数，\(N\) 是控制节点数及分离条件的共同上界，并非原始 crossing 生成元数。若原始取值数为 \(n\)，则 \(m\le4n\)，可取 \(N=\max\{2,4n\}\) 来陈述此族的分离条件与必要增长率。于是对于原始取值数同样得到 \(n=\Omega(a/\log a)\)，无须假定合并后的 \(m\) 与 \(n\) 成正比。

一个可用的粗糙指数是 \(A_y=A_x=8A\)。具体地，写 \(x=p/q\)、\(y=r/s\)，分母 \(q,s\le Q=C(N+1)^A\)，紧性给出分子绝对值为 \(O(Q)\)。两个 \(S\) 坐标的共同分母可取

\[
p^2s^2+r^2q^2=O(Q^4).
\]

所以全部有限端点坐标的分母均为 \(O(Q^4)\)，不相同的高度或模整数相位间距至少为常数乘 \(Q^{-8}\)。于是本记录可取 \(A_*=24A+2\)。约分及整数平移不会增加分母。

结论不覆盖高度趋于 \(0\) 或无穷、非多项式逼近的不同高度或同高度相位，以及合流节点重标度后形成的导数泛函。本结果没有建立新的全模正性上界或更大的可行 \(\kappa\)；它量化了受控取值网格在大尺度下保留障碍必须付出的复杂度。

## 复核状态

高度与相位两次 Vandermonde 估计由 `gram_bound` 独立给出，并与本记录的统一常数推导交叉核对。完整证明已通过[独立复核](../work/constraint-complexity-review.md)，包括源常数、模轨道计数、形状窗口、有理网格及增长率量词；轨道与有理分离另经独立子审查。这里没有浮点证据或采样替代积分的步骤。
