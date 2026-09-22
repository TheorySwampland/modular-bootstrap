# 固定有限模约束无法保持大尺度修补障碍

对任何在选择 \(a\) 之前固定的有限组完整 \(S\) crossing 取值约束，实际删隙源的相对修补极小值在 \(0<\kappa<\beta<1\) 时指数趋于零。系数可以任意依赖 \(a\)，包括指数大的相互抵消。分母始终保留全部外部能量和全部整数自旋；证明只用其中有限行作下界，而没有把优化问题截断。

这个结论与 [完整相对修补对偶](relative-duality.md)一致：固定有限约束的极小值先随 \(a\) 趋零，但全部约束的极限可以被 HMR 保持在正值以上。因此想在大尺度证明一个固定正的障碍，约束集合必须随尺度改变。仅增加求解精度或允许更剧烈的有限维系数抵消不能替代这一步。

## 定义与源前提

固定 \(0<\kappa<\beta<1\)、\(p\ge10\) 和有限集合 \(\mathcal T\subset\mathbb H\)，均不随 \(a\) 变化。取 \(b=\kappa a\)、\(B=\beta a\)，使用

\[
\mathcal S(E,J)=\sqrt{E+J}+\sqrt{E-J},\quad
\Omega_B=\{E>0,\ E\ge|J|,\ \mathcal S(E,J)\le2\sqrt B\},
\]

\[
H_{a,p,J}(E)=\frac{\epsilon}{(a+E+1)^p}
e^{2\pi\sqrt a\mathcal S(E,J)},\qquad \epsilon>0\text{ 固定},
\]

以及 \(d\omega_0=dE/E\)、\(d\omega_J=dE/\sqrt{E^2-J^2}\)。所有自旋取整数。令

\[
g_z(E,J)=\sqrt{\operatorname{Im}z}\,
e^{-2\pi\operatorname{Im}z\,E+2\pi i\operatorname{Re}z\,J},
\quad k_\tau=g_\tau-g_{-1/\tau},
\]

\[
V_{\mathcal T}=\operatorname{span}_{\mathbb R}
\{\Re k_\tau,\Im k_\tau:\tau\in\mathcal T\}.
\]

源可取原始真空正能量限制

\[
\nu_a^{\rm vac}=-(q_a^{\rm vac}d\omega)_{0<E\le\kappa a},
\]

也可取完整阈值已归零的固定-anchor 源

\[
F_a^{\rm fix}=F_a^{\rm MWK}+6\mathcal A_{D_0},\qquad
\nu_a^{\rm fix}=-(\mu_a^{\rm fix})_{0<E\le\kappa a},
\quad D_0\ge2\text{ 先固定}.
\]

第二个源包括 anchor 的直接和诱导连续输出。这里两个源都只含 \(0<E\le\kappa a\) 的普通测度，明确不含负能量真空特征标；若把该真空也放进源，下面的估计不成立。原始真空连续源本身并不宣称基准阈值已经归零。

唯一需要的定量源输入是：对充分大的 \(a\)，

\[
|q_{a,J}^{\rm vac}(E)|\le1100aE\,
e^{2\pi\sqrt a\mathcal S(E,J)},\qquad
\sum_J\int_{0<E\le R}E\,d\omega_J\le3R^2\quad(R\ge2),
\tag{1}
\]

以及固定 anchor 的正能量普通测度在每个正温度下绝对热收敛，且不依赖 \(a\)。这些是已有真空与固定 anchor 输入；不需要改进逆算子或新的正性定理。

## 定理

存在 \(C<\infty\)、\(a_0<\infty\)，依赖固定 \(\mathcal T,\kappa,\beta,p,\epsilon\) 和所选固定 anchor，使对上述任一源、全部 \(a\ge a_0\) 和 \(v\in V_{\mathcal T}\)，

\[
\boxed{
\left|\int v\,d\nu_a\right|
\le C a^{p+4}e^{-\gamma_\kappa a}
\sum_J\int_{\Omega_{\beta a}^c}|v(E,J)|H_{a,p,J}(E)d\omega_J(E),
\quad
\gamma_\kappa=2\pi(1-\sqrt\kappa)^2>0.}
\tag{2}
\]

令 \(D_{\mathcal T,p}(a)\) 为只要求这组有限完整 crossing 约束、但仍允许全部连续全自旋外部输出的相对 \(L^\infty\) 修补极小值。由固定参数精确对偶，

\[
\boxed{D_{\mathcal T,p}(a)\le Ca^{p+4}e^{-\gamma_\kappa a}.}
\tag{3}
\]

本结论不是全部模性约束的修补上界，也没有生成正整数离散谱。

## 有限节点与轨道平衡

若 \(V_{\mathcal T}=\{0\}\)，结论显然。以下加入所有 \(\tau\in\mathcal T\) 的 \(S\) 像及反射 \(Cz=-\bar z\)，再合并 \(z\sim z+n\)、\(n\in\mathbb Z\)。得到有限个互异节点 \(z_j=x_j+iy_j\)，其中 \(x_j\) 按模 1 取值。每个 \(v\in V_{\mathcal T}\) 都能写成

\[
v(E,J)=\sum_{j=1}^m c_j g_{z_j}(E,J).
\tag{4}
\]

这里允许 \(c_j\) 为复数，而所得 \(v\) 为实数。\(\sqrt{y_j}\) 留在 \(g_{z_j}\) 内，不能吸收到系数后仍沿用下面的不加权平衡式。

每个原始或反射 crossing 差的两端属于同一个 \(\mathrm{PSL}_2(\mathbb Z)\) 轨道，因为 \(C\) 与 \(S\) 交换并将 \(T\) 变为 \(T^{-1}\)。所以对每个轨道 \(\mathcal O\)，

\[
\sum_{z_j\in\mathcal O}c_j=0.
\tag{5}
\]

同一轨道中至多有一个不同模 \(T\) 节点的高度大于 1。确实，若 \(y_h>1\)，另一个不同模 \(T\) 的节点由矩阵 \(\begin{pmatrix}a&b\\c&d\end{pmatrix}\)、\(c\ne0\) 得到，其高度满足

\[
y'=\frac{y_h}{|cz_h+d|^2}\le\frac1{c^2y_h}\le\frac1{y_h}<1.
\]

记低节点集合 \(L=\{j:y_j\le1\}\)。对每个高节点 \(h\)，式 (5) 因而给出

\[
|c_h|\le\sum_{j\in L\cap\mathcal O_h}|c_j|.
\tag{6}
\]

如果没有非零低节点系数，整个 \(v\) 为零。系数任意依赖 \(a\) 不影响这些恒等式。

## 全外部分母的有限维下界

下面的常数只依赖已经固定的节点集合。对任意复系数 \(b_j\)，有限维范数等价给出

\[
\sum_{J=0}^{m-1}\int_0^1
\left|\sum_{j=1}^m b_j\sqrt{y_j}\,
e^{-2\pi y_jt+2\pi ix_jJ}\right|dt
\ge c_{\mathcal T}\max_j|b_j|,
\quad c_{\mathcal T}>0.
\tag{7}
\]

该左侧确为范数：若为零，则每个固定 \(J\) 上的连续指数和在 \([0,1]\) 恒为零。先按不同 \(y_j\) 使用指数函数线性无关性，再在同一高度组对 \(J=0,\ldots,m-1\) 使用互异 \(e^{2\pi ix_j}\) 的 Vandermonde 矩阵，就得全部 \(b_j=0\)。因此系数球紧性给出统一的正下界，包含任意精细的系数抵消。

对每个低节点 \(l\in L\)，在有限行 \(J=0,\ldots,m-1\) 取能量窗口

\[
E=E_l+t,\qquad E_l=a/y_l^2,\qquad0\le t\le1.
\]

因为 \(E_l\ge a>\beta a\)，这些固定自旋窗口在充分大 \(a\) 时都位于 \(\Omega_{\beta a}^c\)。例如 \((E+\sqrt{E^2-J^2})/2\ge E-J^2/(2E)>\beta a\)。其权重一致满足

\[
H_{a,p,J}(E)d\omega_J(E)
\ge c_l a^{-p-1}e^{4\pi a/y_l}\,dt.
\tag{8}
\]

这里 \(d\omega_J\ge dE/E\)，固定自旋对 \(2\pi\sqrt a\mathcal S\) 的损失有界，\((a+E+1)^{-p}\) 为固定常数乘 \(a^{-p}\)。

将式 (7) 应用于 \(b_j=c_j e^{-2\pi y_jE_l}\)，式 (8) 给出整个外部分母 \(\mathfrak D_a(v)\) 的下界

\[
\boxed{\mathfrak D_a(v)
\ge c a^{-p-1}|c_l|e^{2\pi a/y_l}
\qquad(l\in L).}
\tag{9}
\]

同一个正 \(c\) 可用于有限个低节点。这里只丢弃了分母中的非负积分来证明下界，原分母仍是全域积分。

## 源分子的统一上界

定义

\[
M_\kappa(y)=\max_{0\le x\le\kappa}
\{4\pi\sqrt x-2\pi yx\}.
\]

式 (1) 和 \(\mathcal S(E,J)\le2\sqrt E\) 得

\[
\left|\int g_{z_j}\,d\nu_a\right|
\le C_j a^3e^{aM_\kappa(y_j)}.
\tag{10}
\]

真空部分的明确系数可取 \(3300\sqrt{y_j}\kappa^2\)。保留 \(E\) 分子再使用累计矩数界，避免了标量 \(dE/E\) 零端点的虚假发散。固定 anchor 的绝对热配对至多一个与 \(a\) 无关的常数，故可吸收到式 (10)。

若 \(0<y\le1\)，因 \(\kappa<1\)，最大值在 \(x=\kappa\)，且

\[
M_\kappa(y)-\frac{2\pi}{y}
=-2\pi\left(\frac1y+y\kappa-2\sqrt\kappa\right)
\le-2\pi(1-\sqrt\kappa)^2=-\gamma_\kappa.
\tag{11}
\]

最后一步也可直接由 \((1/y-1)+\kappa(y-1)=(1-y)(1/y-\kappa)\ge0\) 看出。因此每个低节点的式 (10) 贡献由式 (9) 控制为

\[
C a^{p+4}e^{-\gamma_\kappa a}\mathfrak D_a(v).
\]

对高节点 \(h\)，\(M_\kappa(y_h)\le M_\kappa(1)\)，而轨道平衡式 (6) 把 \(|c_h|\) 控制为低节点系数之和。对每个这样的低节点 \(l\)，

\[
M_\kappa(y_h)-2\pi/y_l
\le M_\kappa(1)-2\pi=-\gamma_\kappa.
\]

再用式 (9) 得到同一上界。有限求和完成式 (2)。没有任何步骤要求系数有多项式增长、固定归一化或不随 \(a\) 变化。

## 与完整问题的量词差异

本节取继承完成预算的归一化 \(\epsilon=(2^{20}66^6)^{-1}\)。任意其他固定 \(\epsilon>0\) 仍满足上面的定理，但下面的 \(1/4\) 必须按归一化同比缩放。

若固定枚举一组稠密的完整 crossing 约束，则每个固定 \(N\) 都满足式 (3)。与此同时，[完整对偶的条件性 HMR 推论](relative-duality.md)在固定-anchor 源及其继承完成前提下，对

\[
K_{\rm HMR}<\kappa<\beta<1
\]

给出全约束最小值 \(D_{\infty,10}(a)>1/4\) 于充分大 \(a\)。因此

\[
\lim_{N\to\infty}\lim_{a\to\infty}D_{N,10}(a)=0,
\qquad
\liminf_{a\to\infty}\lim_{N\to\infty}D_{N,10}(a)\ge\tfrac14.
\tag{12}
\]

任何从这一个固定枚举中提取、并在无界尺度持续证明固定正障碍的截断阶数都必须趋于无穷。本证明没有给出 \(N\) 关于 \(a\) 的必要增长率，因为范数等价常数和窗口起始尺度依赖整个节点集合。若取值点本身随 \(a\) 移动，即使点数固定，也已超出定理范围；同样，随阶数或尺度变化的导数泛函不能作为固定取值集合处理。

## 证据范围

完整证明通过了独立[复核](../work/finite-crossing-review.md)。

证明是有限维范数等价、模轨道几何和已有源界的解析推导，不依赖浮点采样。`finite_crossing_audit` 及其独立分母审查复核了节点合并、轨道平衡、全外部分母和任意尺度依赖系数的处理，未发现推导缺口。它没有改变 full-S/T 的定义，也没有把固定有限取值解宣称为模不变谱。HMR 只用于式 (12) 的条件性比较，不参与式 (2)–(3) 的证明。原始源界与固定-anchor 假设可从 [relative-repair.md](../work/relative-repair.md) 和其输入链接追溯。

The [quantitative growing-grid extension](constraint-complexity.md) replaces fixed-dimensional norm equivalence by explicit Vandermonde bounds. For its compact height and polynomial-separation hypotheses, a persistent positive obstruction requires N = Ω(a/log a) when N = o(a). It does not extend the theorem to arbitrary moving nodes or confluent derivative functionals.
