# Modular Bootstrap 的 κ 上界

本单元研究 Conjecture D 反例构造所能达到的 κ 范围及其上确界，以已有反例的成立为起点，允许改进构造并寻找上界机制。

唯一任务入口是 [ENTRY.md](ENTRY.md)。研究对象、量词和结论的适用范围见 [input/statement.md](input/statement.md)；已有研究和阅读建议见 [input/research.md](input/research.md)；输入来源与同仓库依赖见 [input/README.md](input/README.md)。[MATH-TOOL.md](MATH-TOOL.md) 提供可选的本机工具建议。

## 启动

在本仓库启动新的研究任务，使用：

```text
Start the exploration task for research unit `research/modular-bootstrap-kappa-bound/`. Read the unit's root entry document `ENTRY.md` in full. Proceed and commit in natural batches. When committing, account for any concurrent tasks.
```

## 目录

* `input/`：题目界定、既有研究的导读、固定来源和必要程序。共同解析基础与形式化成果直接引用同仓库的 lean-2。
* `work/`：由研究任务按需要创建，用于推导、计算、路线判断及可接续的状态记录。
* `output/`：由研究任务按需要创建，用于最终数学结果及必要的可复现计算。

本次初始化只准备研究入口和输入；新的上界、可行值及其证明由后续研究给出。目录结构可按实际需要调整。
