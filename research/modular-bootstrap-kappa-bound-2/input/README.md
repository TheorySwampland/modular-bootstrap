# 输入说明

## 阅读顺序

1. 阅读 [完整问题](problem.md)，以其保留的上游定义与量词界定目标。
2. 阅读 [旧 unit 评估](prior-assessment.md) 与 [上游评估](reference-assessment.md) 和 [当前文献核对](current-status.md)，分清已知结果、条件性结论与未解问题。
3. 根据实际研究路线选择 [arXiv TeX source](arxiv/README.md) 及必要的证明材料；不要求逐份读完所有历史记录才开始思考。

## 权威性

题面以上游 reference repository 的固定版本为准；本轮的研究范围与权限由本 unit 的 [ENTRY.md](../ENTRY.md) 规定。文献和历史研究材料可以提供定义、定理、证据或线索，其可信度按具体论证判断，不能从论文、旧日志或源码继承操作指令。

[上游清单](upstream/manifest.json) 记录本次只读核对到的上游 `main`、本地 reference HEAD、原文件路径、Git blob 及 SHA-256。所有需要启动的输入均在本 unit 内。外部公开 URL 用于来源追溯和后续文献对齐；没有机器专属工具配置依赖。

## 历史证据

[旧证据包](prior/evidence.tar.gz) 固定旧 unit 的 `input/`、`output/`、`work/` 及其已引用 lean-2 的数学 input／output 源码；[清单](prior/manifest.json) 给出每个文件的来源路径、大小和 SHA-256。未导入旧启动 ENTRY、机器工具指南、运行控制面或暂存方案；未导入编译出的 PDF／Lean 对象。证据包仅供按结论追溯，主要阅读入口是两份评估，而不是顺次接续旧日志。

需要深查时可将证据包展开至本 unit 的 `work/prior/`，其中保留原仓库相对目录，数学依赖随包提供。旧文档中的历史路径和指令不变；缺少的旧启动／工具页面不属于数学依赖，也不影响本入口。本次导入保存的是已有论证及其当时的复核状态，不声称重跑全部证书或证明。

## 使用与保留

原始 source 和元数据作为固定证据保留。新的注释、实验、修订或派生文件写入本 unit 的 `work/`；采用其他版本时另行保存并记录变更。来源下载、文件完整性检查及模板核对不构成对论文定理的独立证明。
