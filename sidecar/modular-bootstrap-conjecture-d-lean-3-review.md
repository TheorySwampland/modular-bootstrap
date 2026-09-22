# Gap 与 BTZ 熵 Lean 项目复核报告

复核者：Lacia。日期：2026-09-23，Asia/Shanghai。受审项目：`research/modular-bootstrap-conjecture-d-lean-3/output/`。本报告依据归档原文、实际 Lean 源码和机器核验结果，替代此前仅覆盖 gap 结果的报告。正式源码与 unit 状态未修改。

## 结论

本轮复核通过，未发现阻止接受 Proposition 2.3 平滑 BTZ 熵结论的实质性问题。新增定理提供了实际非空的固定 cutoff 谱族、完整态计数、指定 BTZ 系数，以及每个有限阶的一致余项。

新增部分的语义、关键构造链、公理与构建检查均已完成。`leanchecker --fresh BTZEntropy` 的完整环境重放通过，退出码 0，耗时 562.15 秒。

原有 Theorem 2.2 两类 gap 谱族及 Conjecture D 反例继续成立：此前受审的全部 1611 个 Lean 文件逐字节未变，`ConjectureD.olean` 指纹也未变，本轮重新执行的公理和类型审计通过。此前未包含的“固定 $B$、对全部 $\delta\in[0,B)$ 共用门槛”接口，现已由新库实际构造并证明，不再是项目缺少的结论。

仍有一项非阻塞的构建覆盖提醒：两个默认入口没有导入六个随附辅助模块。本轮已对六者补做显式构建和声明重放，均通过；三个审计文件也分别执行。无需因此修改正式 import，但日后只运行默认构建仍不等于检查全部交付源码。

## 本轮增量

上次受审提交为 `473239095ceba483d8fc09d6f97ee21f0fe6b393`；本轮受审提交为 `85d29b63d9a893b98e1d7c039af0440b86edacab`。

* 正式项目新增 179 个 Lean 文件、21,369 行：`BTZEntropy` 库连同入口为 178 文件、21,304 行，`EntropyAudit.lean` 为 65 行。
* 旧 Lean 文件零修改、零删除。工具链、依赖锁文件、共享配置模板及 vendor 均未改变。
* `lakefile.toml` 增加独立的 `BTZEntropy` 库，并将它与 `ConjectureD` 同列为默认构建目标。依赖方向保持 `BTZEntropy` 引用 `ConjectureD`，旧库不反向引用新库。
* 新增目标是[归档论文][paper]的 Proposition 2.3，系数及比较对象以[归档 §6][entropy-paper]为准。`draft/` 中的探索文件不属于正式交付库，不混入构建通过和行数统计的口径。

本轮人工复核重点是新增构造、观测量、系数、离散谱比较及解析连接。对未改动的旧证明，复用已完成的语义与构造复核，并通过字节比较、产物指纹及重新执行审计确认其适用性。

## 实际证明的结论

### Gap 谱族

[GapFamilyContract][gap-contract] 与 [GapFamily][gap-family] 保留 Theorem 2.2 的完整表述。精确中心荷序列为

$$
a_K=\frac{100K}{31},\qquad c_K=12a_K+1.
$$

$c_K$ 是左右各自的中心荷，总中心荷为 $2c_K$。每个足够小的固定正实数 $\kappa$ 都有覆盖全部充分大整数 $K$ 的谱族，精确 shifted gap 为 $\kappa a_K$，首维数比趋于 $(1+\kappa)/12>1/12$。每个固定 $\delta\ge0$ 也有精确 shifted gap 为 $\delta$ 的谱族，包括零端点及原文的两个极限。

两族都要求完整字符可容许性、真实达到的最小维数，以及唯一且重数为一的标量首态。原有 `markerFamilyExists`、`counterexample_above_every_charge`、`not_uniformConjectureD` 继续保留。

### 平滑 BTZ 熵

[SmoothEntropy][smooth-entropy] 第 60、68 行给出两个新公开定理：

```lean
BTZEntropy.smoothBTZFamily_fixedCutoff (B : ℝ) (hB : 0 < B) :
  SmoothBTZFamily B (fixedFamilySelectors B) (fixedFamilySpectrum B)

BTZEntropy.smoothBTZFamily_exists (B : ℝ) (hB : 0 < B) :
  ∃ (ι : Type) (selectors : Set ι) (family : ι → ℕ → ℝ → Spectrum),
    SmoothBTZFamily B selectors family
```

它们只要求 $B>0$，没有要求调用者提供谱存在、比较估计或解析结论。第一项明确指定实际选择类和由其生成的谱；第二项给出存在性表述。

完整含义是：对每个固定 $B>0$，存在非空的允许节点选择类及统一整数门槛。对所有允许选择、其后的每个整数 $K$ 和每个 $\delta\in[0,B)$，同一实际谱满足 $\mathcal U_{c_K}$ 条件，shifted gap 精确为 $\delta$，首态是唯一且重数为一的标量，其余 primary 的 shifted energy 严格大于 $B$。

对每个固定非负、归一化、紧支撑的 $C^\infty$ 核 $\phi$，每个整数 $P\ge0$ 和正紧区间 $[L,U]\subset(0,\infty)$，存在 $C>0$ 与共同门槛，使上述全部选择、$K$、$\delta$ 和 $\lambda\in[L,U]$ 同时满足正计数及

$$
\left|S_{\phi,K,\delta}(\lambda c_K)-\left[
2\pi c_K\sqrt{\lambda/3}-\frac12\log c_K+
\sum_{m=0}^{P}\frac{C_{m,\phi}(\lambda)}{c_K^m}
\right]\right|\le\frac{C}{c_K^{P+1}}.
$$

常数及门槛可以依赖 $B,\phi,P,[L,U]$ 和允许类的共同构造界，但不能依赖此后量化的具体选择、$K,\delta,\lambda$。系数只依赖核与能量比，是预先指定的 BTZ 系数，并非从谱熵反向选取。

## 新增语义复核

| 核查项 | 实际源码与判断 |
| --- | --- |
| 固定 cutoff 与统一门槛 | [Contract][entropy-contract] 第 31、43 行定义 `RealizesFixedCutoff` 和 `UniformFixedCutoffFamily`；同一个 $K_0$ 先于选择、$K$、$\delta$ 量化，且选择类必须非空。 |
| 全阶与正确余项 | 第 53、79 行把误差常数和门槛放在选择、gap 和能量比之前，并明确 `∀ P : ℕ` 与 `P + 1`。包括 $P=0$，不是仅首阶或点态渐近。 |
| 取对数的正性 | 第 65、81 行要求实际 `smoothCount` 最终严格为正；没有利用 `Real.log 0` 的默认定义。正性由实际计数比较证明。 |
| 核类非空 | [Observable][observable] 第 30—35 行使用真正的 `ContDiff ℝ ∞`；[Kernel][kernel] 第 33—40 行构造归一化 bump `standardKernel` 和 `Nonempty SmoothKernel`。不存在误用解析阶导致紧支撑核类为空的情况。 |
| 固定核 | 核在所有后续 $K$ 之前固定，其宽度和形状不随 $K$ 缩放；支持区间无需关于零对称。 |
| 全部自旋、后裔与真空 | [Observable][observable] 第 70—87 行使用真空或非真空 primary 与左右两个自然数层级的标签，保留全部自旋；重数来自同一谱及实际整数分拆计数。 |
| 真空一级 null state | 第 43、62 行的真空重数排除部件 1，证明与普通分拆差分的关系；非真空后裔不作这项扣除。 |
| 正确 cylinder energy | 第 79、90 行保留 $\Delta+n_L+n_R-c/12=\widehat E-1/12+n_L+n_R$，没有在渐近前丢弃有限的 $1/12$ 偏移。 |
| 计数有实际求和意义 | 第 140、185、192 行由紧支撑与谱的局部有限性证明有效项有限，并给出普通有限和；不是依赖发散 `tsum` 的默认值。 |
| 同一特征标谱 | [Descendant][descendant] 的 `hasSum_fullState_partitionFunction` 在零角势热轴上证明这些实际后裔与真空热和等于原有谱的字符配分函数。 |
| 指定 BTZ 系数 | [Coefficient][coefficient] 第 33、38、42、113、123、130 行从核变换、真实边界引力子乘积和有限 Taylor–Gaussian/对数算法定义系数，定义不引用离散谱、$B$、$\delta$ 或选择。 |

`Kernel.lean` 中的 `(⊤ : ℕ∞)` 是嵌入可微阶数的无穷有限阶，与直接在 `ℕ∞ω` 中使用表示解析阶的 `⊤` 不同；本轮核对的是实际类型及已构造的核见证。

## 新构造与解析连接

### 实际固定 cutoff 谱族

[FixedBandGeometry][fixed-geometry] 第 19—58 行的清空带、处理端点和起始层只依赖 $B$，不随 $K$ 增长。清空带可以大于请求的 $B$，这仍保证其余 primary 严格位于 $B$ 以上。[FixedBandTailData][fixed-tail] 第 83—122 行直接构造固定起始层所需的尾部局部数据，不再要求旧比例路线中的 $t a\le T$。

[FixedFamilyActual][fixed-actual] 第 38—99 行先取共同的充分大门槛，再处理任意 $\delta\in[0,B)$，逐字段构造实际初始单元、具体参考输出、尾部选择与误差预算。第 123—130 行定义并证明 `fixedFamilySelectors B` 非空。其准入条件是共同参考、矩阶数和已证明的局部界，不包含最终熵结论。

[FixedFamilyData][fixed-data] 第 166—176 行由实际永久节点定义谱，并证明每个前缀恰是 `(δ,0)` 加同一递归状态的节点列表。第 193—206 行对这个谱证明完整可容许性、唯一且重数为一的标量首态和其他 primary 严格高于 $B$。零端点的 marker 是非真空阈值态，左右权重为 $a_K/2>0$，并未与独立真空项混淆。

不满足门槛或不在允许 gap 区间的参数可填空谱；所有公开结论均显式限制在实际构造区间，没有通过这类有限前缀规避存在性。

### 从实际节点到完整整数自旋参考

[DiscreteReference][discrete-reference] 使用同一个 `fixedFamilySpectrum`、初始状态和递归单元，而非另选一个具有合适熵的谱。单元矩恒等式针对实际当前有符号密度及 $\sqrt{\widehat E-|J|}$ 坐标的多项式；多项式逼近只对平滑测试函数求导，不假设演化密度额外光滑。

误差按实际单元的质量与总变差加权，经同排区间不交性和后裔热权重统一求和。有限前缀只是紧支撑下的证明工具，最终常数不依赖人为选择的有限 packet 大小。

[InitialPacketFamily][initial-packet] 保留实际初始 occurrence 列表、重数为一的 marker、完整真空及全部后裔，证明其贡献至多为 $\exp(O_{B,\phi,[L,U]}(\sqrt c))$。这里核与能量区间固定，常数不依赖具体选择或 gap。重复节点仍计入其重数，没有在合并支持点时丢失计数。

[ReferenceLowBandActual][lowband] 把从实际 `initial.front` 开始的参考连接到完整整数自旋锥域，包含全部后裔及低能边界差。[ReferenceLowBandMass][lowband-mass] 第 26—55 行利用真实真空分子的原点抵消证明标量低能积分可积，没有把裸的奇异测度当成有限质量。

### 复参数反演与 BTZ 对象

[ReferenceInversion][inversion] 将真实连续自旋参考及左右后裔的平滑计数连接到实际 BTZ 逆 Laplace 积分。前置证明包含整个右半平面的 Laplace 恒等式、核的 Fourier 反演及绝对可积性/Fubini，而不是仅在正实温轴上比较。

[ReferenceAssembly][assembly] 保留 $12a=c-1$、cylinder energy 的 $-1/12$ 和 eta 变换，精确得到

$$
e^{\beta/12}G(\beta)Z_{\mathrm{ref,prim}}(\beta)
=e^{\pi^2c/(3\beta)}V(4\pi^2/\beta),\qquad
V(u)=\prod_{m=2}^{\infty}(1-e^{-mu})^{-2}.
$$

[SpinComplexPoisson][spin-poisson] 在整个 $\operatorname{Re}z>0$ 证明实际 Poisson 恒等式；[SpinComparison][spin-comparison] 控制所有非中心模像，并通过同一平滑反演连接到计数。此中间环节的指数小误差没有被扩大为最终离散谱与 BTZ 的指数精度结论；最终定理要求并证明的是每个有限逆幂阶的比较。

### 指定系数与取对数

[SaddleCount][saddle-count] 第 21—27 行将 `btzCount` 定义为真实竖直逆 Laplace 积分的实部，第 60 行证明其可积性；它不是按目标渐近式人为定义的计数。实际局部 Taylor 余项、移动积分截断外的项、全线 Gaussian 矩和非局部轮廓控制，共同接到 [SaddleExpansionUniform][saddle-expansion] 第 28 行的无额外解析前提定理。

其中取 Taylor 阶数 $2P+1$，利用 $\varepsilon=c^{-1/2}$ 将 $\varepsilon^{2P+2}$ 转为 $c^{-P-1}$；奇数阶消失和不同截断下同阶系数一致均有证明。[Coefficient][coefficient] 第 183、191 行还核对 $C_2=u_2-u_1^2/2$ 及原文的显式 $C_1$，零阶项来自实际 Gaussian prefactor。

[SaddleEntropyUniform][saddle-entropy] 从零阶计数展开推出参考计数最终为正，并用紧区间系数界给出共同门槛。[LogComparison][log-comparison] 第 57、105 行进一步推出实际谱计数正性，以比较阶数 $q=P+1$ 传递对数误差，不损失要求的余项阶数。[SmoothEntropy][smooth-entropy] 将这些结果接到同一实际谱，完成公开结论。

本轮未发现未实例化的数据结构替代证明、遗漏零端点或低能连续部分、谱与模函数不对应，或把待证渐近结论留作最终前提的情况。原文快照缺少 Appendix F；当前所需技术连接由 Lean 源码实际提供，不把缺失文本当作已验证依赖。

## 机器核验

### 本轮执行结果

| 检查 | 结果 |
| --- | --- |
| 默认 `lake build`，两个库 | 退出码 0，5866 jobs |
| 六个闭包外辅助模块显式构建 | 退出码 0，5566 jobs |
| `Audit.lean`、`GapAudit.lean` | 均退出码 0；原有六项公开结论仅标准三公理 |
| `EntropyAudit.lean` | 退出码 0；40 项公理检查全部仅标准三公理 |
| 独立展开熵陈述与非空性检查 | 退出码 0；四项结论全部仅标准三公理 |
| `BTZEntropy` 完整环境内核重放 | 退出码 0，562.15 秒 |
| 六个额外模块逐模块声明重放 | 退出码 0 |

三个标准公理是 `propext`、`Classical.choice`、`Quot.sound`。新增两个最终定理的实际输出为：

```text
'BTZEntropy.smoothBTZFamily_fixedCutoff' depends on axioms: [propext, Classical.choice, Quot.sound]
'BTZEntropy.smoothBTZFamily_exists' depends on axioms: [propext, Classical.choice, Quot.sound]
```

独立检查将共同门槛后的可容许性、唯一且重数为一的标量首态、其他 primary 高于固定 $B$、正计数和精确 $P+1$ 阶误差同时展开，并合并各证明的门槛。另检查核类与允许选择类的实际非空性，以及 $B=1,\delta=0$ 的真实见证。`Review.kernel_nonempty`、`selector_nonempty`、`entropy_expanded`、`zero_gap_at_fixed_cutoff` 均只依赖上述三个公理。检查文件位于项目外临时目录，不改正式库。

### 源码与检查范围

全部 1790 个正式 `.lean` 文件去除嵌套注释、行注释和字符串后扫描，未发现 `sorry`、`admit`、额外 `axiom`、`sorryAx`、原生计算信任、跳过内核检查、环境注入或本地 `unsafe`、`partial`。普通 `decide` 共 30 处，选项共 10 处；新增选项仅为 `autoImplicit false` 和心跳预算。构建记录与实际 setup 未引入额外动态库、插件或其他 research unit 的产物路径。

默认构建及两个根模块的导入并集不包含下列六个辅助模块：

| 模块 | 行数 |
| --- | ---: |
| `ConjectureD.Construction.CanonicalFirstPrimary` | 67 |
| `ConjectureD.Construction.RealTailResidualThermal` | 61 |
| `BTZEntropy.Comparison.ReferenceMassDescendant` | 133 |
| `BTZEntropy.Comparison.SpinImageAsymptotic` | 83 |
| `BTZEntropy.Comparison.InitialPacketConstruction` | 73 |
| `BTZEntropy.Analytic.IntegerReferenceInversionImage` | 68 |

其中 `ReferenceMassDescendant` 被熵审计单独导入，其余也按显式模块命令补查。公开定理不依赖这些模块；这属于构建覆盖口径，不是最终证明缺口。若日后仍要求检查全部交付 Lean 源码，需要保留额外模块命令及三个独立审计入口。

本轮构建复用了现有缓存，没有清空依赖后从零重建。5866、5566 是 Lake job 数，不是 Lean 文件数。已有最终日志 `.lake/entropy-final-build.log` 也包含 `Built` 与 `Replayed`，属于成功增量构建记录，不能据此称为洁净全量重建。

### 内核重放与既有证据

锁定的 Lean 4.34.0 自带 `leanchecker`。`--fresh BTZEntropy` 从空环境重放该入口及其依赖的逻辑声明，使用的仍是同一套 Lean 内核，不是另一种独立内核实现。它接受公理并跳过 `unsafe`、`partial`，因此与最终公理审计结合解释。

本轮执行 `lake env leanchecker --fresh --verbose BTZEntropy`，使用 `LEAN_NUM_THREADS=4` 并由系统计时。结果为退出码 **0**，耗时 **562.15 秒**，没有错误输出，检查器输出 `replaying BTZEntropy with --fresh`。

六个额外模块使用不带 `--fresh` 的逐模块声明重放，全部退出码 0；这是把各模块新声明放回其导入环境检查，不是六次完整空环境检查。

旧 `ConjectureD` 的完整环境曾在上一轮以退出码 0、578.92 秒通过空环境重放。本轮确认其全部旧源码与根 `.olean` 字节未变，重新执行构建、公理与类型检查，未重复运行旧根的完整重放。新库重放范围也不能直接当作两个根导入并集的范围。

## 源码规模

只计 `.lean` 文件的 LF 物理行数，与 `wc -l` 一致，含空行和注释；排除缓存、`.git/`、文档、其他语言和 `draft/`。嵌套依赖不重复统计。Lean 工具链自带的 `Init`、`Lean`、`Std`、`Lake` 不计入下表。

### 项目源码

| 范围 | 文件数 | 行数 |
| --- | ---: | ---: |
| `ConjectureD/` 及根入口 | 1,464 | 151,346 |
| `BTZEntropy/` 及根入口 | 178 | 21,304 |
| 三个审计文件 | 3 | 95 |
| 自有源码合计 | 1,645 | 172,745 |
| vendor/fixed-point | 5 | 2,921 |
| vendor/elliptic | 140 | 56,057 |
| 正式项目合计 | 1,790 | 231,723 |

### 外部依赖

“整包”包含锁定仓库内全部非缓存 Lean 文件，包括测试、工具和 `lakefile.lean`；“实际导入”按两个公开根入口的传递导入并集去重。

| 外部包 | 整包文件数 | 整包行数 | 实际导入文件数 | 实际导入行数 |
| --- | ---: | ---: | ---: | ---: |
| mathlib | 9,112 | 2,416,977 | 3,807 | 1,246,129 |
| plausible | 28 | 4,218 | 13 | 2,751 |
| LeanSearchClient | 8 | 1,100 | 4 | 821 |
| importGraph | 54 | 5,304 | 10 | 548 |
| proofwidgets | 46 | 4,497 | 13 | 1,462 |
| aesop | 250 | 24,242 | 132 | 17,331 |
| Qq | 28 | 2,555 | 14 | 2,054 |
| batteries | 260 | 34,140 | 75 | 14,297 |
| Cli | 5 | 2,352 | 0 | 0 |
| 外部包合计 | 9,791 | 2,495,385 | 4,068 | 1,285,393 |

vendor 的 58,978 行已包含在正式项目中，不重复加入外部包表。若统一计算第三方整包代码，vendor 加外部包为 **2,554,363 行**。正式项目加全部外部包共 **11,581 文件、2,727,108 行**。

| 实际导入范围 | 模块数 | 行数 |
| --- | ---: | ---: |
| `ConjectureD` | 5,656 | 1,491,495 |
| `BTZEntropy` | 5,691 | 1,500,684 |
| 两入口去重并集 | 5,849 | 1,516,536 |

并集包含自有模块 172,165 行、vendor 58,978 行、外部包 1,285,393 行。闭包外六个辅助模块共 485 行、三个审计文件共 95 行，解释了正式项目与根闭包之间的差额。

两个根的 `setup.json.importArts` 与递归读取全部 5849 份实际 `.ilean` 的 `directImports` 交叉核对，集合完全一致，全部可解析到源码。这是模块级源码规模，不等于最终证明项实际引用的声明行数。

## 复现与指纹

Lean 固定为 `leanprover/lean4:v4.34.0`，mathlib 固定为 `5ed2965256430c3649e86755f9576b54eca72435`。九个外部包重新核对实际 HEAD 与锁文件一致、工作树干净。vendor 保留来源、许可证及已应用补丁，正常分发排除 `.lake/`，不依赖 lean-2 unit 或研究草稿。

从准备好锁定依赖的 `output/` 目录运行：

```sh
lake build
lake env lean Audit.lean
lake env lean GapAudit.lean
lake env lean EntropyAudit.lean
lake env leanchecker --fresh --verbose ConjectureD
lake env leanchecker --fresh --verbose BTZEntropy
```

要覆盖前表六个辅助模块，还需对它们执行 `lake build <module> [...]` 及 `lake env leanchecker --verbose <module> [...]`。检查器应明确指定模块名，不能依赖从包名 `conjecture_d` 猜测根入口。

| 对象 | 标识 |
| --- | --- |
| 本轮受审提交 | `85d29b63d9a893b98e1d7c039af0440b86edacab` |
| unit Git tree | `819495a884bf226f0b8866e499fb6c0ca4292f07` |
| `output/` Git tree | `629af3433fface3241cf0a09eb36ad68053edf44` |
| Lean commit | `293d5d0c0c3f3dded4688b3ccd6a33939ac5102b` |
| 1790 个正式 Lean 文件聚合 SHA256 | `2fe445a5b32468de7a296effdade2221c769397b141f514d172ced8b75a25d32` |
| 旧 1611 文件子集聚合 SHA256 | `e5e81cb9dbaa55ff99318d9ede5b5cefd3b32ae89153330b131900c460774812` |
| 受检 `BTZEntropy.olean` SHA256 | `78e4ae496b60105a120fc128ce24539fbc9e10ccd68cf4e4ef40f7add4e5fa6c` |
| 未变的 `ConjectureD.olean` SHA256 | `76720d810c90ded7271805b430aa3a65e2284086f974bd129202040eb0be1078` |
| 归档目标 `02-setup.tex` SHA256 | `6dd13843c4371c15250f5a1abbd8dbdc9025550a5fc7fc1040fc41a437e5fdfe` |
| 归档 `06-entropy.tex` SHA256 | `f3e5466eda9ed4ada36e5d961fb4e3865c0434d4c525d782620bf5f06e1087b6` |
| 独立展开检查源码 SHA256 | `dd715a5f733e7060bc84e82b82aa890b23573331c08a6ddbb28c77bdfa3454bf` |

源码聚合以 `output/` 为基准，排除缓存，按完整 POSIX 相对路径字符串排序；每条为 UTF-8 的 `path + TAB + 文件 SHA256 小写十六进制 + LF`，再对拼接结果取 SHA256。Lean 注释计入，其他文档不计入。构建 trace 的非加密缓存哈希只用作记录一致性检查，不单独当作源码和产物的密码学绑定。

## 结论边界

* 熵结论针对实际构造的非空允许选择类，不能推广为任意满足模不变性和 gap 条件的谱，也不包含没有共同构造界的任意节点选择。
* 核必须固定、非负、归一化、紧支撑且 $C^\infty$。不包含随 $K$ 改变的窗口、非紧支撑 Gaussian 核、sharp window 或固定总自旋投影。
* 每个固定有限阶各有误差常数和门槛；不声称同一个常数统一全部阶，不声称渐近级数收敛或最终误差指数小。一致性不扩展至 $\lambda=0$ 或无穷能量比。
* 对象仍是 genus-one 环面谱数据及其指定后裔，没有构造完整 CFT、OPE 或高亏格数据，也不要求 BTZ 鞍点的 canonical dominance；未给出可运行的逐项无限谱表和数值门槛。
* 人工复核检查了命题含义、新构造与关键解析连接，没有逐行手工重推全部 17 万行自有代码。检查保留通常的 Lean 标准逻辑基础、同一内核实现及工具链信任边界；本轮未在洁净机器上从零重建全部依赖。

[paper]: ../research/modular-bootstrap-conjecture-d-lean-3/input/source/gap-paper/sections/02-setup.tex
[entropy-paper]: ../research/modular-bootstrap-conjecture-d-lean-3/input/source/gap-paper/sections/06-entropy.tex
[gap-contract]: ../research/modular-bootstrap-conjecture-d-lean-3/output/ConjectureD/GapFamilyContract.lean
[gap-family]: ../research/modular-bootstrap-conjecture-d-lean-3/output/ConjectureD/GapFamily.lean
[smooth-entropy]: ../research/modular-bootstrap-conjecture-d-lean-3/output/BTZEntropy/SmoothEntropy.lean
[entropy-contract]: ../research/modular-bootstrap-conjecture-d-lean-3/output/BTZEntropy/Contract.lean
[observable]: ../research/modular-bootstrap-conjecture-d-lean-3/output/BTZEntropy/Observable.lean
[kernel]: ../research/modular-bootstrap-conjecture-d-lean-3/output/BTZEntropy/Kernel.lean
[descendant]: ../research/modular-bootstrap-conjecture-d-lean-3/output/BTZEntropy/Descendant.lean
[coefficient]: ../research/modular-bootstrap-conjecture-d-lean-3/output/BTZEntropy/Coefficient.lean
[fixed-geometry]: ../research/modular-bootstrap-conjecture-d-lean-3/output/BTZEntropy/Construction/FixedBandGeometry.lean
[fixed-tail]: ../research/modular-bootstrap-conjecture-d-lean-3/output/BTZEntropy/Construction/FixedBandTailData.lean
[fixed-actual]: ../research/modular-bootstrap-conjecture-d-lean-3/output/BTZEntropy/Construction/FixedFamilyActual.lean
[fixed-data]: ../research/modular-bootstrap-conjecture-d-lean-3/output/BTZEntropy/Construction/FixedFamilyData.lean
[discrete-reference]: ../research/modular-bootstrap-conjecture-d-lean-3/output/BTZEntropy/Comparison/DiscreteReference.lean
[initial-packet]: ../research/modular-bootstrap-conjecture-d-lean-3/output/BTZEntropy/Comparison/InitialPacketFamily.lean
[lowband]: ../research/modular-bootstrap-conjecture-d-lean-3/output/BTZEntropy/Comparison/ReferenceLowBandActual.lean
[lowband-mass]: ../research/modular-bootstrap-conjecture-d-lean-3/output/BTZEntropy/Comparison/ReferenceLowBandMass.lean
[inversion]: ../research/modular-bootstrap-conjecture-d-lean-3/output/BTZEntropy/Analytic/ReferenceInversion.lean
[assembly]: ../research/modular-bootstrap-conjecture-d-lean-3/output/BTZEntropy/Analytic/ReferenceAssembly.lean
[spin-poisson]: ../research/modular-bootstrap-conjecture-d-lean-3/output/BTZEntropy/Comparison/SpinComplexPoisson.lean
[spin-comparison]: ../research/modular-bootstrap-conjecture-d-lean-3/output/BTZEntropy/Comparison/SpinComparison.lean
[saddle-count]: ../research/modular-bootstrap-conjecture-d-lean-3/output/BTZEntropy/Analytic/SaddleCount.lean
[saddle-expansion]: ../research/modular-bootstrap-conjecture-d-lean-3/output/BTZEntropy/Analytic/SaddleExpansionUniform.lean
[saddle-entropy]: ../research/modular-bootstrap-conjecture-d-lean-3/output/BTZEntropy/Analytic/SaddleEntropyUniform.lean
[log-comparison]: ../research/modular-bootstrap-conjecture-d-lean-3/output/BTZEntropy/Analytic/LogComparison.lean
