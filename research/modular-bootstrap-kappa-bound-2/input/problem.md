# 研究问题

## 谱类

采用上游 [谱定义与 gap theorem](upstream/paper/sections/02-setup.tex) 的 genus-one 谱类 \(\mathcal U_c\)。左右中心荷为 \(c_L=c_R=c>1\)，总中心荷为 \(2c\)。令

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

对非空非真空谱，令 \(\Delta_1(Z)=\inf_\alpha\Delta_\alpha\)，取遍所有自旋。局部有限性使实际谱的 gap 达到。研究完整谱类的渐近最大能力

\[
\kappa_* =\sup\left(\{0\}\cup\left\{\kappa>0:\quad
\exists c_n\to\infty,\ \exists Z_n\in\mathcal U_{c_n},\quad
\forall n,\ \Delta_1(Z_n)\ge(1+\kappa)\frac{c_n-1}{12}\right\}\right).
\]

核心目标是确定 \(\kappa_*\)，并区分上确界与端点可达性。\(\kappa\) 先固定，再选择无界中心荷族。若最优值仅可逼近，须说明这一点；若证明最优参数本身有可行族，须给出其量词。只有 gap 比值的下极限结论时，应明确它如何为每个更小固定参数提供下界，而不能据此声称端点达到。

此优化范围是整个 \(\mathcal U_c\)，不是某个 MWK 构造输出类。允许新的构造、存在性论证、普适约束或其他适当方法。具体反例或谱族是证明可达性的手段之一。若得到对每个充分大实中心荷成立的更强结论，应保留，不降为仅子列结论。

## 结果边界

* 下界需要完整可容许谱族或相应存在性证明；固定 \(\delta\) 的 \(\Delta_1=a+\delta\) 族只有归一化 excess 趋零。
* 普适上界必须覆盖整个 \(\mathcal U_c\)；某个算子、保护区域、估计范数、修补方法或构造子类的障碍仅在其适用范围成立。
* 两端接近、某个指定 κ 的可行性和有限数值实验都不自动确定最优值。

这一定义保留旧 unit 的固定参数／无界族量词，并按 Owner 的要求把优化范围开放到全部上游可容许谱。旧 unit 中“围绕现有 MWK 机制”的路线限制不属于本题。
