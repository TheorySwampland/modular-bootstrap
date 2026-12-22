# Conjecture D 反例 Lean 项目复核报告

复核者：Lacia。日期：2026-09-22，Asia/Shanghai。受审项目：`research/modular-bootstrap-conjecture-d-lean-2/output/`。以 Owner 确认稳定的当前 unit 为 baseline；记录时该 unit 的 Git 工作树干净。判定依据是归档原题、实际 Lean 源码及机器核验结果。

## 结论

本轮重新复核未发现主命题语义偏离、隐藏的反例存在前提、证明占位或额外公理。三个公开结论确实给出满足原题条件的纯环面谱反例，并否定 Conjecture D 的一致渐近上界。当前证明源码与已完成全量构建的副本一致；本轮公理审计和展开主陈述检查通过。

`leanchecker --fresh ConjectureD` 的完整环境重放也已通过，退出码为 0。综合上述证据，本轮 baseline 复核通过，未发现需要修复或阻止接受原题反例结论的问题。

| 核查项 | 结果 |
| --- | --- |
| 原题与公开定义、量词对应 | 通过 |
| 实际构造、前提解除、非空及 gap 达到 | 通过关键构造链复核 |
| 正整数重数、收敛及同一配分函数的完整模不变性 | 通过关键桥接复核 |
| 证明占位、额外公理及绕过检查的代码 | 本地全部源码扫描未发现 |
| 全量源码构建 | 已核对成功日志及对应源码、依赖产物 |
| 三个公开结论的公理审计 | 本轮运行通过，仅三个标准公理 |
| 主定理展开为逐项谱条件 | 本轮运行通过 |
| `leanchecker --fresh` 完整环境重放 | 本轮运行通过，退出码 0 |

## 实际证明的命题

[Counterexample.lean][counterexample] 第 11、15、29 行给出三个无外部数学前提的公开定理：

* `ConjectureD.markerFamilyExists`：存在固定自然数 $M>100$ 和 $n_0$，对每个 $n\ge n_0$，存在纯环面谱 $\mathcal S_n$，其单侧中心荷和精确最小非真空总维数为

    $$
    c_n=12Mn+1,\qquad \Delta_1(\mathcal S_n)=(M+1)n.
    $$

* `ConjectureD.counterexample_above_every_charge`：存在一个固定的 $\varepsilon>0$，对每个实数门槛 $C$，都有 $c\ge C$ 及可容许纯谱满足

    $$
    \Delta_1(\mathcal S)>\left(\frac1{12}+\varepsilon\right)c.
    $$

* `ConjectureD.not_uniformConjectureD`：否定原题明列的一致上界表述 `UniformConjectureD`。

中心荷 $c$ 指左右各自的中心荷，左右之和为 $2c$。谱类是原题规定的环面谱数据，不要求实现它的完整 CFT、OPE 或高亏格数据。这是经典存在性结果，没有给出具体数值的 $M,n_0$ 或完整谱表。

## 原题对应

直接对照 [归档原题][statement] 的 `def:torus`、`def:pure`、`conj:D` 与 [Contract.lean][contract]，核查结果如下。行号对应本轮受审源码。

| 原题内容 | Lean 中的实际表达与证据 |
| --- | --- |
| 中心荷和能量平移 | 原题第 73、84 行；Contract 第 23 行为 $(c-1)/12$，没有把单侧中心荷与总中心荷混淆。 |
| 指定 character、实际 eta 与唯一真空 | 原题第 277、289 行；Contract 第 40—55 行使用复指数与 `ModularForm.eta`，真空项系数固定为 1，保留 $(1-q)$，非真空左右权重严格为正。 |
| 不同权重对、正整数重数、局部有限 | Contract 第 35—37、60—63 行：支持是权重对集合，重数为自然数且在支持上为正，每个有限维数界以下只有有限个权重对。 |
| 全温度热收敛及全上半平面模不变性 | Contract 第 64—70 行：对每个正温度要求 `Summable`，对每个 `τ : ℍ` 要求同一字符配分函数的 S/T 不变性。 |
| pure 条件及边界 | 原题第 439、446 行；Contract 第 73—75 行为 $h,\bar h\ge(c-1)/24$，保留等号。第 95 行证明它与 $E\ge|J|$ 等价。 |
| gap 是实际最小总维数 | Contract 第 78—80 行的 `HasGap` 同时要求下界和达到点；第 119 行证明 `firstDimension` 等于这个值。 |
| 渐近一致量词 | 原题第 490 行与 Contract 第 86—89 行均为 $\forall\varepsilon>0,\exists C>1,\forall c\ge C,\forall\mathcal S$。反例具有固定正裕量和无界中心荷，足以否定它。 |

[Arithmetic.lean][arithmetic] 第 25、40—68 行取 $\varepsilon=1/(24M)$，以精确代数证明

$$
(M+1)n-\left(\frac1{12}+\frac1{24M}\right)(12Mn+1)
=\frac38+\frac{n-1}{2}+\frac{M-1}{24M}>0
$$

并证明可以达到任意中心荷门槛。$M$ 在选择 $n$ 之前固定，故裕量不会随 $n$ 消失。

## 构造与假设

复核没有停留在“如果反例家族存在，则猜想错误”的归约，而是追到提供实际见证的端点。

* [CanonicalTailParameterChoice][parameter] 第 28—76 行证明共同参数存在，依次选择 $R,s,n_0$，为每个后续尺度提供实际初始单元。[CanonicalCounterexample][canonical] 第 80—96 行据此固定 $M=Rs^2$，取得单元、预算和阈值，构造永久谱并解除端点的全部前提。
* [PermanentSpectrumData][permanent-data] 第 14—27 行只存储节点及其几何界，没有把模不变性或目标谱存在作为字段。第 34—44 行给出真实 marker；第 86 行用它证明 gap 达到，排除了空谱或下确界默认值造成的假阳性。
* [CanonicalTailRecurrenceFrontier][frontier] 第 24—37、52—71 行证明实际到达的待处理槽有效且前沿推进。因此实现中的“无效槽不发射节点”分支没有替代必须完成的构造。
* [Regrouping][regrouping] 第 32—53 行先证明坐标纤维有限且非空，再以其基数给出正整数重数；第 98—143 行在有收敛证明的前提下保持重组前后的总和。重复节点没有被无重数地丢弃。

## 收敛与同一谱

[Character][character] 第 53—66 行从热收敛推出字符级数的绝对收敛；第 82、98、114 行把它与正确的真空、非真空分子及实际 eta 分母连接。公共定义中的无穷和有收敛证明支撑。

永久谱使用实际初始列表和递归发射列表。[CanonicalPermanentSpectrumState][permanent-state] 第 30 行证明永久原子前缀精确等于 marker 加实际状态的节点列表；[CanonicalTailThermal][thermal] 第 68—105 行证明这些发射列表的热可和性，再由 [PermanentSpectrumData][permanent-data] 第 98—115 行转为同一公共谱的热收敛。

[PermanentSpectrumRemainderStateEndpoint][endpoint] 第 19—45 行将实际模修补函数等同于永久节点前缀加余项，第 68—94 行证明余项消失且极限为同一谱的 `reducedNumerator`。第 99—124 行以实际 seed 的模不变性和该极限取得 `PureAdmissible ∧ HasGap`。[Convergence][convergence] 第 30、65—96 行最终将完整 S/T 不变性传给同一字符配分函数。

未发现通过发散无穷和或积分的默认值获得结论，也未发现“模函数与正整数谱分别存在，却没有证明二者对应”的脱节。

## 源码规模

统计对象为本报告 baseline 和锁文件指定的依赖版本。只计 `.lean` 文件的物理行数，以 LF 换行符计数，与 `wc -l` 一致，包含空行和注释；不计文档、其他语言文件、编译产物或 `.lake/`、`.git/` 中的缓存，也不重复统计嵌套依赖。Lean 工具链自带的 `Init`、`Lean`、`Std`、`Lake` 不计入下列外部包统计。

### 项目源码

| 来源 | Lean 文件数 | 行数 |
| --- | ---: | ---: |
| 自有源码，含总入口与 `Audit.lean` | 1,402 | 144,394 |
| 随附第三方源码 `vendor/fixed-point` | 5 | 2,921 |
| 随附第三方源码 `vendor/elliptic` | 140 | 56,057 |
| 项目交付合计 | 1,547 | 203,372 |

随附第三方源码合计 58,978 行，已包含在项目交付数中，不再算入下面的外部包。自有源码包括 `ConjectureD/` 的 144,344 行、总入口的 44 行及公理检查入口的 6 行。

### 外部依赖

“整包”包含对应仓库中的全部非缓存 Lean 文件，包括测试、工具及 `lakefile.lean`。“实际导入”按 `ConjectureD` 总入口的传递模块闭包去重统计；该模块集合由成功构建的 `importArts` 清单取得，并与 `.ilean` 中的 `directImports` 递归遍历交叉核对，结果完全一致。

| 外部包 | 整包文件数 | 整包行数 | 实际导入文件数 | 实际导入行数 |
| --- | ---: | ---: | ---: | ---: |
| mathlib | 9,112 | 2,416,977 | 3,788 | 1,242,035 |
| plausible | 28 | 4,218 | 13 | 2,751 |
| LeanSearchClient | 8 | 1,100 | 4 | 821 |
| importGraph | 54 | 5,304 | 10 | 548 |
| proofwidgets | 46 | 4,497 | 13 | 1,462 |
| aesop | 250 | 24,242 | 132 | 17,331 |
| Qq | 28 | 2,555 | 14 | 2,054 |
| batteries | 260 | 34,140 | 75 | 14,297 |
| Cli | 5 | 2,352 | 0 | 0 |
| 外部包合计 | 9,791 | 2,495,385 | 4,049 | 1,281,299 |

按全部源码口径，项目交付加九个外部包共 **11,338 个 Lean 文件、2,698,757 行**。按总入口实际导入口径，共 **5,595 个模块、1,484,665 行**：其中项目本地 1,546 个模块、203,366 行，外部包 4,049 个模块、1,281,299 行；单独执行的 `Audit.lean` 的 6 行不在总入口闭包内。

实际导入统计仍是模块级源码规模，不等同于最终证明项实际引用的声明行数。`Cli` 属于锁定依赖集合，但没有进入该总入口的模块导入闭包。

## 机器核验

### 源码与构建

总入口 `ConjectureD` 的本地导入闭包覆盖 1546 个正式模块，剩余的 `Audit.lean` 单独执行；最终反例的本地导入闭包为 1437 个模块，其中包括全部 vendor 模块。所有本地导入都可解析。完整文件数和行数见前述源码规模统计。

对全部源码去除嵌套注释、行注释和字符串后重新扫描，未发现 `sorry`、`admit`、自声明公理、原生计算信任、跳过内核检查或环境注入代码。普通 `decide` 的 22 处和 `set_option` 的 6 处已核对，没有混入上述机制。

全量构建由另一 session 执行。本轮直接核对原始日志、实际源码副本和产物：全量日志与最终整理后重编日志都以 `Build completed successfully (5611 jobs).` 结束；当前 1546 个正式模块都有对应产物。日志中的 54 条提示涉及弃用和代码风格，没有编译错误或未完成证明。

全部 1547 个当前 Lean 文件与产物对应的源码副本比较后，唯一差异是一行模块注释中的文档链接；有效 Lean 代码一致。九个依赖的实际版本与锁文件一致，构建副本的 10122 个依赖跟踪文件与对应干净仓库一致。

### 公理与主陈述

本轮使用上述全量构建产物，重新检查三个公开定理的完整类型及传递公理依赖，退出码为 0：

```text
'ConjectureD.markerFamilyExists' depends on axioms: [propext, Classical.choice, Quot.sound]
'ConjectureD.counterexample_above_every_charge' depends on axioms: [propext, Classical.choice, Quot.sound]
'ConjectureD.not_uniformConjectureD' depends on axioms: [propext, Classical.choice, Quot.sound]
```

另用独立 Lean 输入将家族定理展开为逐项谱条件，明确要求同一见证满足正权重、正整数重数、整数自旋、局部有限、所有正温度热收敛、全上半平面 S/T、pure 阈值和实际达到的 gap。该检查通过；产生的 `Review.markerFamilyExpanded` 也只依赖上述三个标准公理。

### 内核重放

`lean4checker` 已并入 Lean 工具链，当前名称为 `leanchecker`。本项目锁定的 Lean 4.34.0 已自带它，无需另装；本轮使用的行为也已对照该工具链内的 `LeanChecker.lean` 和 `Lean/Replay.lean` 核实。[上游说明](https://github.com/leanprover/lean4checker)

`leanchecker --fresh ConjectureD` 读取总入口及其导入环境中的保存声明，从空环境开始按依赖顺序交给 Lean 内核重新检查，并核对归纳类型生成的构造器和递归器。它能发现保存环境中的部分异常或未经正常检查的声明；它使用的仍是同一套 Lean 内核，不是另一套独立实现的证明检查器。[Lean 4.34.0 实现](https://github.com/leanprover/lean4/blob/v4.34.0/src/LeanChecker.lean)

本轮实际命令为该工具链的 `leanchecker --fresh --verbose ConjectureD`，通过显式 `LEAN_PATH` 只读引用已经核对的全量构建产物和依赖，未改变正式项目配置或恢复其缓存。

重放结果：退出码 **0**，耗时 **571.02 秒**，没有错误输出。检查器输出为：

```text
replaying ConjectureD with --fresh
```

重放会接受声明的公理，并跳过不属于逻辑证明的 `unsafe`、`partial` 声明，因此必须与公理审计结合解释。最终三个定理的公理审计没有这些额外信任依赖。本轮没有运行另一种内核实现；人工作业重点是命题语义和构造接口，未逐行重新推导全部底层解析证明。

## 复现与指纹

在按锁定配置准备好依赖的项目目录中，正常复现命令为：

```sh
lake build ConjectureD
lake env lean Audit.lean
lake env leanchecker --fresh --verbose ConjectureD
```

检查器应明确指定 `ConjectureD`，不依赖其从包名猜测模块名。分发项目时按项目配置排除 `.lake/`；本轮没有向正式项目添加检查器依赖或机器路径。

| 对象 | 标识 |
| --- | --- |
| Baseline 提交 | `11f69ee28ab8dc928ab56b9d81ab806f02850e3e` |
| Baseline unit Git tree | `38d8b210e54f9ea0c1612c84e5f314c1e050c7a2` |
| Baseline `output/` Git tree | `858df9cafa60a43a5740cb17098335d88c921cba` |
| Lean | `4.34.0`，commit `293d5d0c0c3f3dded4688b3ccd6a33939ac5102b` |
| mathlib | `5ed2965256430c3649e86755f9576b54eca72435` |
| 当前 1547 个 Lean 文件聚合 SHA256 | `d71fa21840144ddf0d957adfbdbbb7e49eb606d29dbfb494edffece783d058ca` |
| 归档原题 SHA256 | `4356d48b0e7287acb4859d721ea583b94550f29e5168ee79b5c7cb5c43f0afcd` |
| 全量构建日志 SHA256 | `7388c5eb3aaaf12140be56439b48352c5eb2e4087b0615a2e9d94190f5f47939` |
| 最终构建日志 SHA256 | `bdab6a6fdb03595fe6b28679558302bed3ba74a7e0f2f44d003d4c7ed07bc9fe` |
| 检查器二进制 SHA256 | `cfde41cb11dde58c84e9c60c551fd104bb2fc1104ad44dca932a923120272a35` |
| 受检 `ConjectureD.olean` SHA256 | `6996af42f79a156fee0d6a8e0256e69287d9a14f380c16c10dcb17b3e497fb36` |

源码聚合以 `output/` 为路径基准，排除缓存，按完整 POSIX 相对路径字符串字典序排列全部 `.lean`；每条记录编码为 UTF-8 的 `path + TAB + 文件 SHA256 小写十六进制 + LF`，对记录拼接再取 SHA256。说明文档不纳入该指纹，Lean 文件中的注释纳入。

[statement]: https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-2/input/source/statement/conjectures.tex
[contract]: https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-2/output/ConjectureD/Contract.lean
[counterexample]: https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-2/output/ConjectureD/Counterexample.lean
[arithmetic]: https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-2/output/ConjectureD/Arithmetic.lean
[parameter]: https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-2/output/ConjectureD/Construction/CanonicalTailParameterChoice.lean
[canonical]: https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-2/output/ConjectureD/Construction/CanonicalCounterexample.lean
[permanent-data]: https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-2/output/ConjectureD/Construction/PermanentSpectrumData.lean
[frontier]: https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-2/output/ConjectureD/Construction/CanonicalTailRecurrenceFrontier.lean
[regrouping]: https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-2/output/ConjectureD/Regrouping.lean
[character]: https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-2/output/ConjectureD/Character.lean
[permanent-state]: https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-2/output/ConjectureD/Construction/CanonicalPermanentSpectrumState.lean
[thermal]: https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-2/output/ConjectureD/Construction/CanonicalTailThermal.lean
[endpoint]: https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-2/output/ConjectureD/Construction/PermanentSpectrumRemainderStateEndpoint.lean
[convergence]: https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-2/output/ConjectureD/Convergence.lean
