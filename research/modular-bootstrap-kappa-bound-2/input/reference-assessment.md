# 上游评估

核对日期：2026-09-29。通过只读 `git ls-remote` 核对 `chimingchang/modular-bootstrap` 的 `main` 为 `cab0bd30072d431e98c73019602580531cd4713a`；本地 reference 为 `3e55366ad284ea9f875b66a767e81afe18c5ece6`，已包含该上游提交。针对 paper 与 research 的差异核对未发现额外内容差别。[导入清单](upstream/manifest.json) 固定原始路径、Git blob 与 SHA-256。

## 当前最好结果

* 上游独立稿 `paper/v1/` 日期为 2026-09-28。已导入 [完整 TeX 入口](upstream/paper/paper.tex)、preamble、全部章节、附录和 bibliography，依赖在此副本内闭合。它与 continuing paper 的核心 gap 命题一致。
* [谱定义及 Gap families 定理](upstream/paper/sections/02-setup.tex) 给出：存在 \(\kappa_0>0\)，每个固定 \(0<\kappa<\kappa_0\)，对所有充分大实 \(a\) 有 \(Z_{a,\kappa}\in\mathcal U_c\) 且 \(\Delta_1=(1+\kappa)a\)。这是“每个充分大实中心荷”的强量词。
* [全局估计附录](upstream/paper/appendices/D-global-estimates.tex) 的 `eq:global-kappa-choice` 给出依赖解析常数的正的充分 \(\kappa_0\) 公式，包含 \(1/100\) 等取最小项。不能将其中 \(1/100\) 单独宣称为可行区间端点；尚无最优值或数值起始尺度。
* 同一定理还给出每个固定 \(\delta\ge0\) 的精确 \(\Delta_1=a+\delta\) 族。这保留有价值的谱存在性，但归一化 excess 趋零，不能扩大固定正 κ 下界。
* [上游 κ 研究记录](upstream/kappa-record.md) 与 [总结](upstream/kappa-summary.md) 的最好定量报告仍为带解析前提的黄金区间。该记录明确说明它没有把论文的符号式小 κ 定理变成数值定理；两条构造的谱也可能不同。

## 可信度与范围

上游论文与 [assembled proof review](upstream/proof-review.md) 提供可检查的解析证明链；审阅记录不等于本次重新验证全部分析。已核对 theorem、关键参数次序、足够小 κ 的条件，以及主文和独立稿的差异。没有将未执行的有限谱原子表或有效参数阈值当作完成结果。

固定 δ 下的 smoothed BTZ entropy 结论是额外成果；它不决定全谱类最优 κ，也不应自动添加为本题的硬约束。主命题不包含 OPE 或 higher-genus 数据，故不能把纯 torus 谱存在性升级为完整 CFT 存在性。

原稿以固定 Git 提交作为来源，不另赋 arXiv 编号；其 Git TeX source 与已公开主要参考文献的 arXiv source 分别保存。旧 unit 和上游的结论均可按原范围复用，二者不存在可直接合并成“黄金区间对每个充分大实 c 无条件成立”的依据。
