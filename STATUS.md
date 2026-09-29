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

* `Program`: 形式化两类实参数 gap 谱族和平滑 BTZ 熵，分别对应参考论文 Theorem 2.2 与 Proposition 2.3。
* `Status`: 已完成。对应 upstream `9116027bf2876591a0283459e8a1dd0d26270f43`，覆盖所有充分大的实数 `a` 与中心荷 `c = 12a + 1`；公开终点为 `GapFamily.gap_families` 和 `BTZEntropy.smoothBTZEntropy_fixedGap`，同时提供固定 cutoff 的一致强结论。2026-09-29，Lean `v4.35.0-rc3` 下正式与补充工程构建通过，54 次公理检查与 `lake check` 通过；两个公开目标通过 Comparator 比较及 NanoDa 检查。最终定理仅依赖 `propext`、`Classical.choice`、`Quot.sound`，无 `sorry` 或额外 CAS 公理。见[研究状态](research/modular-bootstrap-conjecture-d-lean-3/work/STATE.md)、[gap 谱族核验说明](research/modular-bootstrap-conjecture-d-lean-3/output/doc/human-review-gap-family.md)、[BTZ 熵核验说明](research/modular-bootstrap-conjecture-d-lean-3/output/doc/human-review-btz-entropy.md)及[核验记录](sidecar/modular-bootstrap-conjecture-d-lean-3-review.md)。

### modular-bootstrap-kappa-bound

* `Program`: 基于已完成的反例族，研究固定 κ 的可达范围与最优上界；不开展 Lean 形式化。
* `Status`: 进行中（2026-09-22 23:27 核验，goal 为 active）。已得到完整／偶对称／Schur 逆的精确指数率、全 S/T 相对修补对偶、增长阶物理矩匹配与壳层障碍等阶段成果；最优 κ 与端点可达性仍未解决。包含 shaped 构造且接受其定量分析前提时，现有区间为 `(5√5−11)/2 ≤ κ* ≤ 0.411209376108679245…`；下端是上确界下界，不表示端点已实现。不引入该构造前提时，Lean 成果仍给出某个固定 `M > 100` 的正下界 `1/M`。见[结果报告](research/modular-bootstrap-kappa-bound/output/RESULT.md)及[研究状态](research/modular-bootstrap-kappa-bound/work/STATUS.md)。

## Documentation

* Conjecture D 英文数学说明已交付源码、PDF／网页构建入口及 Lean 对应导航，最新相关提交 `dd2bad2`；中文版本在工作区继续制作。见[阅读与构建入口](doc/modular-bootstrap-conjecture-d/README.md)。文档交付与数学形式化完成状态分别记录。
