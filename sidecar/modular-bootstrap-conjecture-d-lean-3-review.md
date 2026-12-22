# Gap 谱族与 BTZ 熵 Lean 项目复核报告

本文说明 `research/modular-bootstrap-conjecture-d-lean-3/` 的公开陈述、数学对应与核验边界。目标为论文提交 `9116027bf2876591a0283459e8a1dd0d26270f43` 中的两类 gap 谱族与平滑 BTZ 熵，分别对应 Theorem 2.2 与 Proposition 2.3。

正式交付为 `output/` 中的 Lake 包 `modular_bootstrap`，包含 `GapFamily` 与 `BTZEntropy` 两个库；`draft/lean/` 中的 `spectral_supplement` 包提供补充证明。当前工具链及实际机器检查结果统一见 [work/STATE.md][state]。

## 结论

公开结论与内部构造覆盖每个充分大的实数 $a$，中心荷精确为 $c=12a+1$。直接固定 gap 终点 `smoothBTZEntropy_fixedGap` 对同一个谱族同时给出固定 gap、Theorem 2.2(ii) 的两条极限，以及对所有允许平滑核和每个有限阶的 BTZ 熵展开。下述陈述及关键构造与采用的论文目标一致。

## 目标

目标对照归档 [§2 的谱类与两个主结论][paper]、[§6 的观测量及系数][entropy-paper] 和 [Appendix F][appendix-f]，以主定理和主命题的实际量词确定验收范围。

| 项目 | 当前目标与复核判断 |
| --- | --- |
| 参数域 | 覆盖所有充分大的实数 $a$；门槛、谱族自变量和 `atTop` 极限均是实数。 |
| 正比例 gap 谱族（Theorem 2.2(i)） | 对每个充分小的固定正实数 $\kappa$，构造精确 shifted gap 为 $\kappa a$ 的谱族，并证明维数比趋于 $(1+\kappa)/12>1/12$。 |
| 固定 gap 谱族（Theorem 2.2(ii)） | 对每个固定 $\delta\ge0$，构造精确 shifted gap 为 $\delta$ 的实参数谱族，包含零端点和原文两条极限。 |
| 平滑 BTZ 熵（Proposition 2.3） | 先选同一个固定 gap 谱族，再量化平滑核、展开阶数及能量比紧区间；明确要求正计数和 $c^{-P-1}$ 阶一致余项。 |
| 首能级 | gap 谱族存在性结论不要求任意预设首层自旋或重数。代码保留唯一、重数为一的标量首态，作为足够强的存在性见证。 |
| 论文快照 | `input/source/paper/` 保存完整论文源码，共 17 个文件，包含 Appendix F。 |

数学说明集中于实参数公开声明及其关键构造；基础证明由机器检查支持，不声称逐行手工重推全部底层分析。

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

实际检查结果及覆盖范围统一见 [work/STATE.md][state]。正式工程的构建与公理审计命令见 [output/README.md][output-readme]，补充工程见 [draft/README.md][supplement-readme]，公开目标比较与独立内核核验见 [work/comparator/][comparator]。

## 结论边界

* 当前两个主目标已采用全实参数量词；不要求参数到谱的映射连续、可计算，也没有给出可直接运行的逐项无限谱表或最优数值 $\kappa_0$。
* 当前见证固定为单位重数标量首态。论文后续任意首层自旋／重数及总重数界下的统一推广，不在本次公开结论内。
* 熵结论针对实际构造的允许选择类和固定非负归一化紧支撑光滑核；不覆盖任意模不变谱、随 $a$ 改变的核、sharp window、非紧支撑 Gaussian、固定自旋投影或正比例 gap 的额外熵结论。
* 一致性在固定的正紧能量比区间上、逐个有限展开阶数成立；不声称一个常数统一所有阶、渐近级数收敛或最终误差指数小。
* 对象仍是 genus-one 环面谱及指定 character 后裔，不是完整 CFT、OPE 或高亏格构造。

[state]: https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-3/work/STATE.md
[paper]: https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-3/input/source/paper/sections/02-setup.tex
[entropy-paper]: https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-3/input/source/paper/sections/06-entropy.tex
[appendix-f]: https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-3/input/source/paper/appendices/F-spectral-asymptotics.tex
[gap-contract]: https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-3/output/GapFamily/GapFamilyContract.lean
[spectral-contract]: https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-3/output/GapFamily/Contract.lean
[smooth-entropy]: https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-3/output/BTZEntropy/SmoothEntropy.lean
[entropy-contract]: https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-3/output/BTZEntropy/Contract.lean
[observable]: https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-3/output/BTZEntropy/Observable.lean
[kernel]: https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-3/output/BTZEntropy/Kernel.lean
[descendant]: https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-3/output/BTZEntropy/Descendant.lean
[coefficient]: https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-3/output/BTZEntropy/Coefficient.lean
[saddle-expansion]: https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-3/output/BTZEntropy/Analytic/SaddleExpansionUniform.lean
[entropy-review]: https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-3/output/doc/human-review-btz-entropy.md
[proportional-parameter]: https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-3/output/GapFamily/Construction/ProportionalParameter.lean
[proportional-data]: https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-3/output/GapFamily/Construction/ProportionalInitialData.lean
[fixed-gap-data]: https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-3/output/GapFamily/Construction/FixedCutoffInitialData.lean
[gap-limit]: https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-3/output/GapFamily/GapFamilyLimit.lean
[fixed-actual]: https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-3/output/BTZEntropy/Construction/FixedFamilyActual.lean
[fixed-data]: https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-3/output/BTZEntropy/Construction/FixedFamilyData.lean
[fixed-reference]: https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-3/output/BTZEntropy/Construction/FixedFamilyReference.lean
[initial-mass]: https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-3/output/BTZEntropy/Comparison/InitialPacketFamilyMass.lean
[normalize]: https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-3/output/BTZEntropy/Comparison/DiscreteReferenceNormalize.lean
[lowband]: https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-3/output/BTZEntropy/Comparison/ReferenceLowBandActual.lean
[spin-comparison]: https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-3/output/BTZEntropy/Comparison/SpinComparison.lean
[saddle-entropy]: https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-3/output/BTZEntropy/Analytic/SaddleEntropyUniform.lean
[log-comparison]: https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-3/output/BTZEntropy/Analytic/LogComparison.lean
[supplement-readme]: https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-3/draft/README.md

[output-readme]: https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-3/output/README.md
[comparator]: https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-3/work/comparator/README.md
