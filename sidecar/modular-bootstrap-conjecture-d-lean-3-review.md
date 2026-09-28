# Gap 谱族与 BTZ 熵 Lean 项目复核报告

复核者：Lacia。复核日期：2026-09-26，Asia/Shanghai。受审单元为 `research/modular-bootstrap-conjecture-d-lean-3/`，受审 Lean 源码固定于提交 `17e6422b40cd77637b19aaeb19f011fafac14a94`。本报告记录该基线的数学复核、构建、公理检查和内核重放，目标为归档论文提交 `9116027bf2876591a0283459e8a1dd0d26270f43` 中的两类 gap 谱族与平滑 BTZ 熵，分别对应 Theorem 2.2 与 Proposition 2.3。

当前正式交付为 `output/` 中的 Lake 包 `modular_bootstrap`，包含 `GapFamily` 与 `BTZEntropy` 两个库；`draft/lean/` 中的 `spectral_supplement` 包提供补充证明。当前项目的构建与审计结果见[work/STATE.md][state]。

## 结论

该基线复核通过。正式与补充工程的源码全量构建、全部审计入口、独立展开陈述检查及四入口并集的空环境内核重放均已完成并通过。未发现阻止接受当前归档版本 Theorem 2.2 与 Proposition 2.3 的数学或证明问题。

语义与关键构造复核未发现实质性问题。公开结论与内部构造均覆盖每个充分大的实数 $a$，中心荷精确为 $c=12a+1$。直接固定 gap 终点 `smoothBTZEntropy_fixedGap` 对同一个谱族同时给出固定 gap、Theorem 2.2(ii) 的两条极限，以及对所有允许平滑核和每个有限阶的 BTZ 熵展开。

本轮“全量构建”的范围是从空项目产物开始重建正式自有源码、随附 vendor 和补充工程，并单独执行审计入口。九个锁定外部包复用已核对版本的共享缓存；没有重新编译整个 mathlib、外部包全部测试或 Lean 工具链。内核重放另行检查实际导入的逻辑声明。

## 目标

本轮直接对照归档 [§2 的谱类与两个主结论][paper]、[§6 的观测量及系数][entropy-paper] 和 [Appendix F][appendix-f]，以主定理和主命题的实际量词确定验收范围。

| 项目 | 当前目标与复核判断 |
| --- | --- |
| 参数域 | 覆盖所有充分大的实数 $a$；门槛、谱族自变量和 `atTop` 极限均是实数。 |
| 正比例 gap 谱族（Theorem 2.2(i)） | 对每个充分小的固定正实数 $\kappa$，构造精确 shifted gap 为 $\kappa a$ 的谱族，并证明维数比趋于 $(1+\kappa)/12>1/12$。 |
| 固定 gap 谱族（Theorem 2.2(ii)） | 对每个固定 $\delta\ge0$，构造精确 shifted gap 为 $\delta$ 的实参数谱族，包含零端点和原文两条极限。 |
| 平滑 BTZ 熵（Proposition 2.3） | 先选同一个固定 gap 谱族，再量化平滑核、展开阶数及能量比紧区间；明确要求正计数和 $c^{-P-1}$ 阶一致余项。 |
| 首能级 | gap 谱族存在性结论不要求任意预设首层自旋或重数。代码保留唯一、重数为一的标量首态，作为足够强的存在性见证。 |
| 论文快照 | `input/source/paper/` 保存完整论文源码，共 17 个文件，包含 Appendix F。 |

正式交付包含 1645 个 Lean 文件，补充工程包含 110 个证明模块与一个聚合入口。正式项目围绕 gap 谱族与平滑 BTZ 熵的实际证明依赖组织；补充工程保存主结论之外可独立复用的结果。交付范围由 [ENTRY.md][entry] 确定。

复核覆盖工具链、正式构建配置、锁文件、共享依赖模板及 vendor Lean 源码，并对受审版本的正式与补充源码执行构建和机器检查。人工语义审阅集中于实参数公开声明及其关键构造；基础证明结合既有复核与机器检查使用，未逐行手工重推全部底层分析。

## 命题语义

### 两类 gap 谱族

[GapFamilyContract][gap-contract] 第 17、38–53 行给出 $c=12a+1$、`family : ℝ → Spectrum`、实数门槛及实数 `atTop`。比例族的量词是

$$
\exists\kappa_0>0,\quad\forall\kappa\in(0,\kappa_0),\quad
\exists A\ge1,\ \exists(Z_a)_{a\in\mathbb R},\quad
\forall a\ge A,\quad \widehat E_1(Z_a)=\kappa a.
$$

同一族满足 $\Delta_1=a+\kappa a$ 及所述维数比极限。固定 gap 族对每个 $\delta\ge0$ 有精确 $\Delta_1=a+\delta$，并同时满足 $\widehat E_1\to\delta$ 和 $\widehat E_1/a\to0$。门槛可以依赖固定的 $\kappa$ 或 $\delta$；不要求谱族随参数连续。

[Contract][spectral-contract] 第 41–73 行的谱条件没有被削弱：独立重数一真空、指定 Virasoro character、非真空正权重、正整数重数、整数自旋、局部有限、所有正温参数的热收敛以及同一字符配分函数的完整 S/T 不变性均保留。左右各自中心荷是 $c$，总中心荷是 $2c$；chiral 支撑界包含等号。

`HasGap` 要求最小维数真实达到，`HasUnitScalarGap` 还指定首点 $((a+g)/2,(a+g)/2)$、重数一和首点唯一性。$\delta=0$ 时 $a\ge1$，首点 $(a/2,a/2)$ 仍为非真空 primary，cylinder energy 为 $-1/12$，并未与独立真空项混淆。

### 同一谱族的平滑熵

固定 gap 熵的公开端点是 [SmoothEntropy][smooth-entropy] 第 77 行的 `BTZEntropy.smoothBTZEntropy_fixedGap`，其完整谓词为 [Contract][entropy-contract] 第 95–112 行的 `FixedGapSmoothEntropyFamilyExists`。

它先对给定 $\delta\ge0$ 选择门槛和一个谱族，再对同一族要求精确 gap、两条 gap 极限，最后量化核 $\phi$、整数阶数 $P\ge0$ 及 $0<L\le U$。相应常数和实数门槛先于 $a$ 与 $\lambda$，所以对全部充分大的实数 $a$、$\lambda\in[L,U]$ 同时有正计数及

$$
\left|S_\phi(\lambda c)-\left[
2\pi c\sqrt{\lambda/3}-\frac12\log c+
\sum_{m=0}^{P}\frac{C_{m,\phi}(\lambda)}{c^m}
\right]\right|\le\frac{C}{c^{P+1}},\qquad c=12a+1.
$$

`smoothBTZFamily_fixedCutoff` 和 `smoothBTZFamily_exists` 继续给出更强接口：先固定 $B>0$，同一门槛覆盖整个 $\delta\in[0,B)$ 及实际非空的可容许节点选择类。该类仍使用同一个单位标量首态，不包含任意首层数据的推广。

主端点第 79–100 行取 $B=\delta+1$，先选一个允许 selector 和由其产生的谱族，再证明两条 gap 极限，并合并 gap、计数正性和误差所需的实数门槛。不存在为不同核、不同阶数或不同能量区间重新选谱的量词变化。

### 观测量与系数

[Observable][observable] 与 [Kernel][kernel] 分别定义完整态观测量和平滑核。核是实际非空的非负、归一化、紧支撑 $C^\infty$ 类，使用 `ContDiff ℝ ∞`；`standardKernel` 给出归一化 bump 见证。计数包括全部自旋、左右 Virasoro 后裔及真空模，真空分拆排除部件 1。能量保留精确 $\Delta+n_L+n_R-c/12=\widehat E-1/12+n_L+n_R$。

紧支撑和局部有限性使计数成为有限和；最终类型还显式要求严格正性，没有使用发散 `tsum` 或 `Real.log 0` 的默认值。[Descendant][descendant] 将这些态的零角势热和连接到同一谱的实际字符配分函数。

[Coefficient][coefficient] 定义的系数由同一个 BTZ 相位、核变换及边界引力子振幅的有限 Taylor–Gaussian 算法和形式对数给出，不引用离散谱、gap 或 selector。[SaddleExpansionUniform][saddle-expansion] 将它们接到真实逆 Laplace 积分的全阶一致展开。采用的原文 §6 和 Appendix F 的相位、振幅与此一致；显式 $C_0,C_1$ 及二阶对数关系仍有对应证明。

Appendix F 的闭式 Euler 微分算子和通用系数递推没有另行证明成 Lean 等式。当前主命题的系数识别依据是同一实际 BTZ 积分的展开；这与 [BTZ 熵核验说明][entropy-review] 声明的范围一致，不应描述为整个 Appendix F 已逐项形式化。

## 构造与解析连接

### 实参数构造

[ProportionalParameter][proportional-parameter] 第 15–19 行只对矩次数取整为 $\lfloor a/s\rfloor$，物理 cutoff 仍为精确实数 $a/s^2$。第 90–109 行给出实数阈值 $s(n+2)$，双边次数界与修补预算涵盖所有取整跳点；中心荷与物理参数保持为原始实数。

[ProportionalInitialData][proportional-data] 第 36–54 行先固定共同辅助参数及正的 $\kappa_0$，再处理每个固定 $\kappa$ 与所有充分大的实数 $a$，提供实际单元和外部误差预算。[FixedCutoffInitialData][fixed-gap-data] 同样在实参数上合并阈值并选择同一个 $a$ 的 cells。行编号、层编号和矩次数可以是整数，但密度、能量、gap 和中心荷保持原始实参数。

[GapFamilyLimit][gap-limit] 第 49–95 行从实数尾区间上的逐点谱存在性选择总族，并对该族证明实变量极限。门槛以下填空谱只用于补全总函数，不参与最终条件。Theorem 2.2(ii) 的一条实现使用增长的清空带 $b=\kappa a$；这本身不是固定 $B$ 的熵构造，后者有独立的实际供应证明。

### 固定 cutoff 与一致误差

[FixedFamilyActual][fixed-actual] 第 38–99 行直接合并实参数初始单元、尾部数据和预算；第 102–130 行给出整个 gap 带的共同实数门槛和非空 selector。不存在要求调用者提供实际谱或最终熵估计的隐藏字段。

[FixedFamilyData][fixed-data] 第 55–79、166–206 行贯通实际 cells、tail、reference、永久节点及最终谱。[FixedFamilyReference][fixed-reference] 的质量、总变差和矩次数共同界不依赖单个 $\delta$ 或节点选择；比较的仍是同一个永久谱。

[InitialPacketFamilyMass][initial-mass] 在明确的 $a\ge0$ 前提下提供正性；实际 datum 的 $100\le a$ 保证该前提。初始包仍保留 marker、真空和全部后裔；其贡献是固定核与正紧能量比区间上的 $\exp(O(\sqrt c))$。[DiscreteReferenceNormalize][normalize] 从实数 `atTop` 取得共同门槛并确保中心荷为正后归一化。

低能边界、自旋比较、复反演和鞍点主链仍连接同一对象。[ReferenceLowBandActual][lowband]、[SpinComparison][spin-comparison] 与 [SmoothEntropy][smooth-entropy] 对实际实参数 $a$ 应用完整参考比较，能量中心严格是 $\lambda(12a+1)$；精确 eta 变换和 $-1/12$ 偏移保留。

[SaddleEntropyUniform][saddle-entropy] 第 18–52 行从真实实数中心荷的计数展开选择共同实门槛；[LogComparison][log-comparison] 第 105–117 行继续以 $q=P+1$ 传递误差，并单独保证实际计数正性，没有损失要求的余项阶数。

## 机器核验

| 检查 | 2026-09-26 基线复核结果 |
| --- | --- |
| 正式项目源码全量构建，两个默认库 | 退出码 0；5725 jobs；1241.76 秒 |
| 熵审计辅助模块构建 | 退出码 0；4002 jobs；5.62 秒 |
| 补充工程源码全量构建 | 退出码 0；5651 jobs；105.34 秒 |
| 公开终点、gap 谱族与 BTZ 熵审计 | 均退出码 0；54 次公理检查、50 个不同声明，仅标准三公理 |
| 独立展开陈述与非空性检查 | 退出码 0；六项检查均仅标准三公理 |
| 四入口并集的空环境内核重放 | 退出码 0；527.86 秒；`replaying ReviewAll with --fresh` |

复核时复制受审基线源码至隔离目录，正式与补充工程最初均没有构建产物，只配置锁定的共享外部依赖。正式构建成功日志来自本轮实际执行，而非开发阶段的缓存构建记录。表中 job 数不是 Lean 文件数；编译器的风格与弃用警告不作为证明缺口。

六个公开端点是 `proportionalGapFamilyExists`、`fixedGapFamilyExists`、`gap_families`、`smoothBTZFamily_fixedCutoff`、`smoothBTZFamily_exists`、`smoothBTZEntropy_fixedGap`，实际公理均为 `propext`、`Classical.choice`、`Quot.sound`。其中直接固定 gap 熵端点的输出为：

```text
'BTZEntropy.smoothBTZEntropy_fixedGap' depends on axioms: [propext, Classical.choice, Quot.sound]
```

独立检查在项目外另写 Lean 文件，显式展开两类实参数 gap 族，以及同一固定 gap 族的两条极限、所有核和阶数的熵余项，直接写出 $c=12a+1$ 和有限求和。另构造 $\delta=0$ 时实际谱的存在见证，检查 selector 非空，以及支持为 `ball(0,2)`、非负且积分一的具体核。六项均已实际编译通过，不只是阅读类型名称。

### 信任检查

对全部 1645 个正式 Lean 文件及 111 个补充文件去除嵌套注释、行注释和字符串后扫描，未发现 `sorry`、`admit`、自声明公理、`sorryAx`、`native_decide`、跳过内核检查、环境注入、本地 `unsafe` 或 `partial`。未发现自定义 elaborator、宏、初始化器或外部实现替换。

正式源码有 28 处普通 `decide`、10 处 `set_option`，补充源码有 2 处普通 `decide`；相关选项是隐式变量规则、心跳预算、linter 和 elaborator 透明度，不关闭内核检查。工具链自带的 `leanchecker --fresh` 使用同一 Lean 内核从空环境重放保存声明，不是另一套独立内核；它接受公理并跳过 `unsafe`、`partial`，因此须与最终公理审计一起解释。

### 覆盖范围

熵审计另含 `BTZEntropy.Comparison.ReferenceMassDescendant`，该模块共 133 行，本轮单独构建并纳入内核重放。三个审计文件分别执行，不能把默认 `lake build` 等同于执行这些审计命令。

补充工程有 110 个证明模块和一个聚合入口。其用途和条件由 [draft/README][supplement-readme] 说明，正式工程不导入它；本轮将其构建、源码信任检查和声明重放单列，不把这些条件辅助结果解释为两个主命题的额外前提，也不宣称全部补充数学结果都经过独立逐条语义审查。

## 源码规模

统计 `.lean` 文件的 LF 物理行数，与 `wc -l` 一致，包含注释与空行；排除缓存、`.git/`、文档及其他语言。外部整包包括包内测试、工具和 `lakefile.lean`，嵌套依赖不重复统计。Lean 工具链自带 `Init`、`Lean`、`Std`、`Lake` 不纳入下表。

| 项目范围 | 文件数 | 行数 |
| --- | ---: | ---: |
| gap 谱族库及根入口 | 1,322 | 136,928 |
| `BTZEntropy/` 及根入口 | 175 | 21,127 |
| 三个审计入口 | 3 | 98 |
| 正式自有源码合计 | 1,500 | 158,153 |
| vendor/fixed-point | 5 | 2,921 |
| vendor/elliptic | 140 | 56,057 |
| 正式项目合计 | 1,645 | 217,131 |
| 补充工程，含聚合入口 | 111 | 11,359 |
| 正式与补充源码合计 | 1,756 | 228,490 |

| 外部包 | 整包文件数 | 整包行数 |
| --- | ---: | ---: |
| mathlib | 9,112 | 2,416,977 |
| plausible | 28 | 4,218 |
| LeanSearchClient | 8 | 1,100 |
| importGraph | 54 | 5,304 |
| proofwidgets | 46 | 4,497 |
| aesop | 250 | 24,242 |
| Qq | 28 | 2,555 |
| batteries | 260 | 34,140 |
| Cli | 5 | 2,352 |
| 外部包合计 | 9,791 | 2,495,385 |

vendor 的 58,978 行已计入正式项目，不重复加入外部包。正式项目加全部外部包为 11,436 文件、2,712,516 行；再计补充工程为 11,547 文件、2,723,875 行。第三方整包代码若将 vendor 一并计入，共 2,554,363 行。

| 实际导入闭包，含对应入口 | 模块数 | 行数 |
| --- | ---: | ---: |
| gap 谱族入口 | 5,514 | 1,476,794 |
| `BTZEntropy` | 5,691 | 1,500,673 |
| 两个正式入口的去重并集 | 5,708 | 1,502,107 |
| `Supplement` | 5,634 | 1,491,570 |
| 四入口的原始源码并集 | 5,821 | 1,513,785 |

正式入口并集中的外部依赖为 4067 模块、1,285,207 行，其中 mathlib 为 3806 模块、1,245,943 行。实际 `setup.json.importArts`、递归读取的 5708 份 `.ilean` 及对应源码 import 头部完全一致，没有缺失或集合差异。产物路径只落在本轮隔离目录和锁定的共享包目录，没有引用其他 research unit；两个根的插件和额外动态库配置为空。

再计补充工程和上述辅助模块，四入口实际并集为 5821 个原始模块、1,513,785 行：正式库 1642 模块、217,033 行；补充工程 111 模块、11,359 行；外部依赖 4068 模块、1,285,393 行。四入口的源码、setup 与递归 `.ilean` 集合同样完全一致。三个单独执行的审计文件共 98 行不在该逻辑模块并集内；临时汇总入口也不计入交付源码规模。

## 复现与指纹

工具链为 `leanprover/lean4:v4.34.0`，mathlib 为 `5ed2965256430c3649e86755f9576b54eca72435`。九个共享外部包实际 HEAD 均与锁文件一致，Git 工作树干净。正式目录可独立分发；补充工程按相对路径依赖正式目录，需要保留 `draft/lean/` 与 `output/` 的相对位置。

归档论文的 17 个源码文件已通过现有认证接口与固定 upstream 提交逐文件比对，远端解码字节、本地字节及 Git blob SHA 均一致，没有差异。核对对象是上述固定版本，不是随时变化的分支头。

当前项目在 `output/` 根目录执行以下构建与审计命令：

```sh
lake build GapFamily BTZEntropy BTZEntropy.Comparison.ReferenceMassDescendant
lake env lean Audit/Summary.lean
lake env lean Audit/GapFamily.lean
lake env lean Audit/BTZEntropy.lean
```

补充工程在 `draft/lean/` 执行 `lake build`。基线复核采用空项目产物与锁定共享依赖，并为两个工程的构建添加 `--no-cache --rehash`；`--no-cache` 禁止下载构建缓存，不禁用现有本地依赖产物。该次构建使用 `LEAN_NUM_THREADS=4`。

基线复核在隔离目录中使用只含四项 import 的 `ReviewAll.lean`，合并 gap 谱族库、BTZ 熵库、`BTZEntropy.Comparison.ReferenceMassDescendant` 辅助模块与补充库的导入环境。编译这个临时入口后运行 `lake env leanchecker --fresh --verbose ReviewAll`，一次重放全部受检模块的导入并集。该入口不增加公理或修改正式配置。

| 对象 | 标识 |
| --- | --- |
| Lean 源码基线提交 | `17e6422b40cd77637b19aaeb19f011fafac14a94` |
| 基线 unit Git tree | `a2f3aa580d5b24b606b6c1410b93b23fab73f129` |
| 基线 `output/` Git tree | `ea1d980fda9da9c0678d4244b61e03767fc2eb95` |
| 基线 `draft/lean/` Git tree | `12ff45964c5ff6e85944ca0070bf2cb6cd5bdb59` |
| 正式 1645 文件聚合 SHA256 | `0d410d6b86cb0e40dde46d1c2dea188eaada4f6ebbfe2b9b35ca86094899719e` |
| 补充 111 文件聚合 SHA256 | `222d62ebacb445ded5c851042417ec0d4db7505857ff079a5ad707ebfd693950` |
| 17 个归档论文文件聚合 SHA256 | `c9454d1c89dff5f00fef40d310f380f54a89bf934a07895424be24bef5f2242d` |
| 原文 `02-setup.tex` SHA256 | `2d41c4efc2e70128fd90facfb41aaa8707573170cc3bc9672b5ef4e8d8b622ac` |
| 原文 `06-entropy.tex` SHA256 | `756eb25df94c760952a3a1d936819be08d2c9c99cca030b69dc0884f4f8e7b20` |
| 原文 Appendix F SHA256 | `d2dbb13bbfde56980c1c0cb4d36bcace30646a9d6fb2fd68a395ccc63a1253ff` |
| 正式全量构建日志 SHA256 | `66a99d550a676eead74b9e0a61c61b61e90a8ce708b6f8b65ae9ee86889f865d` |
| 补充全量构建日志 SHA256 | `2ad9d052e757275822daf1b7c78ba0cbf1bd4c78e24a30ff5b73f168c1af0a2c` |
| 空环境内核重放日志 SHA256 | `3b467bf902127dd2b5abec5bce5f47f0bf1bc0eea5ff08e17cb136a686b210b7` |
| 独立展开检查源码 SHA256 | `3ed8d86d888e66a7343123c546453acc70606637a6869a468112d1ec06a55135` |
| `ReviewAll.lean` SHA256 | `ac3d309e84abc0d725566ad46fbcb996c0d7333342b77a037355cfe70368280a` |
| `ReviewAll.olean` SHA256 | `d4fadeb9aaa3cc2622527372adfe8c77218e61cbf830449bf36b03f6b3325017` |

源码聚合以各工程目录为基准，按 POSIX 相对路径字符串排序；每条为 UTF-8 的 `path + TAB + 文件 SHA256 小写十六进制 + LF`，对拼接结果再取 SHA256。基线复核检查隔离副本与受审源码一致，不用 Lake 的非加密缓存 trace 哈希代替源码指纹。根 `.olean` 的指纹也不能单独证明其导入环境未变；本轮核对完整源码和实际导入图，并重新检查整个声明并集。

本机本轮构建副本、日志、展开检查源码、导入图及原文逐文件核对记录位于 `/tmp/lean3-review-20260926.nqXjH0/`。成功构建日志为 `build.log`、`extra-build-final.log`、`supplement-build.log`；公理与独立检查为 `audit.log`、`gap-audit.log`、`entropy-audit.log`、`expanded-audit.log`，重放记录为 `checker.log`。这些临时文件不属于项目分发内容，也不是后续重新构建所需依赖。

## 结论边界

* 当前两个主目标已采用全实参数量词；不要求参数到谱的映射连续、可计算，也没有给出可直接运行的逐项无限谱表或最优数值 $\kappa_0$。
* 当前见证固定为单位重数标量首态。论文后续任意首层自旋／重数及总重数界下的统一推广，不在本次公开结论内。
* 熵结论针对实际构造的允许选择类和固定非负归一化紧支撑光滑核；不覆盖任意模不变谱、随 $a$ 改变的核、sharp window、非紧支撑 Gaussian、固定自旋投影或正比例 gap 的额外熵结论。
* 一致性在固定的正紧能量比区间上、逐个有限展开阶数成立；不声称一个常数统一所有阶、渐近级数收敛或最终误差指数小。
* 对象仍是 genus-one 环面谱及指定 character 后裔，不是完整 CFT、OPE 或高亏格构造。

[entry]: ../research/modular-bootstrap-conjecture-d-lean-3/ENTRY.md
[state]: ../research/modular-bootstrap-conjecture-d-lean-3/work/STATE.md
[paper]: ../research/modular-bootstrap-conjecture-d-lean-3/input/source/paper/sections/02-setup.tex
[entropy-paper]: ../research/modular-bootstrap-conjecture-d-lean-3/input/source/paper/sections/06-entropy.tex
[appendix-f]: ../research/modular-bootstrap-conjecture-d-lean-3/input/source/paper/appendices/F-spectral-asymptotics.tex
[gap-contract]: ../research/modular-bootstrap-conjecture-d-lean-3/output/GapFamily/GapFamilyContract.lean
[spectral-contract]: ../research/modular-bootstrap-conjecture-d-lean-3/output/GapFamily/Contract.lean
[smooth-entropy]: ../research/modular-bootstrap-conjecture-d-lean-3/output/BTZEntropy/SmoothEntropy.lean
[entropy-contract]: ../research/modular-bootstrap-conjecture-d-lean-3/output/BTZEntropy/Contract.lean
[observable]: ../research/modular-bootstrap-conjecture-d-lean-3/output/BTZEntropy/Observable.lean
[kernel]: ../research/modular-bootstrap-conjecture-d-lean-3/output/BTZEntropy/Kernel.lean
[descendant]: ../research/modular-bootstrap-conjecture-d-lean-3/output/BTZEntropy/Descendant.lean
[coefficient]: ../research/modular-bootstrap-conjecture-d-lean-3/output/BTZEntropy/Coefficient.lean
[saddle-expansion]: ../research/modular-bootstrap-conjecture-d-lean-3/output/BTZEntropy/Analytic/SaddleExpansionUniform.lean
[entropy-review]: ../research/modular-bootstrap-conjecture-d-lean-3/output/doc/human-review-btz-entropy.md
[proportional-parameter]: ../research/modular-bootstrap-conjecture-d-lean-3/output/GapFamily/Construction/ProportionalParameter.lean
[proportional-data]: ../research/modular-bootstrap-conjecture-d-lean-3/output/GapFamily/Construction/ProportionalInitialData.lean
[fixed-gap-data]: ../research/modular-bootstrap-conjecture-d-lean-3/output/GapFamily/Construction/FixedCutoffInitialData.lean
[gap-limit]: ../research/modular-bootstrap-conjecture-d-lean-3/output/GapFamily/GapFamilyLimit.lean
[fixed-actual]: ../research/modular-bootstrap-conjecture-d-lean-3/output/BTZEntropy/Construction/FixedFamilyActual.lean
[fixed-data]: ../research/modular-bootstrap-conjecture-d-lean-3/output/BTZEntropy/Construction/FixedFamilyData.lean
[fixed-reference]: ../research/modular-bootstrap-conjecture-d-lean-3/output/BTZEntropy/Construction/FixedFamilyReference.lean
[initial-mass]: ../research/modular-bootstrap-conjecture-d-lean-3/output/BTZEntropy/Comparison/InitialPacketFamilyMass.lean
[normalize]: ../research/modular-bootstrap-conjecture-d-lean-3/output/BTZEntropy/Comparison/DiscreteReferenceNormalize.lean
[lowband]: ../research/modular-bootstrap-conjecture-d-lean-3/output/BTZEntropy/Comparison/ReferenceLowBandActual.lean
[spin-comparison]: ../research/modular-bootstrap-conjecture-d-lean-3/output/BTZEntropy/Comparison/SpinComparison.lean
[saddle-entropy]: ../research/modular-bootstrap-conjecture-d-lean-3/output/BTZEntropy/Analytic/SaddleEntropyUniform.lean
[log-comparison]: ../research/modular-bootstrap-conjecture-d-lean-3/output/BTZEntropy/Analytic/LogComparison.lean
[supplement-readme]: ../research/modular-bootstrap-conjecture-d-lean-3/draft/README.md
