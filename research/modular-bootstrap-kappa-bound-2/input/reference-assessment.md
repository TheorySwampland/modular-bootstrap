# 上游评估

核对日期：2026-09-29。输入仍固定在 `chimingchang/modular-bootstrap` 的提交 `cab0bd30072d431e98c73019602580531cd4713a`；本地 reference 工作树为 `3e55366ad284ea9f875b66a767e81afe18c5ece6`。本次通过只读 `git ls-remote` 核对到上游 `main` 已为 `736593ab602f7606e2eac210cb43065e301efa2e`，并比较可用的 Git 对象：下述主问题记录与整个 2026-09-28 进展目录在两份上游提交间没有变化。没有移动 reference 工作树。[清单](upstream/manifest.json) 记录文件版本、Git blob、SHA-256 与此次比较范围。

## 主问题

[κ 研究主问题](upstream/research/conjecture-d/kappa-theorem-goal-2026-09-26.md) 第 1 节明确规定：\(\kappa_*\) 是使 Theorem 2.2(i) 的整段存在命题 \(\mathcal P(K)\) 成立的 K 的上确界。每个固定 \(0<\kappa<K\) 都要覆盖所有充分大的实数 a，并有精确 gap \(\widehat E_1=\kappa a\)。单点、中心荷子列、gap 不等式或渐近斜率不自动满足该命题。第一层不强制为 scalar 或 unit multiplicity，也不强制保留既有构造或 entropy 公式。

这一目标记录及其 9 月 28 日更新已经存在于原固定提交中。本次补入遗漏的文件；目标以其第 1 节为准，最新进展以第 5 节及相应原始报告为准，较早章节的黄金基准保留为历史记录。

## 当前条件性基准

[9 月 28 日评估](upstream/research/conjecture-d/kappa-theorem-progress-2026-09-28/review.md) 与 [最新原始报告](upstream/research/conjecture-d/kappa-theorem-progress-2026-09-28/packages/kappa_obstacle_barrier_20260928/report.md) 给出：在明列的 P1–P4 下，

\[
\forall\kappa\in(0,0.142351]\quad
\exists a_0(\kappa)<\infty\quad
\forall a\in\mathbb R,\ a\ge a_0(\kappa)\quad
\exists Z\in\mathcal U_{12a+1}:\ \widehat E_1(Z)=\kappa a.
\]

因此当前这条路线的条件性基准为 **\(\kappa_*\ge0.142351\)**。它覆盖整个区间、全实数量词和精确 gap；不能因旧 unit 自身未证明 κ=1/10 而忽略这一上游更新。参数 0.142351 是一个已包含端点的条件性可行值，不是已经确定的最优值。

| 前提 | 必须保留的范围 |
| --- | --- |
| P1：canonical／spectral | 固定 canonical continued kernel 的对称性、全自旋一致算术估计、完整 modular completion 和 ordinary-measure 谱恒等式；MWK vacuum factorization、signed remainder、scalar-origin 可积性及阈值 −6 |
| P2：同一 shaped inverse／anchor | 固定 R11 的正 compression、ordinary-measure inverse、all-spin anchor、real observations、analytic-part bounds、normalization 与全部 exterior points 的估计；实际算子保持原设定 |
| P3：integer design | 固定 S4 的 quantitative unit-weight theorem、exact integer-mass endpoint 与 positive-inset／half-open nodes，适用于带 variation reserve 的 signed functional |
| P4：真实 tail repair | 固定 CG 的 rectangular band、scalar [2C,3C] anchor 和完整 short-cell bound；常数 373000，对全部实 C≥2 成立且含 direct anchor；与 initial shaped operator 分别使用各自估计 |

原报告提供有限参数与完整估计、延续论证；上游本地核查记录主算术 61/61、Fraction 係数检查、障碍常数 14/14，并另做完整性及常数核对。这些是上游已完成的检查，本次没有重跑研究程序。它们均不等于对 P1–P4 的全盘独立证明，也没有给出 numerical \(a_0(\kappa)\) 或 actual spectrum。

## 方法障碍与普适界

[超调和障碍证明](upstream/research/conjecture-d/kappa-theorem-progress-2026-09-28/packages/kappa_obstacle_barrier_20260928/obstacle_barrier.md) 限制的是指定的两条严格 harmonic-envelope 判据：

| 常数 | 逻辑地位 |
| --- | --- |
| \(K_{\rm env}(12.56656)=0.142351664446740\ldots\) | 固定 q 下该判据的上限 |
| \(K_{\rm env}(4\pi)=0.142355955194669\ldots\) | 所有 q≥4π 的同类判据共同上限；也覆盖有限非连通实补偿支撑 |
| \(K_{\rm HMR}=0.411209376108679\ldots\) | 保留已发表 HMR Virasoro functional theorem 后，对本题适用的普适必要界 |

前两个数不是 \(\kappa_*\) 的普适上界；没有证明每个可容许谱都必须满足该 harmonic-envelope 系统，也没有证明其共同上限可以由有限构造达到。因此不能写成 \(\kappa_*\ge K_{\rm env}(4\pi)\)，或宣称最优值已夹在 0.142351 与 0.142356 之间。

[上游评估第 5 节](upstream/research/conjecture-d/kappa-theorem-progress-2026-09-28/review.md#5-普遍必要界及其他本地研究) 还记录了一条 \(\Delta_1<0.11714c\) 的 repository 研究声称；其完整独立核查尚未完成。若全域 theorem 成立，将对应 \(\kappa_*\le0.40568\)。该声称不作为已确立的普适界，也不能因此把 HMR 数值称作所有研究声称中的最好上界。

## 论文与历史基线

[上游独立稿](upstream/paper/paper.tex) 的谱定义与 Gap families 定理，给出对每个固定充分小正 κ、所有充分大实 a 的精确 gap 族。其 [充分 \(\kappa_0\) 公式](upstream/paper/appendices/D-global-estimates.tex) 仍依赖解析常数，不能将取最小中的 1/100 单独当作区间端点。9 月 28 日研究成果没有改写论文定理。

[9 月 19 日记录](upstream/kappa-record.md) 与 [总结](upstream/kappa-summary.md) 中的黄金区间约 0.09017，是更早的条件性基准。向本题迁移还须核对全实数量词等接口；它不再代表当前上游的最好定量存在结果。固定 δ 的 part (ii) 和 smoothed BTZ entropy 结果也不改变本题的目标量词。

本地保存主问题原文、上游评估、最新完整研究包及全部 15 个原始 ZIP，另附其来源与校验记录；阅读索引见 [输入说明](README.md)。原稿按 Git 提交固定，已公开文献的 arXiv source 另行保存。所有材料均供复用结论和检查假设，不规定本轮继续采用其构造方法。
