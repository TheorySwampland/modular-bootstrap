# Modular Bootstrap 的 κ 上界

本单元的文档导航如下。

Batch 3.0 已完成，2026-09-23 的阶段结果见 [结果报告](output/RESULT.md)。在列明的 canonical 分析前提下，新证明给出完整／偶对称逆与 spinning Schur 逆的精确指数率 8π、统一多项式外部范数修补的必要系数 q ≥ 4π，以及实际删隙源逆能量的精确指数率。真正最优 κ 和端点可达性仍未确定，状态见 [工作记录](work/STATUS.md)。Batch 3.1 将跳出当前反例构造，继续研究 κ 的上界。

继续研究已得到完整 S/T 相对修补的精确对偶、可与临界权重配对的热核见证，以及包含阈值和远尾的空间壳层判据。壳层必要条件已扩展到位置和形状可随尺度变化的有限个正负区段：在列明的几何及能量预算下，成功输出的净能量密度必须具有趋于无穷的变号复杂度。允许越来越多次振荡的完整构造仍未解决。这些结果没有改变目前的 κ 可行区间。

Gram 约化给出显式物理矩匹配剖面，并保持约 a/16 个矩的指数衰减成本。在 a = 200 时，13 个真实源矩的剖面相对幅度小于 0.000330；补上共同热矩后，14 矩剖面幅度小于 0.03，两项证书都通过独立重放。新的有限自旋定理证明：任意固定有限自旋集，以及行数有界且最大自旋为 o(√a) 的输出，均无法达到当前充分能量预算。

构造方面，原热矩与二次增长角向矩可同时匹配；新的完整 Markov 空间扩展将可匹配维数渐近扩大约 14 倍，总相对成本指数仍小于 −3/80。这些新增测试不必是模零行，但保留了全部原矩。二项式自旋修正还能精确消掉标量平方根矩，并保持该成本率；在 a = 200 时，13 矩加平方根矩的总幅度严格小于原定 0.001 预算。

完整能量仍需要带逆算子权重的交叉 Gram 谱界。新增矩消除了已识别的平方根逼近障碍，但没有给出剩余谱界；直接删去正秩一项后假设算子仍正，也已有精确反例。空间路线则保留实际源与壳层的抵消，把相对误差约化为有限观察场及显式远尾。有限观察场和真实阈值的充分成本尚未控制，κ 区间不变。

另一个显式构造在每个源自旋行独立匹配约 a/4 个普通能量矩，成本指数小于 −3/4；平方根变体同时保留约 a/8 阶能量矩与标量平方根矩，成本指数小于 −23/40。这两族不自动保留此前的热矩族。它们的远场 E ≥ 2a 已有负指数界，剩余近场仍待控制。实际响应矩是 P_C⁻¹g_C 而非 g_C；新增容量定理证明可保留旧约束补齐它，但尚无充分的渐近成本界。

联合估计源的指数与外推因子后，同一壳层上可承担的普通逐行次数提高到 floor(a/2)；非零自旋使用该次数、标量使用相同次数的半幂矩时，总相对成本率仍小于 −0.047。直接场现已保留源与 Legendre 投影的相关抵消，并给出有限求值公式。在 a = 400 时，两种原次数构造的完整近似误差分别小于 2×10⁻²⁵e^(πa) 与 2×10⁻¹⁵e^(πa)。这只是误差证书，尚未求出主项。标量输出的全部算术分母可精确求和，为实际求值提供较短路径。

实际主项现已有一个完整有限证书：a = 100 的平方根变体在标量输出 e = 25 处约为 1.13665×10¹⁹⁵，误差远小于主值；导数界进一步证明，此时标量直接场范数超过 6.08025×10³⁴ exp(πa)。这排除了该有限剖面的这项直接残差预算，不是逆能量或谱可行性的排除。新的单独平方根修正则能保留每行全部 floor(a/2) 阶普通能量矩及原成本率；另一个更宽壳层允许非零行次数和标量半幂次数 floor(3a/5)。

原平方根剖面的现象已推进到解析结论：完整实际标量场在 (C−1,C) 上的范数具有精确指数率 χ ≈ 4.57824 > π，证明控制了相位抵消、全部算术分母和其余自旋行。该结论只排除这一剖面的相应直接残差估计。保留每行 50 阶普通矩并补齐平方根矩的新剖面，在 a = 100 的单点试算中也未满足该预算；其逆能量随后由热零模检验得到渐近下界。

自旋变化的壳区现允许每行匹配至 floor(7a/10) 阶普通矩，并同时补齐平方根矩，成本指数率严格小于 −0.0391。对所有 a ≥ 5000，合计相对成本已严格界在百万分之一以下；这认证了矩修正的预算。热零模检验随后证明，其逆能量仍超过当前充分估计所需的目标，真实阈值另待解决。该构造另有两分母真空源近似的完整场误差界，有限主项仍待求值。

热零模的实际有符号配对现已给出两类普通矩加平方根修正剖面的逆能量下界：窄壳 floor(a/2) 与新壳 floor(7a/10) 都至少具有 4π/√10 + π√(3/5) 的能量平方根指数率，严格超过 2π。这限制了这些明确剖面的能量路线，不是 κ = 0.1 的不可行性证明。后续正在检验额外热矩修正及非零自旋行需要如何改变。

角向检验进一步表明：固定这些非零自旋行时，任意标量壳修正都不能消除当前的能量障碍；结论覆盖允许的全部次数，也包括原平方根剖面。若要达到当前能量目标，非零自旋行必须一并调整。单独添加热矩的无权投影方案，其相对成本率还严格大于 0.03。

按实际真空余量加权后，已有一个显式修正能保留全部 floor(7a/10) 阶普通矩及平方根矩，精确消除实际全自旋剖面的一个固定热矩，且新增相对成本指数严格小于 −0.1。另一个平衡的四自旋行修正可保留全部纯能量配对并消除所选角向矩；两项可同时施加。但更高阶见证证明，只改变固定有限行，乃至固定数量且自旋为 o(√a) 的行，仍无法改善其余 Legendre 行固定时的能量指数。

新的加权对偶剖面改写全部源自旋行，把普通矩次数提高到 floor(21a/25)，并同时匹配标量平方根矩，相对成本指数严格小于 −0.013。平方根项的切口解析估计只增加多项式因子。该剖面由可达到的有限维优化问题定义，尚未计算最优系数；其热矩、完整能量和真实阈值须重新分析，前述固定 Legendre 行的排除不直接适用。κ 的已知区间不变。

新剖面的热矩现已得到独立控制：取普通次数 floor(18a/25)，可同时保留平方根矩并精确匹配一个全自旋热矩，合计相对成本率严格小于 −0.05。证明直接约束新剖面的实际残差。普通标量优化器另有唯一的完整交替根结构、有限根方程及可验证的误差公式；这些根尚未数值求出。

有限行限制也已加强到任意自旋尺度：只要其余 Legendre 行固定，达到当前能量预算要求改变的行数趋于无穷。对应的构造已能在旧 floor(7a/10) 普通矩族上，额外匹配约 a^(1/4) 个合法的高阶角向零模，保留原热矩、平方根矩及已消除的固定角向矩，同时维持负成本率。这个增长族仍未控制完整逆能量。

增长角向族现已接到新的 floor(18a/25) 加权剖面上，并扩大到任意满足 R(a)² log a = o(a) 的整数规模，例如 floor(sqrt(a)/log(a))。普通矩、平方根矩、固定热矩和所述 R 个角向方程同时精确成立，合计相对成本率仍低于 −0.05。角向窗阶取 64+8R，匹配其第 0 至 R−1 个后继；这不意味着所有固定窗阶的角向方程均已匹配。

热矩可进一步同时修补两个：既可令 v32、v33 均为零，也可把在零点取值为一的 w32、w33 的配对设为同一指定值，补上与真实阈值相关的公共矩。两种选择均与上述增长角向族兼容，总成本率仍低于 −0.05。真实阈值还剩涉及逆算子的外部余项。新的能量分析给出角向修正保持的精确径向下界；新的全带直接场上界也已证明，但仍不足以完成逆能量步骤。

共同值一热窗的修补现已扩展到任意固定数量 p，归一响应矩阵逆只增加 O(a^(p−1)) 成本，仍与增长角向族兼容并保持总成本率低于 −0.05。由此可选取一个趋于无穷的热窗数 p(a)，原对角论证本身未给出增长速度。相应的固定尺度限制也已证明：非零普通径向源与固定紧壳层之间有位于 (0,C) 的开能隙时，不可能匹配全部窗口，有限列表的最小成本随数量趋于无穷。两个结论的极限次序不同。

普通矩与平方根矩还使整个直接场在 e = o(a) 的输出区超指数衰减。对真实算子，任意固定有限伴随系数子空间也获得超指数逼近；增长子空间的 Gram 条件及完整线性自旋区尚未受控。新的商空间谱框架公式保留了尖点谱贡献，明确给出剩余逆能量目标。完整环带余量和真实阈值仍未解决，κ 区间不变。

热窗增长速度现已可预先指定为 floor(log log a)，普通矩、平方根矩和增长角向族全部保留，总相对成本率仍低于 −0.05。证明显式控制随窗数增长的矩阵退化和误差，尚未给出数值起始尺度。固定尺度的相反限制也已有效化：给定任意有限余量上限，可构造有限热窗组合将实际源与允许的紧壳层修补分离，并给出可计算但很大的阶数界。

直接场还在明确的小比例能区 e ≤ a/21000 内得到严格低于 π−211/26250 的指数上界；其余能区和逆响应仍未受控。伴随系数的小比例线性自旋估计也已给出，但只约束原始列误差，不提供增长 Gram 矩阵的归一化界。这些结果没有改变 κ 的已知区间。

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
| [output/relative-duality.md](output/relative-duality.md) | 完整 S/T 相对修补的精确 minimax、达到性与条件性必要界 |
| [output/relative-control.md](output/relative-control.md) | 收敛热核对偶、完整壳层判据及非负输出障碍 |
| [output/heat-family-limit.md](output/heat-family-limit.md) | 现有热核轮廓估计在 κ ≤ 1/4 的完整参数限制 |
| [output/heat-saddle.md](output/heat-saddle.md) | 整数阶精确轮廓变形、更强外部估计与实际见证的边界比较 |
| [output/heat-tail-lower.md](output/heat-tail-lower.md) | 贡献复鞍点与实际外部绝对积分，完成 κ ≤ 1/4 的固定参数单窗口限制 |
| [output/constraint-complexity.md](output/constraint-complexity.md) | 受控增长模取值网格至少需要 a/log a 量级约束的定量必要条件 |
| [output/shell-extrapolation-model.md](output/shell-extrapolation-model.md) | 极限壳层模型的精确外推成本、线性增长矩匹配及交替饱和最优输出 |
| [output/physical-window-moment.md](output/physical-window-moment.md) | 真实窗口在线性增长阶数下的一致正性、精确独立性及物理矩对偶 |
| [output/physical-moment-cost.md](output/physical-moment-cost.md) | 真实全自旋源的线性增长矩匹配：约 a/16 阶的精确解及指数衰减成本 |
| [output/physical-cost-gram.md](output/physical-cost-gram.md) | 真实成本与正 Gram 范数的多项式等价、实际源余项及显式 Riesz 剖面 |
| [output/physical-cost-certificate.md](output/physical-cost-certificate.md) | a = 200 时五矩与十三矩的验证积分、实际剖面幅度证书及重放入口 |
| [output/scalar-shell-energy.md](output/scalar-shell-energy.md) | 标量输出自由度的精确能量指数、恒零标量行的角向模见证及预算限制 |
| [output/spinning-moment-correction.md](output/spinning-moment-correction.md) | 保持全部热矩的三自旋修正：精确抵消单个角向见证并保持指数衰减成本 |
| [output/spinning-successor.md](output/spinning-successor.md) | 显式三自旋修正留下的后继角向残差及能量下界 |
| [output/finite-spin-energy.md](output/finite-spin-energy.md) | 固定有限自旋及有界行数、o(√a) 移动支撑的统一能量障碍 |
| [output/spinning-window-cost.md](output/spinning-window-cost.md) | 保持全部能量矩、匹配线性增长角向窗族的三行修正 |
| [output/two-variable-moment.md](output/two-variable-moment.md) | 具有二次增长维数的真实模零行矩族、整数自旋插值与一致储备成本 |
| [output/common-moment-cost.md](output/common-moment-cost.md) | 共同热矩增广、显式 Gram 更新与十四矩有限幅度证书 |
| [output/mixed-thermal-union.md](output/mixed-thermal-union.md) | 保留原热矩并同时匹配二次增长角向族的一致成本证明 |
| [output/mixed-energy-transfer.md](output/mixed-energy-transfer.md) | 矩匹配到完整能量的精确转移、带逆权交叉 Gram 证书与整体逼近障碍 |
| [output/growing-spin-obstruction.md](output/growing-spin-obstruction.md) | 自旋行数缓慢增长时的统一带符号源与能量障碍 |
| [output/augmented-threshold-capacity.md](output/augmented-threshold-capacity.md) | 共同热矩加入后的真实阈值独立性、最优修正与尚待控制的容量 |
| [output/laplacian-tower.md](output/laplacian-tower.md) | 无限解析 Laplacian 塔的完备性与有限阶的显式不可见方向 |
| [output/ambient-moment-cost.md](output/ambient-moment-cost.md) | 完整 Markov 空间的同预算匹配、十四倍渐近维数与原矩保留 |
| [output/scalar-rank-correction.md](output/scalar-rank-correction.md) | 保持全部选定矩的平方根矩修正及一致储备成本 |
| [output/scalar-rank-cost.md](output/scalar-rank-cost.md) | a = 200 时加平方根矩后的 0.001 与 0.09 有限幅度证书 |
| [output/scalar-rank-gram.md](output/scalar-rank-gram.md) | 新增平方根矩的 Hilbert 独立性及交叉 Gram 秩一更新 |
| [output/scalar-rank-positivity.md](output/scalar-rank-positivity.md) | 删去标量正秩一项后正性失效的精确反例 |
| [output/spin-opening-module.md](output/spin-opening-module.md) | 自旋开口的解析分子、参考权重及真正 Taylor 伴随空间 |
| [output/spatial-shell-transfer.md](output/spatial-shell-transfer.md) | 保留有符号抵消的实际空间观察证书、远尾及同时阈值对偶 |
| [output/support-energy-transfer.md](output/support-energy-transfer.md) | 利用真实支撑与固定源的能量压缩、显式有限二次候选 |
| [output/scalar-response-row.md](output/scalar-response-row.md) | 真正平方根响应矩的独立性、符号及有限修正容量 |
| [output/row-polynomial-cost.md](output/row-polynomial-cost.md) | 各自旋行的显式多项式匹配、平方根变体与远场界 |
| [output/row-response-capacity.md](output/row-response-capacity.md) | 保留逐行矩和标量质量的真实响应修正 |
| [output/scalar-response-growth.md](output/scalar-response-growth.md) | 标量响应至少线性增长、Schur 分解与热矩耦合的精确尾公式 |
| [output/row-cost-refinement.md](output/row-cost-refinement.md) | 联合源权重估计将同壳层可承担的次数提高到 a/2 |
| [output/row-kernel-residual.md](output/row-kernel-residual.md) | 直接场的改进上界、均匀核逼近限制及其适用范围 |
| [output/row-field-evaluation.md](output/row-field-evaluation.md) | 源相关的分母尾、有限多项式求值与真实源误差 |
| [output/row-field-error.md](output/row-field-error.md) | a = 400 的零新增积分误差证书与重放入口 |
| [output/scalar-row-field.md](output/scalar-row-field.md) | 标量输出的精确算术求和及带统一余项的有限求值 |
| [output/scalar-field-pilot.md](output/scalar-field-pilot.md) | 实际标量主项、完整误差与有限直接场范数下界 |
| [output/row-rank-lift.md](output/row-rank-lift.md) | 保留全部普通能量次数的平方根矩修正及成本 |
| [output/row-shell-cost.md](output/row-shell-cost.md) | 参数化壳层成本与 floor(3a/5) 次数的具体几何 |
| [output/row-small-output.md](output/row-small-output.md) | 完整实际直接场在低输出能区的全分母上界 |
| [output/row-source-refinement.md](output/row-source-refinement.md) | 较高次数构造的三分母源近似与完整误差率 |
| [output/scalar-field-growth.md](output/scalar-field-growth.md) | 原平方根剖面完整实际标量场的精确带范数增长率 |
| [output/row-rank-field.md](output/row-rank-field.md) | 秩修正的增广投影、真实源配对及完整场误差 |
| [output/scalar-rank-pilot.md](output/scalar-rank-pilot.md) | 保留全部普通次数的秩修正剖面之有限主项与范数下界 |
| [output/spin-shell-cost.md](output/spin-shell-cost.md) | 随自旋变化的壳区、完整源熵与 floor(7a/10) 次数 |
| [output/spin-shell-rank.md](output/spin-shell-rank.md) | 新壳区的兼容平方根修正及 a ≥ 5000 的有限预算 |
| [output/spin-shell-field.md](output/spin-shell-field.md) | 新壳区的增广投影与两分母源近似的完整场误差 |
| [output/spin-shell-thermal.md](output/spin-shell-thermal.md) | 两类普通矩与秩修正剖面的真实热配对及逆能量下界 |
| [output/row-response-quantitative.md](output/row-response-quantitative.md) | 实际逆响应的有符号频率测度与可检验容量下界 |
| [output/spin-shell-angular.md](output/spin-shell-angular.md) | 固定非零自旋行时，对任意标量壳修正统一成立的能量下界 |
| [output/spin-shell-thermal-lift.md](output/spin-shell-thermal-lift.md) | 指定热矩投影修正的精确成本率及加权最优问题 |
| [output/weighted-thermal-correction.md](output/weighted-thermal-correction.md) | 保留全部普通矩及平方根矩、以指数衰减成本消除实际热矩的显式加权修正 |
| [output/weighted-angular-correction.md](output/weighted-angular-correction.md) | 保留全部纯能量配对及普通矩的平衡自旋修正，同时消除两个实际缺陷 |
| [output/weighted-row-cost.md](output/weighted-row-cost.md) | 加权多项式对偶与可达到的饱和剖面，普通矩次数提高至 floor(0.84a) |
| [output/weighted-rank-cost.md](output/weighted-rank-cost.md) | 平方根切口估计保留相同加权指数，实现 floor(0.84a) 阶普通矩加秩约束 |
| [output/finite-row-replacement.md](output/finite-row-replacement.md) | 任意有限行替换仍保留其余指定 Legendre 行的逆能量障碍 |
| [output/bounded-row-replacement.md](output/bounded-row-replacement.md) | 任意自旋尺度下有界行数替换的统一能量下界及行数增长必要性 |
| [output/weighted-optimizer.md](output/weighted-optimizer.md) | 最优符号剖面的唯一性、实际标量源的完整交替根与有限认证公式 |
| [output/weighted-thermal-dual.md](output/weighted-thermal-dual.md) | 新加权剖面的实际热残差界，以及 floor(0.72a) 阶普通矩加平方根和热矩 |
| [output/weighted-angular-matrix.md](output/weighted-angular-matrix.md) | 精确自旋与径向矩阵，以及约 a^(1/4) 个角向零模的可承担修正 |
| [output/weighted-angular-transfer.md](output/weighted-angular-transfer.md) | 新加权剖面同时匹配普通矩、秩、热矩与 R² log a = o(a) 个角向方程 |
| [output/two-thermal-correction.md](output/two-thermal-correction.md) | 两个热窗的带符号协方差矩阵、公共值一热矩及与增长角向族的联合构造 |
| [output/weighted-angular-energy.md](output/weighted-angular-energy.md) | 角向修正保持的径向能量下界、实际热残差公式及尚缺的逆算子压缩估计 |
| [output/weighted-direct-field.md](output/weighted-direct-field.md) | 新加权剖面的完整直接场上界，以及当前逐项绝对值估计的精确局限 |
| [output/three-thermal-correction.md](output/three-thermal-correction.md) | 任意固定热窗数的精确修补、矩阵退化控制及非定量增长族 |
| [output/thermal-completeness.md](output/thermal-completeness.md) | 有能隙紧测度的全部热窗分类，以及固定尺度匹配成本发散 |
| [output/sublinear-output-field.md](output/sublinear-output-field.md) | 线性普通矩匹配使全部次线性输出能区的实际直接场超指数衰减 |
| [output/constrained-frame-transfer.md](output/constrained-frame-transfer.md) | 真实伴随系数的固定子空间逼近，以及保留尖点谱的商空间逆能量判据 |
| [output/quantitative-thermal-family.md](output/quantitative-thermal-family.md) | 预定 floor(log log a) 个公共热窗的统一矩阵估计与负成本率 |
| [output/thermal-separator.md](output/thermal-separator.md) | 任意固定余量上限的有限热窗分离证书及可计算阶数界 |
| [work/linear-output-field.md](work/linear-output-field.md) | 明确的小比例线性能区内，实际完整直接场的严格指数界 |
| [work/linear-spin-coefficient.md](work/linear-spin-coefficient.md) | 小比例线性自旋的真实伴随原始列逼近及其归一化限制 |
| [output/riesz-residual.md](output/riesz-residual.md) | 实际 Riesz 剖面的遗漏矩、有限全自旋尾界及验证能量下界 |
| [output/riesz-threshold.md](output/riesz-threshold.md) | 值为一的热窗口、真实阈值能量恒等式与自旋平衡修正限制 |
| [output/growing-compact-window.md](output/growing-compact-window.md) | 增长阶紧窗的源与尾部精确指数，以及基准能量和远尾预算的不同要求 |
| [output/moment-threshold.md](output/moment-threshold.md) | 保持物理矩的精确阈值修补、实际成本判据及自旋抵消方案 |
| [output/protection-geometry.md](output/protection-geometry.md) | 任意有界保护形状在原全局能量证书中的精确优化与黄金阈值 |
| [output/shell-optimizer.md](output/shell-optimizer.md) | 含阈值和能量的完整壳层优化、投影刻画与原始／对偶差证书 |
| [output/operator-compression.md](output/operator-compression.md) | 完整算子的有限秩压缩、阈值误差及可行／排除证书 |
| [output/concentration-transfer.md](output/concentration-transfer.md) | 完整壳层的危险谱方向数界与 Hankel 集中理论的适用范围 |
| [output/moving-shell-moment.md](output/moving-shell-moment.md) | 移动与合并壳层形状的统一障碍，以及变号复杂度的必要增长 |
| [output/finite-crossing-limit.md](output/finite-crossing-limit.md) | 固定有限模取值约束的大尺度限制与极限次序 |
| [output/finite-shell-moment.md](output/finite-shell-moment.md) | 显式有符号壳层插值、精确矩匹配及下一见证障碍 |
| [output/fixed-spin-gram.md](output/fixed-spin-gram.md) | 单个固定非零输出自旋、正 Taylor 阶的增长 Gram 下界及归一化子空间逼近 |
| [work/joint-spin-gram.md](work/joint-spin-gram.md) | 两个固定输出自旋的联合 Gram 估计，阶数取 floor(a^(1/3)) |
| [work/weighted-residual-probe.md](work/weighted-residual-probe.md) | 普通标量加权优化器的有符号固定热残差 |
| [work/augmented-weighted-optimizer.md](work/augmented-weighted-optimizer.md) | 含平方根矩的标量优化器交替结构及源量级热残差 |
| [work/nonzero-weighted-optimizer.md](work/nonzero-weighted-optimizer.md) | 非零输入自旋行 0 < \(\lvert J\rvert\) ≤ 2a/25 的完整交替结构 |
| [work/subturning-thermal-derivative.md](work/subturning-thermal-derivative.md) | 热窗整延拓的高阶导数正性及单独保留的物理截断缺陷 |
| [work/far-spin-thermal-residual.md](work/far-spin-thermal-residual.md) | 远输入自旋行 2a/25 ≤ \(\lvert J\rvert\) ≤ a/10 的直接热配对上界 |
| [work/STATUS.md](work/STATUS.md) | 持久状态、复核及后续研究入口 |

任务登记、启动提示词和运行记录由 [research-task 控制平面](https://github.com/ACACIA0047/research-task/blob/main/log/atlas-batch-3.0.md)管理。

## 目录

* `input/`：题目界定、既有研究的导读、固定来源和必要程序。共同解析基础与形式化成果直接引用同仓库的 lean-2。
* `work/`：推导、路线判断、独立复核、历史算术重跑及可接续的状态记录。
* `output/`：本次探索的数学结果、必要的可复现计算源码和结果；入口为 `RESULT.md`。

目录结构可按实际需要调整。
