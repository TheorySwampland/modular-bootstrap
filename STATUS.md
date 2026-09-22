# Research Status

本文件综合仓库证据与人类评价。

未经人类授权，禁止修改此文档 `STATUS.md`。

字段如下，尚未评价的字段可以省略：

* `Program`: 各研究单元之间的研究阶段关系。
* `Status`: 生命周期状态。
* `Quality`: 人类给出的质量评价，取值范围为 1–10。
* `Human alignment`: 人类审核或对齐状态。

## Research Unit

### modular-bootstrap-conjecture-c

* `Program`: Modular Bootstrap 的 conjecture C 研究。
* `Status`: 已完成（2026-09-13 完成；2026-09-19 Owner 确认）。已交付离散正整数 torus 谱反例，成果提交 `268931dafb10109788b2a025b25940d00fc0d1fc`。见[研究记录](research/modular-bootstrap-conjecture-c/README.md)。

### modular-bootstrap-conjecture-d

* `Program`: Modular Bootstrap 的 conjecture D 研究。
* `Status`: 已由 Astra Pro 完成（2026-09-19 Owner 确认）；本仓库的重复初始化单元未启动，现已[归档](archive/modular-bootstrap-conjecture-d/README.md)，不再待启动。

### modular-bootstrap-conjecture-d-lean

* `Program`: Conjecture D 反例的首轮 Lean 形式化，后由新单元接续。
* `Status`: 已完成，待清理（2026-09-22 Owner 确认）。最终批次 `bd33d69` 留下 90,171 行项目 Lean；增量构建与定向审计通过，完整反例已由新单元接续完成。见[研究入口](research/modular-bootstrap-conjecture-d-lean/README.md)。

### modular-bootstrap-conjecture-d-lean-2

* `Program`: 接续旧单元，完成实际反例族与 Conjecture D 否定的形式化。
* `Status`: 已完成（2026-09-22，goal 为 complete；单元最新提交 `11f69ee`）。三个公开定理均已闭合，仅依赖 `propext`、`Classical.choice`、`Quot.sound`。隔离源码全量重建通过（5611 jobs），独立复核记录的 `leanchecker --fresh ConjectureD` 完整重放亦通过。见[验证记录](research/modular-bootstrap-conjecture-d-lean-2/work/STATE.md)、[人工核验指南](research/modular-bootstrap-conjecture-d-lean-2/output/HUMAN-REVIEW.md)及[复核报告](sidecar/modular-bootstrap-conjecture-d-lean-2-review.md)。

### modular-bootstrap-conjecture-d-lean-3

* `Program`: 接续 lean-2，完成 Theorem 2.2 两类 gap 谱族及 Proposition 2.3 平滑 BTZ 熵的形式化。
* `Status`: 已完成（2026-09-23；单元最新提交 `c8cc5e4`），独立复核通过。固定 cutoff 下的实际非空谱族及指定 BTZ 系数的全阶一致熵展开已闭合，最终定理仅依赖 `propext`、`Classical.choice`、`Quot.sound`。两库默认增量构建通过（5866 jobs），六个闭包外辅助模块已补查，三个审计入口与 `BTZEntropy` 空环境内核重放通过；原有 `ConjectureD` 的源码和受检产物未变，既有空环境重放证据继续适用。本轮未做洁净全量重建。见[研究状态](research/modular-bootstrap-conjecture-d-lean-3/work/STATE.md)、[Gap 核验指南](research/modular-bootstrap-conjecture-d-lean-3/output/HUMAN-REVIEW.md)、[熵核验指南](research/modular-bootstrap-conjecture-d-lean-3/output/ENTROPY-REVIEW.md)及[复核报告](sidecar/modular-bootstrap-conjecture-d-lean-3-review.md)。

### modular-bootstrap-kappa-bound

* `Program`: 基于已完成的反例族，研究固定 κ 的可达范围与最优上界；不开展 Lean 形式化。
* `Status`: 进行中（2026-09-22 23:27 核验，goal 为 active）。已得到完整／偶对称／Schur 逆的精确指数率、全 S/T 相对修补对偶、增长阶物理矩匹配与壳层障碍等阶段成果；最优 κ 与端点可达性仍未解决。包含 shaped 构造且接受其定量分析前提时，现有区间为 `(5√5−11)/2 ≤ κ* ≤ 0.411209376108679245…`；下端是上确界下界，不表示端点已实现。不引入该构造前提时，Lean 成果仍给出某个固定 `M > 100` 的正下界 `1/M`。见[结果报告](research/modular-bootstrap-kappa-bound/output/RESULT.md)及[研究状态](research/modular-bootstrap-kappa-bound/work/STATUS.md)。

## Documentation

* Conjecture D 英文数学说明已交付源码、PDF／网页构建入口及 Lean 对应导航，最新相关提交 `dd2bad2`；中文版本在工作区继续制作。见[阅读与构建入口](doc/modular-bootstrap-conjecture-d/README.md)。文档交付与数学形式化完成状态分别记录。
