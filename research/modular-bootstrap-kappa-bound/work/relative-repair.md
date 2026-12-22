# 临界相对修补的极小极大问题

本记录把实际删隙源的完整模修补写成精确的加权对偶问题，并寻找正性上界如何约束其大小。新的确定结论是完整 \(S,T\) 修补的 Hahn–Banach 对偶、一个由 HMR 与既有离散化定理推出的修补范数必要界，以及 HMR 常数在源与对偶指数乘积中的精确鞍点解释。尚未证明新的 κ 可行值或匹配的修补指数。

采用 [题面](../input/statement.md)的 \(a=(c-1)/12\)、\(E=\Delta-a\)、整数自旋和 pure 锥。本文的扩大修补类允许可测的连续有符号外部密度，不预先要求它是某个紧支撑 canonical seed 的像。把这个连续解变成正整数离散谱时，仍明确调用既有 signed-cell 完成定理。

## 定义

固定 \(a>0\)、\(0<b<B\)，取

\[
\Omega_B=\{E>0,\ E\ge|J|,\ \mathcal S(E,J)\le2\sqrt B\},
\quad \mathcal S(E,J)=\sqrt{E+J}+\sqrt{E-J},
\quad X_B=\Omega_B^c
\]

其中补集仅在正能量 pure 锥内取。参考测度是

\[
d\omega_0=dE/E,\qquad d\omega_J=dE/\sqrt{E^2-J^2}\quad(J\ne0).
\]

令 \(\nu\) 为 \(\Omega_B\) 上有限实有符号普通测度，可以含边界原子。它规定完整修补的低区输出，且不改变真空或零能量阈值。对固定 \(p\ge10\) 定义

\[
H_{a,p,J}(E)=\frac{\epsilon}{(a+E+1)^p}
e^{2\pi\sqrt a\mathcal S(E,J)},\qquad
\epsilon=\frac1{2^{20}66^6}.
\tag{1}
\]

\(p=10\) 是第 13 轮的临界真空比较，较大的 \(p\) 只进一步降低多项式前因子。写 \(d\mu=H_{a,p}\,d\omega\) 于 \(X_B\)。此测度 σ 有限，但总质量一般无限。

对 \(\tau=x+iy\in\mathbb H\)，设

\[
v_\tau(E,J)=\sqrt y\,e^{-2\pi yE+2\pi ixJ}
-\sqrt{\frac y{|\tau|^2}}\,
e^{-2\pi yE/|\tau|^2-2\pi ixJ/|\tau|^2}.
\tag{2}
\]

这是完整约化 primary 热函数在 \(\tau\) 与 \(-1/\tau\) 的差。令 \(\mathcal V\) 为全部 \(\Re v_\tau,\Im v_\tau\) 的有限实线性组合。

外部实分子 \(r\) 可行是指

\[
\int_{X_B}v_\tau r\,d\omega=-\int_{\Omega_B}v_\tau\,d\nu
\qquad\text{对全部 }\tau\in\mathbb H.
\tag{3}
\]

令

\[
\delta_{a,B,p}(\nu)=\inf_{r\text{ 可行}}
\operatorname*{ess\,sup}_{X_B}\frac{|r|}{H_{a,p}}.
\tag{4}
\]

这里使用完整外部输出，包括可能的 anchor 贡献，而非只取低区逆的某一项。

## 精确对偶与达到性

有等式

\[
\boxed{\delta_{a,B,p}(\nu)=
\sup_{v\in\mathcal V,\ \int_{X_B}|v|H_{a,p}d\omega>0}
\frac{\left|\int_{\Omega_B}v\,d\nu\right|}
{\int_{X_B}|v|H_{a,p}d\omega}.}
\tag{5}
\]

如果右边有限，则左边的下确界由某个可测实 \(r\) 达到。这里不主张对偶上确界也由某个有限组合达到。

证明如下。每个热核属于 \(L^1(X_B,d\mu)\)：\(X_B\subset\{E>B\}\)，而 \(\mathcal S\le2\sqrt E\)，任意正温度指数都压过 \(H\) 的平方根指数增长；全自旋累计矩数界给出剩余积分收敛。若某个 \(v\in\mathcal V\) 在 \(X_B\) 上几乎处处为零，则对固定整数 \(J\)，它是 \(E\) 的有限指数和，并在该行的整条外部尾部几乎处处为零。解析性使它在该行恒为零，包括任何低区边界原子的位置。因此

\[
\ell(v|_{X_B})=-\int_{\Omega_B}v\,d\nu
\]

在 \(\mathcal V|_{X_B}\subset L^1(d\mu)\) 上定义良好。

若右侧值为 \(D<\infty\)，实 Hahn–Banach 定理把 \(\ell\) 延拓到整个 \(L^1(d\mu)\)，保持范数 \(D\)。σ 有限测度上的 \((L^1)^*=L^\infty\) 给出实函数 \(f\)、\(\|f\|_\infty=D\)。取 \(r=Hf\) 即得可行修补。反向不等式是 Hölder 不等式。若 \(D=\infty\)，不存在有限范数修补。

对已经存在 canonical 完整局部修补的参数，式 (5) 必为有限：既有外部界是 \((e+2)^2\) 乘固定有限源范数，而 \(H_{a,p}\) 在任意固定 \(a\) 下最终压过所有能量多项式。该论证只用于证明扩大类非空，不把其极小解认作 canonical seed 的像。

所得修补在所有正温度下绝对热收敛，在上半平面紧集上一致收敛。式 (3) 给出完整 \(S\)；整数自旋给出 \(T\)。它没有添加真空或阈值原子。修改零测集可取满足逐点上界的代表元。正性、整数重数和离散性尚未由 Hahn–Banach 得到。

还有一个精确的有限约束层次。枚举上半平面某个可数稠密集合的实、虚 crossing 核，用前 \(N\) 个核定义仍保留完整连续外部和全部自旋的最小值 \(\delta_N\)。则

\[
\delta_N\uparrow\delta_{a,B,p}(\nu).
\]

若 \(\sup_N\delta_N<\infty\)，共同有界的 \(L^\infty\) 球弱星紧，每个有限组约束闭且可行，故全体可行。稠密集合上的恒等式由热级数的局部一致连续性推广到全部 \(\tau\)。每个 \(\delta_N\) 的对偶只有有限个实系数，但其分母仍是全部外部能量和全部自旋上的积分；有限能量网格或自旋截断不能直接替代这个积分作为证书。

## 热对偶与 Hankel 结构

在虚轴上，式 (2) 退化为与自旋无关的

\[
v_y(E)=\sqrt y\,e^{-2\pi yE}-y^{-1/2}e^{-2\pi E/y}.
\]

定义零阶径向 Hankel 变换

\[
(\mathcal Hf)(E')=2\pi\int_0^\infty
J_0(4\pi\sqrt{EE'})f(E)\,dE.
\]

直接积分 Bessel 级数得

\[
\mathcal H[e^{-2\pi yE}](E')=y^{-1}e^{-2\pi E'/y},
\quad
v_y=\sqrt y\,(I-\mathcal H)e^{-2\pi yE}.
\tag{6}
\]

所以 thermal 对偶来自 Hankel 奇子空间。\(y=1\) 的固定阶导数给出已用过的 Laguerre／多项式热见证；它们的指数能力限制见 [weighted-route.md](weighted-route.md)。式 (6) 不把 scalar canonical block 和这个旋转对称 Hankel 变换混为同一算子；这里先将热测试中的自旋信息求和。

HMR 的复温度轮廓泛函也能进入式 (5) 的闭包。有限复温度测试由实温度测试的解析延拓得到；在 \(L^1(Hd\omega)\) 中，闭线性张成空间对这样的延拓封闭，可用其连续线性泛函的恒等定理验证。轮廓端点的可积性需要另检验，而不是直接从点态延拓推出。

这个检验对式 (1) 成立。利用

\[
4\pi\sqrt{aE}-2\pi yE\le2\pi a/y
\]

以及 \(\int_{X_B}(a+E+1)^{-p}d\omega<\infty\)，有

\[
\sum_J\int_{X_B}H_{a,p,J}(E)e^{-2\pi yE}d\omega_J
\le C_{a,B,p}e^{2\pi a/y}.
\]

乘上 Virasoro 后裔因子后，小 \(y\) 上界不超过常数乘 \(e^{\pi c/(6y)}\)。因此 [universal-review.md](universal-review.md) 中的两个轮廓支配同样适用于 \(L^1(Hd\omega)\) 范数：实端点有界，竖直无穷端点为 \(O(|z|^{-2})\)。截断轮廓再做有限求和，最后取 \(L^1\) 极限，得到合法对偶元素。其源配对同时收敛，因为源位于有限低区且已有有限范数修补可用。

## 正性给出的精确符号限制

式 (5) 是绝对修补范数，不保证修补为负，也不自动把大修补定位在边界。若某个合法对偶 \(v\) 满足 \(v\ge0\) 于 \(X_B\)，并且

\[
A=\int_{\Omega_B}v\,d\nu>0,
\]

则式 (3) 强制

\[
\int_{X_B}v\,r_-\,d\omega
\ge A,\qquad r_-=\max(-r,0),
\quad
\left\|r_-/H\right\|_\infty
\ge\frac A{\int_{X_B}vH\,d\omega}.
\tag{7}
\]

这才是负修补的证据条件。第 18 轮三次 thermal 见证在大能量处为正，而实际删隙源的配对为负；它要求的是正向补偿，不能拿来断言保护边界附近必有负谱。

定位也有精确附加条件。若 \(Y\subset X_B\)、\(D_v=\int_{X_B}vH\)、\(\int_{X_B\setminus Y}vH\le\eta D_v\)，并且 \(\|r/H\|_\infty\le C A/D_v\)，则

\[
\int_Y v r_-\,d\omega\ge(1-C\eta)A.
\]

所以只有先证明对偶权重集中，并对修补给出相应上界，才能把必需的负修补定位到 \(Y\)。一个单独的范数下界没有这样的定位信息。

若需要把外部最终密度 \(m+r\) 本身限制为非负，其中 \(m\) 是给定基准分子，则对固定候选范数 \(D\) 可写出更强的精确盒约束。令

\[
l_D=\max(-D,-m/H),\qquad u_D=D.
\]

首先必须 \(l_D\le u_D\) 几乎处处。其后存在满足全部模性约束、\(|r/H|\le D\) 且 \(m+r\ge0\) 的外部解，当且仅当对全部 \(v\in\mathcal V\)，

\[
\ell(v)\le\int_{X_B}H\,[D v_+ +l_D v_-]d\omega,
\quad v_+=\max(v,0),\quad v_-=\min(v,0).
\tag{8}
\]

这里假定所需配对绝对可积。证明是 \(L^\infty\) 盒的弱星紧性：每组有限模性约束的可行性由有限维分离给出，全部有限组合的式 (8) 恰好排除所有分离超平面；有限交性质给出全体约束的解。这是外部连续正性判据；若保护区内已有负密度，式 (8) 不会替它解决问题。既有 signed-cell 路线允许初始密度局部有符号，使用的是正矩条件，所以不应悄悄把它替换为更强的逐点正性假设。

## HMR 对最小修补大小的必要界

这一节必须先规定阈值已经正确的基准。固定 \(D_0\ge2\)，在选择无界 \(a\) 之前取定原始完整阈值 anchor \(\mathcal A_{D_0}\)。按照 [anchor-only 初始化](https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-2/input/source/repair/anchor-only-initialization.md) 的式 (A1)、(A8)，定义

\[
F_a^{\rm fix}=F_a^{\rm MWK}+6\mathcal A_{D_0},\qquad
d\mu_a^{\rm fix}=(q_a^{\rm vac}+6\rho_{D_0}^{\rm anc})d\omega,
\quad
\nu_b^{\rm fix}=-(\mu_a^{\rm fix})_{0<E\le b}.
\]

原始 MWK 的阈值为 \(-6\)，完整 anchor 的阈值为 1，所以此基准恰有零阈值。\(\rho_{D_0}^{\rm anc}\) 包含直接和诱导输出，且与 \(a\) 无关；固定支撑之外满足 \(|\rho_{D_0,J}^{\rm anc}(E)|\le C_{D_0}\sqrt E\)。因此对任意固定 \(\kappa>0\)，当 \(b=\kappa a\) 足够大时，它在 \(E\ge b\) 相对 \(H_{a,10}\) 一致指数小。删隙源必须包含它在 \((0,b]\) 的限制；本节没有把 \(\nu_b^{\rm fix}\) 偷换为纯真空源。

设 \(b=\kappa a\)、\(B=\beta a\)、\(0<\kappa<\beta\)，记 \(\delta_p(a)=\delta_{a,\beta a,p}(\nu_{\kappa a}^{\rm fix})\)。采用 [universal-bound.md](universal-bound.md) 的 HMR 常数 \(K_{\rm HMR}\)。在既有 canonical 单 cell 修补、临界正矩／整数选择、保护调度和模极限定理的分析前提下，有

\[
\boxed{\kappa>K_{\rm HMR}\quad\Longrightarrow\quad
\delta_p(a)>\frac14(a+\beta a+1)^{p-10}
\quad\text{对全部充分大的适用 }a.}
\tag{9}
\]

这条必要界覆盖扩大后的可测完整修补类，因而也覆盖 canonical 局部修补。它尚不是正的线性指数下界。

证明采用反证。若式 (9) 失败，达到性的极小解满足

\[
|r|\le\tfrac14H_{a,10}
\]

于整个外部，因为外部能量 \(E>B\)。保护区内的非删隙部分保持 \(F_a^{\rm fix}\) 不变。固定 \(\kappa>0\) 后，充分大 \(a\) 的原始真空余项加上六份固定 anchor 的完整输出合计至多 \(H_{a,10}/4\)。故初始输入满足既有 \(1/2\) 误差不变量，后续单 cell 修补误差预算与整数选择可照用，得到首 primary 能量至少 \(b\) 的完整正整数离散谱。这与 \(\kappa>K_{\rm HMR}\) 的普适谱上界矛盾。

可测初始分子不会单独阻断这里的局部步骤：几乎处处比较足以推出非负多项式的积分不等式；局部可积性给出连续累计 cell 质量；最后半个 cell 上的正密度下界几乎处处成立，仍使累计质量严格增长。但全局完成仍保留所列继承前提，本记录没有用 Hahn–Banach 代替它们。

取 \(p=10\)，得到 \(\delta_{10}>1/4\)；取 \(p=12\)，得到至少二次增长。不能从 \(p=10\) 的临界正矩常数直接声称任意固定误差倍数都会在更大的 \(a\) 自动被吸收；式 (9) 的多项式换权明确避免这个问题。固定 \(D_0\) 也避免了把尺度为 \(B=\beta a\) 的六份 anchor 误当成低成本初始化；后者在某些 \(\beta\) 上并不满足所需相对误差预算。

## 源与 HMR 对偶衰减的共同鞍点

以下首先是精确实函数计算。它解释 HMR 常数的位置，但其自身不证明完整修补率。

定义

\[
t(z)=\frac{\mathbf K(1-z)}{\mathbf K(z)},\qquad
F_x(z)=-\log[256z(1-z)]-2\pi x t(z),
\]

\[
h(x)=\min_{0<z<1}F_x(z),\qquad
g(x)=4\pi\sqrt x+h(x),\qquad0<x<\tfrac12.
\tag{10}
\]

\(h\) 是 HMR 第 7.2 节低于 \(\Delta/c=1/8\) 的固定能量比值泛函指数，\(4\pi\sqrt x\) 是标量 MWK 真空源指数。由

\[
t'(z)=-\frac\pi{4z(1-z)\mathbf K(z)^2}
\]

得到唯一最小点 \(z=z(x)\in(0,1/2)\) 满足

\[
x=\frac{2(1-2z)\mathbf K(z)^2}{\pi^2}.
\tag{11}
\]

右侧随 \(z\) 从 \(1/2\) 严格降至 0；这可由椭圆积分的正积分表达式微分验证。包络定理给出

\[
g'(x)=2\pi\left(\frac1{\sqrt x}-t(z(x))\right).
\]

而

\[
\sqrt x\,t(z(x))
=\frac{\sqrt{2(1-2z(x))}\mathbf K(1-z(x))}{\pi}
\]

随 \(x\) 从 0 严格增至无穷。所以 \(g\) 有唯一极大点。令 \(r=1-z\)，其方程恰为

\[
(2r-1)\mathbf K(r)^2=\frac{\pi^2}{2},\qquad
x=\left[\frac{\mathbf K(1-r)}{\mathbf K(r)}\right]^2=K_{\rm HMR}.
\tag{12}
\]

极大值为

\[
G_*=-\log[256r(1-r)]+2\pi\sqrt{K_{\rm HMR}}.
\tag{13}
\]

它也等于真空极性点 \(x=-1\) 的 HMR 鞍点指数。这个等式揭示了 HMR 阈值的来源：对偶衰减与 Cardy 增长相乘后的主峰正好达到真空作用量。

对于 \(x>1/2\)，不能继续使用式 (10) 的最小值分支。正实轮廓给出的相应候选指数为

\[
j(x)=\max_{0<z<1}
\{-\log(256z)+2\log(1-z)-2\pi x t(z)\},
\tag{14}
\]

其唯一鞍点满足 \(x=2(1+z)\mathbf K(z)^2/\pi^2\)。\(g_+(x)=4\pi\sqrt x+j(x)\) 严格递减：

\[
\sqrt x\,t(z)=\frac{\sqrt{2(1+z)}\mathbf K(1-z)}\pi>1
\]

来自椭圆积分的严格 Jensen 不等式。两支在 \(x=1/2\) 连续连接，值为 \(2\sqrt2\pi-\log4096\)；高能支趋于 0。因此这些标量相函数的全局唯一主峰仍是式 (12)。高能泛函还带精确 \(\sin^2\) 因子，它可能在离散能量处为零，不应对每个点宣称无条件的对数等式。

## 尚缺的分析命题

精确对偶式 (5) 将核心缺口压缩成一个可检查的目标。若取稍偏离临界最优系数的 HMR 混合泛函，使其真空值严格正、谱正性起点 \(\kappa_{\rm fun}\) 满足

\[
K_{\rm HMR}<\kappa_{\rm fun}<\kappa<\beta,
\]

则它在外部为正。为了由式 (7) 严格推出指数级负修补，需要证明两个**全域一致**估计：

\[
\lim_{a\to\infty}\frac1a\log\int v_a\,d\nu_{\kappa a}^{\rm fix}=G_*,
\qquad
\limsup_{a\to\infty}\frac1a\log\int_{X_{\beta a}}v_aH_{a,p}\,d\omega
\le \sup_{x\ge\beta}\widetilde g(x),
\tag{15}
\]

其中第一积分最终为正，\(\widetilde g=g\) 于 \((0,1/2)\)，\(\widetilde g=g_+\) 于 \((1/2,\infty)\)。式 (12)–(14) 说明右侧严格小于 \(G_*\) 当 \(\beta>K_{\rm HMR}\)。若式 (15) 成立，则任何此类局部完整修补的负部相对范数都至少有指数率 \(G_*-\widetilde g(\beta)>0\)。

目前尚未证明式 (15)。需控制的不只是一个固定 \(x\) 的鞍点：包括全自旋权重、\(x=1/2\) 两支过渡、无界高能尾部，以及实际源的有符号配对。恰取临界最优混合泛函时，领先前因子在主峰处消失，更需避免未经论证的抵消推断；以上严格偏移的泛函选择消除了这一特定零点，却没有自动补齐全域一致估计。

相函数也给出了可检验的边界层尺度。令 \(u=(E+\sqrt{E^2-J^2})/2\)、\(v=(E-\sqrt{E^2-J^2})/2\)，则 \(\mathcal S=2\sqrt u\)，外部是 \(u>B\)，\(E=u+v\)。对于固定 \(\beta>K_{\rm HMR}\)、\(\beta\ne1/2\)，写 \(u=\beta a+s\)，\(s,v=O(1)\)。对偶权重的候选指数展开为

\[
a\widetilde g(\beta)+\widetilde g'(\beta)s-2\pi t_\beta v+O(a^{-1}(s+v)^2),
\]

其中 \(t_\beta\) 是对应分支鞍点的 \(t(z)>0\)。\(\widetilde g'(\beta)<0\)，所以候选集中尺度是 \(u-B=O(1)\)、\(v=O(1)\)，即 \(J=O(\sqrt a)\)，围绕 action 边界而非仅围绕 \(E=B\)。这是精确相函数的 Taylor 结论，尚不是有限 \(a\) 泛函积分的集中定理。式 (15) 的一致估计若加强为这条集中结论，才能使用上一节的定位不等式。

因此本文不把相函数图景当作式 (15) 的证明。即使完成式 (15)，其直接范围也是 \(\kappa>K_{\rm HMR}\) 的不可能区，不能自动缩小黄金比例下界与 HMR 上界之间的未决区间。对于该未决区间，完整双对偶问题仍可能具有很小但非零的最优误差。

## 复核与来源

`minimax_audit` 独立复核了式 (5) 的实复处理、有限值达到性、边界原子、完整模性和可测初始分子进入局部 signed-cell 步骤的条件。`hmr_saddle` 独立推出式 (10)–(14) 的两支极值、严格单调性和端点，并指出固定比值渐近不能代替式 (15) 的一致估计。`universal_bound` 进一步独立复核了式 (5)、(8)、(9)、固定 anchor 基准和 HMR 轮廓的 \(L^1\) 闭包处理；记录见 [relative-review.md](relative-review.md)。[HMR 固定版本](https://arxiv.org/html/1905.01319v2)提供解析泛函及其固定比值渐近；其普适谱结论和迁移范围见本单元另附的上界与复核记录。本文未修改输入或其他研究单元，未进行实际谱枚举，未生成数值证书。
