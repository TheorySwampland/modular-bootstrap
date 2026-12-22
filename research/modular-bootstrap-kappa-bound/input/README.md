# 输入说明

本文件说明原始研究包、历史定量依赖和同仓库 lean-2 引用的来源、版本及使用边界。数学内容和阅读路径见 [research.md](research.md)；这些输入不依赖 reference 仓库继续存在于本机。

## 来源

原始研究包来自 [chimingchang/modular-bootstrap 的固定版本](https://github.com/chimingchang/modular-bootstrap/tree/767637797221ca96991928428677631e68b2ffaf)，提交 `767637797221ca96991928428677631e68b2ffaf`。2026-09-22 从本地 reference checkout 导入；2026-10-18 把上游的递归嵌套展平为同级轮次目录，并为此改写了少量回放路径，见 [布局说明](source-layout.md)。

| 本地位置 | 上游位置，相对于仓库根目录 | 内容 |
| --- | --- | --- |
| `source/round-01/` | `research/conjecture-d/kappa-upper-bound-2026-09-18/packages/kappa-analysis/` | 第 1 轮推导和证书 |
| `source/round-02/` | 同日期目录下 `packages/kappa_research/` | 第 2 轮 |
| `source/round-03/`、`source/round-04/` | 同日期目录下 `packages/kappa_round3/`、`packages/kappa_round4/` | 第 3–4 轮 |
| `source/round-05/` 至 `source/round-16/` | 同日期目录下 `packages/kappa_round17/` 内逐层嵌套的 `inputs/` | 第 5–16 轮，从第 17 轮的递归依赖中展平 |
| `source/round-17/` | 同日期目录下 `packages/kappa_round17/` | 第 17 轮 |
| `source/round-18/`、`source/round-19/` | `research/conjecture-d/kappa-upper-bound-2026-09-19/packages/kappa_round18/`、`packages/kappa_round19/` | 第 18–19 轮；重跑依赖与已有轮次相同，已去重 |
| `source/comparison/` | 同日期目录下 `packages/no_theta_half_open_kappa/` | 无 Θ／半开 cell 的移植论证 |
| `source/reference/` | 保留下面所述文件的上游相对路径 | κ 研究引用的早期定量输入 |

研究包保留分析、程序、证书和已有计算记录；内部依赖目录和三个嵌入 ZIP 的内容与展平后的轮次目录逐字节相同，已去重，见 [布局说明](source-layout.md)。未重复复制外层下载 ZIP、网页存档或整段对话；主要数学推导和程序已在本地展开。各轮正文中的历史上游路径由本说明和 [manifest.json](manifest.json)对应到当前本地位置。

`source/reference/` 包含 `research/conjecture-d/exact-levels/2026-09-14-first-three/parameters/frozen/` 的完整 12 文件集合，以及 `2026-09-15-parameter-selection/theory/auxiliary-bounds.md`。其中包括 central term、全空间逆、anchor、真空、完整修补、调度和整数选择的定量论证，以及早期参数证书。它们的历史适用范围保持原样。

主要入口是 [全空间逆](source/reference/research/conjecture-d/exact-levels/2026-09-14-first-three/parameters/frozen/global-inverse-constants.md)、[anchor](source/reference/research/conjecture-d/exact-levels/2026-09-14-first-three/parameters/frozen/global-anchor-constants.md)、[真空估计](source/reference/research/conjecture-d/exact-levels/2026-09-14-first-three/parameters/frozen/vacuum-global-constants.md)、[完整修补](source/reference/research/conjecture-d/exact-levels/2026-09-14-first-three/parameters/frozen/completion-global-constants.md)和 [辅助参数](source/reference/research/conjecture-d/exact-levels/2026-09-15-parameter-selection/theory/auxiliary-bounds.md)。

## 同仓库基础

以下材料直接引用 lean-2；采用 TeX 源码，不另外引入 PDF。需要离开本仓库分发时，应一起携带所用的这些依赖。原文的版本与构造差异详见 [lean-2 来源说明](https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-2/input/source-map.md)。

| 材料 | 本单元中的用途 |
| --- | --- |
| [原始题面 TeX](https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-2/input/source/statement/conjectures.tex)、[题面整理](https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-2/input/statement.md) | Conjecture D 和完整 pure torus 谱条件 |
| [公开定理源码](https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-2/output/ConjectureD/Counterexample.lean)、[谱定义](https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-2/output/ConjectureD/Contract.lean) | 已有反例存在性和精确定义 |
| [解析基础](https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-2/input/foundation.md)、[构造说明](https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-2/input/construction.md)、[marker 原文](https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-2/input/source/marker.md) | 已形式化路线的数学接口和完整构造 |
| [反例展开 TeX](https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-2/input/source/counterexample/expanded.tex) | κ 研究引用的 `notes/conjecture-d-counterexample/conjecture-d-counterexample.tex`；核、inverse、anchor、求积及全局极限 |
| [递归构造 TeX](https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-2/input/source/counterexample/recursive.tex)、[完整证明 TeX](https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-2/input/source/counterexample/proof-review.tex) | κ 研究中的原递归方案与共同解析基础 |
| [anchor-only 初始化](https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-2/input/source/repair/anchor-only-initialization.md)、[半开 cell](https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-2/input/source/repair/half-open-cells.md)、[正 cutoff](https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-2/input/source/repair/positive-cutoff-gaps.md) | 构造比较使用的输入 |
| [论文 TeX](https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-2/input/source/paper/paper.tex)、[setup](https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-2/input/source/paper/sections/02-setup.tex) | 论文采用的构造版本和符号；宏、章节及 bibliography 已在同目录保存 |

初始化时核对了这些归档 TeX 和 repair 输入与 reference 对应文件的字节一致性。共享输入的 SHA-256 记录于 manifest；lean-2 的正式输出直接按其当前源码和状态读取，可能继续演进，采用具体定理时记录所用提交。共同基础可直接复用；变换定义、保护区域或归一化时仍需核对适用假设。

## 使用与保留范围

19 轮报告中的新定量界、构造变体和程序结果是待使用的研究材料，其依赖范围由原文规定。数学论证、有限算术证书和历史自评分别承担各自的证据作用。

早期定量文档保留了若干原作者工作区中的历史名称，例如 `kernel-effectivity.md`、`central-b-independent-review.md` 和 `../../../conjectures/conjecture-d-review.tex`。前两个未在当前上游 checkout 中以独立同名文档提供；旧 review 的共同基础可从上表的完整证明 TeX 和 lean-2 进入，但不据此声称历史版本逐字相同。若研究依赖其中特定常数的未展开论证，应定位其来源或补足所需推导。历史路径与校验元数据均保留，避免把缺失原件误认为已复核的依赖。

本地导入检查覆盖文件与上游字节一致、内部嵌入 ZIP 可读及启动文档链接有效；展平后重跑了第 4–19 轮和构造比较的验证程序，第 1–3 轮未重跑，结果见布局说明；没有重新证明其分析前提。`manifest.json` 给出每个导入文件的上游路径、Git blob、字节数和 SHA-256，本地改写的文件另记 `local_sha256`，去重的副本记于 `deduplicated_files`；其中 `path` 相对于本目录，`shared_input_reference.repository_path` 相对于研究仓库根目录。

重跑输入程序前先检查其参数和写入行为；需要生成新结果时，在本单元的 `work/` 复制所需包或指定新的输出位置，保留原始输入便于比较。
