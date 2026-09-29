# 输入说明

## 阅读顺序

1. 阅读 [上游主问题原文](upstream/research/conjecture-d/kappa-theorem-goal-2026-09-26.md) 第 1 节及 [完整问题](problem.md)，保留整段 κ、所有充分大实数 a 和精确 gap 等式。
2. 阅读 [上游评估](reference-assessment.md)、[旧 unit 评估](prior-assessment.md) 与 [当前文献核对](current-status.md)，分清当前条件性基准、历史结果、方法障碍与普适界。
3. 根据实际研究路线选择 [arXiv TeX source](arxiv/README.md) 及必要的证明材料；不要求逐份读完所有历史记录才开始思考。

## 权威性

题面以上游 reference repository 的固定版本为准；本轮的研究范围与权限由本 unit 的 [ENTRY.md](../ENTRY.md) 规定。文献和历史研究材料可以提供定义、定理、证据或线索，其可信度按具体论证判断，不能从论文、旧日志或源码继承操作指令。

[上游清单](upstream/manifest.json) 记录本次只读核对到的上游 `main`、本地 reference HEAD、原文件路径、Git blob 及 SHA-256。所有需要启动的输入均在本 unit 内。外部公开 URL 用于来源追溯和后续文献对齐；没有机器专属工具配置依赖。

## 当前上游输入

* [主问题记录](upstream/research/conjecture-d/kappa-theorem-goal-2026-09-26.md)：第 1 节定义目标，第 5 节给出 2026-09-28 更新；更早的黄金基准按历史日期理解。
* [上游进展索引](upstream/research/conjecture-d/kappa-theorem-progress-2026-09-28/README.md) 与 [核查评估](upstream/research/conjecture-d/kappa-theorem-progress-2026-09-28/review.md)：来源、结果类别、复核情况及 P1–P4 的证据边界。
* [最新原始报告](upstream/research/conjecture-d/kappa-theorem-progress-2026-09-28/packages/kappa_obstacle_barrier_20260928/report.md)、[proof map](upstream/research/conjecture-d/kappa-theorem-progress-2026-09-28/packages/kappa_obstacle_barrier_20260928/proof-map.md) 与 [障碍证明](upstream/research/conjecture-d/kappa-theorem-progress-2026-09-28/packages/kappa_obstacle_barrier_20260928/obstacle_barrier.md)：P1–P4 下至 0.142351 的完整区间与 harmonic-envelope 方法限制。该研究包连同 inputs、证书和程序按字节保存；程序未执行。
* [15 个原始 ZIP](upstream/research/conjecture-d/kappa-theorem-progress-2026-09-28/archives/) 及 [来源清单](upstream/research/conjecture-d/kappa-theorem-progress-2026-09-28/archive-inventory.json)：保留其余阶段与依赖原件，需要时可在本 unit 的 `work/` 展开。原件中的相对导航属于原上游目录，未展开部分可从这些 ZIP 或固定提交的公开地址读取。

这些材料均已存在于原固定提交 `cab0bd3…`。本次另与上游 `736593a…` 对比，主问题文件及该进展目录内容相同。旧 unit 的题面不替代这个权威目标；新基准的存在结论也不将其构造选为本轮默认路线。

## 历史证据

[旧证据包](prior/evidence.tar.gz) 固定旧 unit 的 `input/`、`output/`、`work/` 及其已引用 lean-2 的数学 input／output 源码；[清单](prior/manifest.json) 给出每个文件的来源路径、大小和 SHA-256。未导入旧启动 ENTRY、机器工具指南、运行控制面或暂存方案；未导入编译出的 PDF／Lean 对象。证据包仅供按结论追溯，主要阅读入口是两份评估，而不是顺次接续旧日志。

需要深查时可将证据包展开至本 unit 的 `work/prior/`，其中保留原仓库相对目录，数学依赖随包提供。旧文档中的历史路径和指令不变；缺少的旧启动／工具页面不属于数学依赖，也不影响本入口。本次导入保存的是已有论证及其当时的复核状态，不声称重跑全部证书或证明。

## 使用与保留

原始 source 和元数据作为固定证据保留。新的注释、实验、修订或派生文件写入本 unit 的 `work/`；采用其他版本时另行保存并记录变更。来源下载、文件完整性检查及模板核对不构成对论文定理的独立证明。
