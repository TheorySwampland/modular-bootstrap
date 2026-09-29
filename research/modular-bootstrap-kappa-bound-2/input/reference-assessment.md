# 上游评估

核对日期：2026-09-29。原文与固定版本见 [输入说明](README.md#reference)。

## 当前条件性基准

[9 月 28 日评估](upstream/research/conjecture-d/kappa-theorem-progress-2026-09-28/review.md) 与 [最新原始报告](upstream/research/conjecture-d/kappa-theorem-progress-2026-09-28/packages/kappa_obstacle_barrier_20260928/report.md) 给出：在明列的 P1–P4 下，

\[
\forall\kappa\in(0,0.142351]\quad
\exists a_0(\kappa)<\infty\quad
\forall a\in\mathbb R,\ a\ge a_0(\kappa)\quad
\exists Z\in\mathcal U_{12a+1}:\ \widehat E_1(Z)=\kappa a.
\]

因此当前这条路线的条件性基准为 **\(\kappa_*\ge0.142351\)**。它覆盖整个区间、全实数量词和精确 gap。参数 0.142351 是一个已包含端点的条件性可行值，不是已经确定的最优值。

| 前提 | 必须保留的范围 |
| --- | --- |
| P1：canonical／spectral | 固定 canonical continued kernel 的对称性、全自旋一致算术估计、完整 modular completion 和 ordinary-measure 谱恒等式；MWK vacuum factorization、signed remainder、scalar-origin 可积性及阈值 −6 |
| P2：同一 shaped inverse／anchor | 固定 R11 的正 compression、ordinary-measure inverse、all-spin anchor、real observations、analytic-part bounds、normalization 与全部 exterior points 的估计；实际算子保持原设定 |
| P3：integer design | 固定 S4 的 quantitative unit-weight theorem、exact integer-mass endpoint 与 positive-inset／half-open nodes，适用于带 variation reserve 的 signed functional |
| P4：真实 tail repair | 固定 CG 的 rectangular band、scalar [2C,3C] anchor 和完整 short-cell bound；常数 373000，对全部实 C≥2 成立且含 direct anchor；与 initial shaped operator 分别使用各自估计 |

原报告提供有限参数与完整估计、延续论证；上游本地核查记录主算术 61/61、Fraction 係数检查、障碍常数 14/14，并另做完整性及常数核对。这些检查不等于对 P1–P4 的完整独立证明，也没有给出 numerical \(a_0(\kappa)\) 或 actual spectrum。

## 方法障碍与普适界

[超调和障碍证明](upstream/research/conjecture-d/kappa-theorem-progress-2026-09-28/packages/kappa_obstacle_barrier_20260928/obstacle_barrier.md) 限制的是指定的两条严格 harmonic-envelope 判据：

| 常数 | 逻辑地位 |
| --- | --- |
| \(K_{\rm env}(12.56656)=0.142351664446740\ldots\) | 固定 q 下该判据的上限 |
| \(K_{\rm env}(4\pi)=0.142355955194669\ldots\) | 所有 q≥4π 的同类判据共同上限；也覆盖有限非连通实补偿支撑 |
| \(K_{\rm HMR}=0.411209376108679\ldots\) | 保留已发表 HMR Virasoro functional theorem 后，对本题适用的普适必要界 |

前两个数不是 \(\kappa_*\) 的普适上界；没有证明每个可容许谱都必须满足该 harmonic-envelope 系统，也没有证明其共同上限可以由有限构造达到。因此不能写成 \(\kappa_*\ge K_{\rm env}(4\pi)\)，或宣称最优值已夹在 0.142351 与 0.142356 之间。

[上游评估第 5 节](upstream/research/conjecture-d/kappa-theorem-progress-2026-09-28/review.md#5-普遍必要界及其他本地研究) 引用的 repository 声称为 \(\Delta_1<0.11714c\)。同一固定提交中的 [Conjecture C round 21](https://github.com/chimingchang/modular-bootstrap/blob/cab0bd30072d431e98c73019602580531cd4713a/research/conjecture-c/round-21.md) 已报告更强的 \(\Delta_1<0.116837c\)，若完整定理成立，则给出 \(\kappa_*\le12(0.116837)-1=0.402044\)。[Round 24](https://github.com/chimingchang/modular-bootstrap/blob/cab0bd30072d431e98c73019602580531cd4713a/research/conjecture-c/round-24.md) 保持该大 c 系数不变。完整 kernel、contour 与谱交换论证的独立核查仍未完成，故不将该声称列为已确立的普适界。

## 论文与历史基线

[上游独立稿](upstream/paper/paper.tex) 的谱定义与 Gap families 定理，给出对每个固定充分小正 κ、所有充分大实 a 的精确 gap 族。其 [充分 \(\kappa_0\) 公式](upstream/paper/appendices/D-global-estimates.tex) 仍依赖解析常数，不能将取最小中的 1/100 单独当作区间端点。9 月 28 日研究成果没有改写论文定理。

[9 月 19 日记录](upstream/kappa-record.md) 与 [总结](upstream/kappa-summary.md) 中的黄金区间约 0.09017，是更早的条件性基准。向本题迁移还须核对全实数量词等接口；它不再代表当前上游的最好定量存在结果。固定 δ 的 part (ii) 和 smoothed BTZ entropy 结果也不改变本题的目标量词。
