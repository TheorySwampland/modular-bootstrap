# 输入说明

* [problem.md](problem.md)：谱类、最优参数和完整量词。
* [reference-assessment.md](reference-assessment.md)：上游已有结果、方法障碍与证据范围。
* [prior-assessment.md](prior-assessment.md)：旧 unit 的可复用结论及证明入口。
* [current-status.md](current-status.md)：相关文献的结果与适用范围。
* [arXiv 索引](arxiv/README.md)：论文源码、版本和校验记录。

## Reference

题面与上游成果固定在 [chimingchang/modular-bootstrap@cab0bd3](https://github.com/chimingchang/modular-bootstrap/tree/cab0bd30072d431e98c73019602580531cd4713a)。[文件清单](upstream/manifest.json) 记录原始路径、Git blob、SHA-256，以及与 `736593a` 的比较范围：主问题记录和 2026-09-28 进展目录内容相同。

| 原文 | 用途 |
| --- | --- |
| [谱定义与 Theorem 2.2](upstream/paper/sections/02-setup.tex)；[完整论文](upstream/paper/paper.tex) | 谱条件与存在性定理 |
| [κ 主问题记录](upstream/research/conjecture-d/kappa-theorem-goal-2026-09-26.md) | 第 1 节给出目标，第 5 节记录 9 月 28 日更新 |
| [进展索引](upstream/research/conjecture-d/kappa-theorem-progress-2026-09-28/README.md)；[上游核查](upstream/research/conjecture-d/kappa-theorem-progress-2026-09-28/review.md) | 结果来源与证据范围 |
| [构造报告](upstream/research/conjecture-d/kappa-theorem-progress-2026-09-28/packages/kappa_obstacle_barrier_20260928/report.md)；[proof map](upstream/research/conjecture-d/kappa-theorem-progress-2026-09-28/packages/kappa_obstacle_barrier_20260928/proof-map.md)；[障碍证明](upstream/research/conjecture-d/kappa-theorem-progress-2026-09-28/packages/kappa_obstacle_barrier_20260928/obstacle_barrier.md) | 当前条件性构造与方法上限的论证 |
| [原始包](upstream/research/conjecture-d/kappa-theorem-progress-2026-09-28/archives/)；[包清单](upstream/research/conjecture-d/kappa-theorem-progress-2026-09-28/archive-inventory.json) | 其余阶段与依赖材料 |

Markdown 阅读副本仅修订链接目标：已收录材料链接到本地，未收录材料链接到同一固定提交，后者需要 GitHub 仓库访问权限。[原始 Markdown 归档](upstream/original.tar.gz) 保留修订前的全部字节；清单中的 `original` 记录原件路径及校验值，`sha256` 和 `bytes` 记录本地阅读副本。

## Prior unit

旧研究直接使用同仓库 [modular-bootstrap-kappa-bound](../../modular-bootstrap-kappa-bound/)，不另存副本。该 unit 的最近变更提交为 `a8130c432b65cf1443a37768260c45b3c5257142`；本次核对的仓库版本为 `42e01cd7e1eac08bfd5422edbc92533d0ee07f73`。

* [结果总览](../../modular-bootstrap-kappa-bound/output/RESULT.md)：证明、计算与复核记录的入口。
* [旧输入说明](../../modular-bootstrap-kappa-bound/input/README.md)：原始材料与同仓库 Lean 依赖的来源。
* [Lean 来源说明](https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-2/input/source-map.md)：相关形式化输入的版本与构造差异。

题面以上游主问题为准；文献与旧研究结论保留各自假设和证据状态，历史运行安排不作为当前任务指令。
