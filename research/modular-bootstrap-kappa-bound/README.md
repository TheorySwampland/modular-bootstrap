# Modular Bootstrap 的 κ 上界

本单元的文档导航如下。

2026-09-22 的阶段结果见 [结果报告](output/RESULT.md)。在列明的 canonical 分析前提下，新证明给出完整／偶对称逆与 spinning Schur 逆的精确指数率 8π、统一多项式外部范数修补的必要系数 q ≥ 4π，以及实际删隙源逆能量的精确指数率。真正最优 κ 和端点可达性仍未确定；研究正在继续处理空间相对误差，状态见 [工作记录](work/STATUS.md)。

| 文档 | 职责 |
| --- | --- |
| [ENTRY.md](ENTRY.md) | 唯一研究入口：任务目标、交付、权限和工作方式 |
| [input/statement.md](input/statement.md) | 数学问题：定义、谱条件、量词和优化范围 |
| [input/research.md](input/research.md) | 已有数学结果、待解瓶颈和原始推导索引 |
| [input/README.md](input/README.md) | 输入来源、版本、依赖和可信度说明 |
| [MATH-TOOL.md](MATH-TOOL.md) | 本机数学工具的入口与使用建议 |
| [output/RESULT.md](output/RESULT.md) | 已复核的结果、定义、量词、依赖及未解缺口 |
| [output/inverse-rate.md](output/inverse-rate.md) | 新的 Bessel window 证明：sharp inverse、统一修补与实际源成本 |
| [output/rate.md](output/rate.md) | 全自旋源率、黄金比例充分模型、端点证书障碍及固定阶 thermal 限制 |
| [output/universal-bound.md](output/universal-bound.md) | HMR 普适谱上界的适用性与严格常数区间 |
| [work/STATUS.md](work/STATUS.md) | 持久状态、复核及后续研究入口 |

任务登记、启动提示词和运行记录由 [research-task 控制平面](https://github.com/ACACIA0047/research-task/blob/main/log/modular-bootstrap-kappa-bound.md)管理。

## 目录

* `input/`：题目界定、既有研究的导读、固定来源和必要程序。共同解析基础与形式化成果直接引用同仓库的 lean-2。
* `work/`：推导、路线判断、独立复核、历史算术重跑及可接续的状态记录。
* `output/`：本次探索的数学结果、必要的可复现计算源码和结果；入口为 `RESULT.md`。

目录结构可按实际需要调整。
