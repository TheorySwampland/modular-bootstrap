# Conjecture C 参考

参考版本为同仓库 [268931d](https://github.com/TheorySwampland/modular-bootstrap/tree/268931dafb10109788b2a025b25940d00fc0d1fc/research/modular-bootstrap-conjecture-c)，单元路径为 `research/modular-bootstrap-conjecture-c/`。本单元只读使用该研究记录，固定引用文件的摘要见[来源清单](source-manifest.json)。

## 承接范围

按本任务约定，C 单元中已经审核的结论可在其原有假设与适用范围内直接作为前提使用，无需重复审核。审核记录用于识别这些结论及其范围；历史上的条件性结果仍保留其条件，未确立的猜测不因位于同一单元而成为前提。

将既有结论用于 D 时，说明它与新增 pure 支持条件的适用关系。论坛材料中的基础复审请求不改变这一承接约定；本单元的新论证与新结论遵循 ENTRY 的独立复核要求。

## 阅读入口

* [研究索引](../../../research/modular-bootstrap-conjecture-c/README.md)：当前结论、方法及历史结果的范围。
* [反例结果](../../../research/modular-bootstrap-conjecture-c/output/counterexample.md)与[完整构造](../../../research/modular-bootstrap-conjecture-c/work/discrete-counterexample.md)：C 单元最后提交的结果及论证。
* [审核记录](../../../research/modular-bootstrap-conjecture-c/work/verification.md)：各阶段复核范围及最后的 `Unconditional discrete construction` 记录。
* [自旋种子与正则化](../../../research/modular-bootstrap-conjecture-c/work/spinning-seed-route.md)、[连续参考谱](../../../research/modular-bootstrap-conjecture-c/work/gapped-continuous-reference.md)、[低能带核](../../../research/modular-bootstrap-conjecture-c/work/low-band-kernel.md)、[整数谱修正](../../../research/modular-bootstrap-conjecture-c/work/global-integer-correction.md)和[截断响应](../../../research/modular-bootstrap-conjecture-c/work/cutoff-response.md)：可按研究需要查阅的基础接口与方法。
* [来源审查](../../../research/modular-bootstrap-conjecture-c/work/source-audit.md)：文献与相关声称的已记录适用范围。

这些相对链接指向同仓库的 C 单元；固定版本由上述提交及来源清单确定。若本地 C 单元后来更新，可从固定 Git 提交读取相应文件；使用后续结果时另行记录其版本。

## 与 D 的关系

C 构造保留的一对 primary 权重为 \((33a/50,7a/20)\) 及其左右交换，其中 \(a=(c-1)/12\)。其最小手征权重 \(7a/20<a/2\)，不满足 D 的 pure 条件。C 的完整反例因此不直接给出 D 的反例；其中已审核的基础引理和构造方法仍可按各自适用范围使用。
