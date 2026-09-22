# 已有研究

本文件整理同仓库 lean-2 的反例结果，以及 reference 仓库截至 2026-09-19 第 19 轮的 κ 研究，作为本单元的数学背景。来源版本与证据范围见 [输入说明](README.md)。

## 已有反例

[lean-2 的公开定理源码](../../modular-bootstrap-conjecture-d-lean-2/output/ConjectureD/Counterexample.lean)给出某个固定整数 M > 100：对每个充分大的自然数 n，存在单侧中心荷 c = 12Mn + 1、精确 gap 为 (M + 1)n 的可容许 pure torus 谱。这对应一个固定正参数 κ = 1/M，尚未给出该构造的最优 κ。

## 已报告的范围

上游报告的最大明确可行值和充分起始尺度是

\[
\kappa=0.090169943749,\qquad a_0=10^{16}.
\]

在对应优化构造及所列解析前提下，充分渐近范围是

\[
0<\kappa<\kappa_{\rm golden}
=\frac{5\sqrt5-11}{2}
=0.090169943749474241\ldots.
\]

这为该构造族的可达上确界提供下界。端点是否达到、更大的 κ 是否可行，以及真正上界仍开放。lean-2 的反例存在定理可作为基础；上述数值涉及另外的保护区域和定量估计，采用时需核对其具体推导。

## 构造和瓶颈

第 11 轮把初始保护区改为

\[
\Omega_B=\{(E,J):E>0,\ |J|\le E,\quad
\sqrt{E+J}+\sqrt{E-J}\le2\sqrt B\}.
\]

这需要在新区域上定义逆算子与 anchor。开隙尺度 b = κa 和保护尺度 B_g = βa 分离。已有充分开隙估计中的指数率为

\[
4\pi\sqrt\kappa
+q\sqrt{\beta(\beta-\kappa)}
-4\pi\sqrt\beta,
\qquad \beta>\kappa.
\]

相应估计允许每个固定 q > 4π，在充分大尺度下使用依赖 q 的前因子；优化这一充分模型得到黄金比例端点。改善它可以来自更精确的实际源修补估计、不同构造或其他机制；该模型自身没有证明不可逾越性。

第 16 轮报告实际 scalar block 满足 log ‖A_B⁻¹‖ = Θ(√B)。第 18 轮在其 canonical 模性、正性及定量前提下，对全自旋、偶对称限制和相关 spinning Schur complement 得到

\[
4\pi\le\liminf_{B\to\infty}\frac{\log\|X_B^{-1}\|}{B}
\le\limsup_{B\to\infty}\frac{\log\|X_B^{-1}\|}{B}\le8\pi.
\]

因此这项报告中的完整逆算子确有线性指数成本，但两端系数尚未证明 sharp，实际待修补源的响应也需单独分析。其 thermal test 对一种统一加权修补估计强制 q ≥ 2π，尚不能判定 q = 2π 可达，也未证明必须 q ≥ 4π。

[无 Θ／半开 cell 比较](source/comparison/comparison.md)把同一充分 κ 范围移植到优化的无 lattice 初始化和半开选择器，保留一个精确首标量 Δ₁ = a + b。该移植没有把原长 cell 方案的所有定量参数自动更新为这些数值。

第 19 轮改进后续短 cell，在其前提下可取

\[
k(L)=\left\lceil6\sqrt{a(L+2)}\right\rceil,
\qquad a,L\ge10^6.
\]

这一估计控制保护边界附近的完整修补列；初始开隙源距保护边界是 O(a)，未被该局部估计覆盖。故它尚未提高 κ 范围。矩次数的减少也没有直接给出实际节点数或运行时间。

## 阅读路径

优先从能支撑当前问题的推导进入；无需按历史顺序重做全部计算。

| 材料 | 作用 |
| --- | --- |
| [第 11 轮](source/round-17/inputs/kappa_round16/inputs/kappa_round15/inputs/kappa_round14/inputs/kappa_round13/inputs/kappa_round12/inputs/kappa_round11/analysis.md) | 改变保护区域、重建逆与 anchor，黄金比例充分端点的来源 |
| [第 13 轮](source/round-17/inputs/kappa_round16/inputs/kappa_round15/inputs/kappa_round14/inputs/kappa_round13/analysis.md) | 最佳明确可行值、有限参数链与临界正性估计 |
| [第 16 轮](source/round-17/inputs/kappa_round16/analysis.md)、[第 17 轮](source/round-17/analysis.md)、[第 18 轮](source/round-18/analysis.md) | scalar、Schur 与全自旋逆的结构及必要成本 |
| [构造比较](source/comparison/comparison.md) | 无 Θ、半开 cell 与精确首标量 |
| [第 19 轮](source/round-19/analysis.md) | 后续短 cell 的完整修补与矩次数改进 |

## 原始推导索引

第 17 轮包递归保留了第 5–16 轮及其程序和证书，目录关系保持原样；外层包名作了便于阅读的整理。第 1–4、18、19 轮及构造比较另列。

| 轮次 | 推导 | 主要报告内容 |
| --- | --- | --- |
| 1 | [原始分析](source/round-01/kappa-analysis.md) | 分离四项完整修补误差 |
| 2 | [原始分析](source/round-02/kappa_analysis.md) | 负质量估计与辅助参数 |
| 3 | [原始分析](source/round-03/analysis.md) | 全空间逆和 anchor 的定量改进 |
| 4 | [原始分析](source/round-04/analysis.md) | 修补预算与充分条件 |
| 5 | [原始分析](source/round-17/inputs/kappa_round16/inputs/kappa_round15/inputs/kappa_round14/inputs/kappa_round13/inputs/kappa_round12/inputs/kappa_round11/inputs/kappa_round10/inputs/kappa_round9/inputs/kappa_round8/inputs/round7/inputs/round6/inputs/round5/analysis.md) | 延迟初始 cutoff |
| 6 | [原始分析](source/round-17/inputs/kappa_round16/inputs/kappa_round15/inputs/kappa_round14/inputs/kappa_round13/inputs/kappa_round12/inputs/kappa_round11/inputs/kappa_round10/inputs/kappa_round9/inputs/kappa_round8/inputs/round7/inputs/round6/analysis.md) | 初始阶段参数与可行范围 |
| 7 | [原始分析](source/round-17/inputs/kappa_round16/inputs/kappa_round15/inputs/kappa_round14/inputs/kappa_round13/inputs/kappa_round12/inputs/kappa_round11/inputs/kappa_round10/inputs/kappa_round9/inputs/kappa_round8/inputs/round7/analysis.md) | 初始行的低阶矩匹配 |
| 8 | [原始分析](source/round-17/inputs/kappa_round16/inputs/kappa_round15/inputs/kappa_round14/inputs/kappa_round13/inputs/kappa_round12/inputs/kappa_round11/inputs/kappa_round10/inputs/kappa_round9/inputs/kappa_round8/analysis.md) | 初始修补估计 |
| 9 | [原始分析](source/round-17/inputs/kappa_round16/inputs/kappa_round15/inputs/kappa_round14/inputs/kappa_round13/inputs/kappa_round12/inputs/kappa_round11/inputs/kappa_round10/inputs/kappa_round9/analysis.md) | 保留多项式前因子 |
| 10 | [原始分析](source/round-17/inputs/kappa_round16/inputs/kappa_round15/inputs/kappa_round14/inputs/kappa_round13/inputs/kappa_round12/inputs/kappa_round11/inputs/kappa_round10/analysis.md) | 目标依赖的重建与加权修补 |
| 11 | [原始分析](source/round-17/inputs/kappa_round16/inputs/kappa_round15/inputs/kappa_round14/inputs/kappa_round13/inputs/kappa_round12/inputs/kappa_round11/analysis.md) | 等真空指数保护区及黄金比例端点 |
| 12 | [原始分析](source/round-17/inputs/kappa_round16/inputs/kappa_round15/inputs/kappa_round14/inputs/kappa_round13/inputs/kappa_round12/analysis.md) | 逼近既有端点的有限参数 |
| 13 | [原始分析](source/round-17/inputs/kappa_round16/inputs/kappa_round15/inputs/kappa_round14/inputs/kappa_round13/analysis.md) | 临界正性及最佳明确可行值 |
| 14 | [原始分析](source/round-17/inputs/kappa_round16/inputs/kappa_round15/inputs/kappa_round14/analysis.md) | scalar kernel 的 Mellin 结构 |
| 15 | [原始分析](source/round-17/inputs/kappa_round16/inputs/kappa_round15/analysis.md) | Hankel、负本征函数及 Schur 分解 |
| 16 | [原始分析](source/round-17/inputs/kappa_round16/analysis.md) | scalar inverse 的 √B 对数增长 |
| 17 | [原始分析](source/round-17/analysis.md) | cuspidal Gram 项与 scalar range leakage |
| 18 | [原始分析](source/round-18/analysis.md) | 全自旋逆的线性指数成本 |
| 19 | [原始分析](source/round-19/analysis.md) | 后续短 cell 的平方根矩次数 |

报告及包内 REVIEW 属于原研究记录；所存证书只能证明其程序实际检查的数值或代数结论。输入导入检查与数学复核的范围见 [输入说明](README.md)。
