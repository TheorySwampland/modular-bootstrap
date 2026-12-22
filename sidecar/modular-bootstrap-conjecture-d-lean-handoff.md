请从现有的 Conjecture D 形式化工程出发，设计并建立一个新的研究单元。复用有价值的成果，同时改进旧工程的文件组织和工作方式，让 new codex session 能够接着工作。

* 旧研究单元：[modular-bootstrap-conjecture-d-lean](/Users/Reiko/Project/Research/Lean/modular-bootstrap--lean/research/modular-bootstrap-conjecture-d-lean/)。
* 新研究单元：`/Users/Reiko/Project/Research/Lean/modular-bootstrap--lean/research/modular-bootstrap-conjecture-d-lean-2/`。

你的任务只做工程整理，不继续数学证明，不运行 Lean 构建，不启动子智能体，不提交 Git 改动。

旧单元的主要失败之处：

* **过早铺开底层实现。** 特殊函数和积分变换已经展开成大量 Lean 代码，最终反例仍未完成。这类费工的实现应在主证明所需的结论和条件明确后再决定，已有成果可以复用。
    * 例如：**把计算公理的选择提前排除了。** [验证政策](/Users/Reiko/Project/Research/Lean/modular-bootstrap--lean/research/modular-bootstrap-conjecture-d-lean/work/verification-policy.md) 只允许三个标准公理，与 Owner 允许用 CAS 计算结果作为明示公理的要求不符，限制了本来可以采用的实现方式。
* **过度验证**
    * 例如：**验证本身变成了开发项目。** [audit.lean](/Users/Reiko/Project/Research/Lean/modular-bootstrap--lean/research/modular-bootstrap-conjecture-d-lean/script/audit.lean) 全量导出声明和证明项，又围绕这些输出开发解析器和[配套测试](/Users/Reiko/Project/Research/Lean/modular-bootstrap--lean/research/modular-bootstrap-conjecture-d-lean/script/test_verify_line_parser.py)。工作从检查实际命题与证明，扩张到了维护一套验证工具。
    * 新的 unit 应该减弱验证的趋势，增强 build 的趋势。
* **指令更新靠追加补丁，没有保持一致。** [README.md](/Users/Reiko/Project/Research/Lean/modular-bootstrap--lean/research/modular-bootstrap-conjecture-d-lean/README.md) 仍推荐全量验证，后来的政策却要求缩减验证。接手会话必须从多份文件中辨认哪些要求仍然有效。
* **未完成源码与缓存混放。** 例如 [CosRootHalfLaplaceScratch.lean](/Users/Reiko/Project/Research/Lean/modular-bootstrap--lean/research/modular-bootstrap-conjecture-d-lean/.lake/cosroot-half-laplace-next/source/CosRootHalfLaplaceScratch.lean) 放在 `.lake` 中。可继续使用的工作与可删除的输出没有分开，交接和清理都容易遗漏或误删源码。
* **可重新生成的输出不断积累。** [verify.py](/Users/Reiko/Project/Research/Lean/modular-bootstrap--lean/research/modular-bootstrap-conjecture-d-lean/script/verify.py) 将旧构建整体移入新备份，再重新构建；这些备份与巨型报告长期保留，使磁盘占用随批次增长。
* **参考输入没有完整归档。** [source-map.md](/Users/Reiko/Project/Research/Lean/modular-bootstrap--lean/research/modular-bootstrap-conjecture-d-lean/input/source-map.md) 记录了外部 TeX 和其他研究单元的位置，但旧单元内没有所用 TeX 的本地副本。仅靠单元里的文件，无法取得全部参考原文。

## 第一阶段：设计并建立新研究单元

本阶段保留旧单元原状。先阅读实际代码和相关指令，包括 [ENTRY.md](/Users/Reiko/Project/Research/Lean/modular-bootstrap--lean/research/modular-bootstrap-conjecture-d-lean/ENTRY.md)、[README.md](/Users/Reiko/Project/Research/Lean/modular-bootstrap--lean/research/modular-bootstrap-conjecture-d-lean/README.md) 中列出的验收与形式化指导，以及后来的补充政策，结合实际工作方式判断哪些值得保留。新单元应在入口和必要的指导文件中直接说明有效做法。

结构以实际需要为准，给正式源码、参考输入和未完成工作安排清楚的层次。必须有持久化暂存区，保存 Lean 草稿、辅助程序和必要数据，笔记只负责说明它们的状态。尚不能构建的草稿也保存在这里，与正式项目分开。

新单元的项目内容应当自包含。把继续工作所需的文件保存在其中，包括本地模块、数据和修改过的第三方源码，使新工程能够脱离其他研究单元及临时目录使用。工具链和外部库保留版本与恢复方式，大型依赖仍通过 Lake overrides 共享。参考输入保存所采用版本的原文，尤其是 TeX 及其必要的宏、子文件、参考文献和图片，并注明来源。

还需要查看 [Modular Bootstrap 参考仓库](/Users/Reiko/Project/Research/TopicRef/modular-bootstrap--research--chimingchang/)，考虑上游的新材料。2026-09-22 已核对本地、origin（`CAMELLYA8000/modular-bootstrap--research--chimingchang`）和 upstream（`chimingchang/modular-bootstrap`）的 main 均为 `7676377`。相对旧参考版本 `0965595`，题面和反例的 TeX 未变，新内容主要在 [paper/paper.tex](/Users/Reiko/Project/Research/TopicRef/modular-bootstrap--research--chimingchang/paper/paper.tex) 的定义、局部修补和递归构造章节；论文仍是草稿，部分证明附录尚未完成。接手时核对最新变化，再决定采用哪些来源并在新单元内归档。

指导文件要把目标和工作理由讲清楚，让后续会话知道如何推进。最终希望得到的是一份架构清楚的 Lean 项目，形式化 Conjecture D 的反例。Owner 核对实际命题及必要定义的数学含义，证明交给 Lean 检查。旧工程尚未完成反例，迁移时应保留真实的进度和未完成工作。

在后续证明中，先明确主要论证需要什么结论、适用条件是什么，再投入费工的底层计算。旧工程中 [BesselMellinTransform.lean](/Users/Reiko/Project/Research/Lean/modular-bootstrap--lean/research/modular-bootstrap-conjecture-d-lean/ConjectureD/Analytic/BesselMellinTransform.lean) 和 [PoincareFourierBesselTransform.lean](/Users/Reiko/Project/Research/Lean/modular-bootstrap--lean/research/modular-bootstrap-conjecture-d-lean/ConjectureD/Analytic/PoincareFourierBesselTransform.lean) 涉及的特殊函数与积分变换，是这类工作的例子。已有证明可以复用，类似的新实现则应延后，等实际需要清楚后再选择 Lean 或计算机代数系统（CAS，例如 Wolfram）。这些例子用于说明投入顺序，不要求替换现有代码。Owner 允许将 CAS 的计算结果作为明示公理，记录结论、适用条件和计算来源；Lean 保证基于这些公理的推导，公理本身不由 Lean 证明。

后续验证用于确认改动通过 Lean，以及实际命题和假设符合目标。平时检查受影响部分，最终交付前确认项目通过 Lean，并给出可读的命题、必要定义和公理依赖。Lean 已经检查证明项，反复全量展开内部表达式、保存巨型输出，以及为这些输出另做验证和测试，会把精力转向维护验证工具。指导文件应说明检查的用途和范围：相关检查通过、具体问题解决后，就回到证明工作；有新的改动或问题时再检查。

完成初稿后，重新对照本说明检查实际内容，修正遗漏、冲突和多余设计。交付包含必要代码和材料的新单元，并结合具体文件简述新旧结构、主要指令的差别和改进理由。有待取舍的地方给出少量候选及理由。随后交给 Owner 验收，根据反馈继续修订；验收通过后再开始第二阶段。

## 第二阶段：验收后清理旧研究单元

清理旧单元中无需持久保存的构建缓存、备份、重复报告和临时日志，保留旧单元本身及有用的源码、输入、草稿和必要记录。

先按实际目录测量占用，用具体路径、用途和大小说明保留与清理的内容，以及预计剩余多少。旧单元的 [.lake/](/Users/Reiko/Project/Research/Lean/modular-bootstrap--lean/research/modular-bootstrap-conjecture-d-lean/.lake/) 混放了构建备份和未完成的 Lean 源码，需要先辨认并保全有用文件，再清理可丢弃的输出。完成后报告实际剩余占用。`.git` 和 Git 历史暂不处理。
