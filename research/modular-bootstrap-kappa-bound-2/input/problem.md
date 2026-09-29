# 研究问题

## 谱类

目标与量词以 [上游主问题记录](upstream/research/conjecture-d/kappa-theorem-goal-2026-09-26.md) 第 1 节为准。采用上游 [谱定义与 gap theorem](upstream/paper/sections/02-setup.tex) 的 genus-one 谱类 \(\mathcal U_c\)。左右中心荷为 \(c_L=c_R=c>1\)，总中心荷为 \(2c\)。令

\[
a=\frac{c-1}{12},\qquad \Delta=h+\bar h,\qquad J=h-\bar h,\qquad \widehat E=\Delta-a.
\]

这里 \(\widehat E\) 对应旧 unit 的 \(E\)；上游论文的圆柱能量另记 \(E_{\mathrm{cyl}}=\Delta-c/12=\widehat E-1/12\)。这些有限中心荷平移不能混用。

对 \(q=e^{2\pi i\tau}\)，固定 Virasoro 特征标

\[
\chi_0(\tau)=\frac{q^{-a/2}(1-q)}{\eta(\tau)},\qquad
\chi_h(\tau)=\frac{q^{h-a/2}}{\eta(\tau)}\quad(h>0).
\]

\(\mathcal U_c\) 包含且仅包含满足下列条件的谱配分函数

\[
Z(\tau,\bar\tau)=|\chi_0(\tau)|^2+\sum_\alpha d_\alpha\chi_{h_\alpha}(\tau)\overline{\chi_{\bar h_\alpha}(\tau)}.
\]

* 真空模块唯一且重数为一；每个非真空 primary 都有 \(h_\alpha,\bar h_\alpha\ge(c-1)/24>0\)。等价的 uncensored／pure 条件为 \(\widehat E_\alpha\ge|J_\alpha|\)，包含边界。
* \(d_\alpha\in\mathbb Z_{>0}\)，\(J_\alpha\in\mathbb Z\)。重合的谱点按总重数计算。
* 谱离散、局部有限，任意有限维数以下按重数计只有有限个 primary；对每个 \(t>0\)，\(\sum_\alpha d_\alpha e^{-t\Delta_\alpha}<\infty\)。
* 同一 \(Z\) 在整个上半平面满足完整的 \(S:\tau\mapsto-1/\tau\) 和 \(T:\tau\mapsto\tau+1\) 不变性，\(\bar\tau\) 按复共轭变换。

不增加 parity、OPE 或高 genus 一致性条件；也不把连续谱、非整数重数、仅虚轴 crossing 或有限截断解当作 \(\mathcal U_c\) 中的对象。该问题研究 torus 谱，并不要求先构造完整 CFT。

## 优化目标

对非空非真空谱，令 \(\Delta_1(Z)=\inf_\alpha\Delta_\alpha\)，取遍所有自旋，\(\widehat E_1=\Delta_1-a\)。局部有限性使实际谱的 gap 达到。研究 Theorem 2.2(i) 的最优存在范围；以下定义逐字保留上游主问题的公式：

\[
\begin{aligned}
\mathcal P(K):\quad&
\forall\kappa\in(0,K)\ \exists a_0(\kappa)>0\
\forall a\in\mathbb R,\ a\ge a_0(\kappa),\\
&\exists Z\in\mathcal U_{12a+1}
\quad\text{such that}\quad \widehat E_1(Z)=\kappa a,\\
\kappa_*:=\;&\sup\{K>0:\mathcal P(K)\}.
\end{aligned}
\]

核心目标是确定 \(\kappa_*\)，即上述整段存在命题所允许的最优区间端点。每个固定 \(0<\kappa<K\)，都必须在所有充分大的实数 \(a\) 上存在完整谱，且

\[
\widehat E_1(Z_{a,\kappa})=\kappa a,\qquad
\Delta_1(Z_{a,\kappa})=(1+\kappa)a.
\]

## 量词与范围

* 结论须覆盖整个 \(0<\kappa<K\)。单个较大的可行 κ 不能自动给出同样大的 K，因为没有预先假定可行参数集合无空洞。
* 对每个固定 κ，涵盖所有充分大的实数 a；中心荷子列或仅整数 a 的族不满足本题量词。
* Gap 为精确等式。仅有 gap 下界或渐近斜率，须额外证明如何得到所要求的精确 gap，才能用于本题的存在区间。
* \(a_0(\kappa)\) 可以依赖 κ，构造与辅助参数也可依 κ 选择；不要求 κ 接近 K 时阈值一致有界，也不要求所有 κ 共用固定几何。
* 优化对象是全部 \(\mathcal U_c\)，不限定 MWK、repair、anchor、cell、selector 或任何既有构造。具体谱族或反例是可用手段，方法选择保持开放。
* 不要求首个 primary 为 scalar、重数为一或保留已有 near-gap／BTZ entropy 公式。固定 \(\delta\) 的 part (ii) 是另一个量词问题。

\(\kappa_*\) 是区间端点的上确界；\(\kappa=\kappa_*\) 本身是否存在同样覆盖所有充分大实数 a 的精确 gap 族，须单独区分。某一方法的适用上限不等于 \(\kappa_*\) 的普适上界。

旧 unit 的“某个中心荷子列上 gap 至少为目标值”的优化量不用于定义本题。其结果只有在保留原假设并完成量词与精确等式的衔接后，才能作为这里的存在下界；对所有可容许谱成立的上界则仍可使用。
