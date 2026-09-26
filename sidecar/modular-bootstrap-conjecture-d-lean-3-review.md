# Gap 与 BTZ 熵形式化核验

核验日期为 2026-09-26。项目为 [research/modular-bootstrap-conjecture-d-lean-3/output/](../research/modular-bootstrap-conjecture-d-lean-3/output/README.md)，数学来源为 upstream 提交 `9116027bf2876591a0283459e8a1dd0d26270f43`。本记录对应当前实参数公开声明、构建和公理审计。

## 结论

Theorem 2.2 两部分与 Proposition 2.3 已完成 Lean 形式化。参数域是每个充分大的实数 \(a\)，中心荷为 \(c=12a+1\)。最终定理没有额外构造或解析前提，实际公理仅为 `propext`、`Classical.choice`、`Quot.sound`。正式项目没有 `sorry` 或额外 CAS 公理。

| 原文目标 | Lean 声明 | 核对内容 |
| --- | --- | --- |
| Theorem 2.2(i) | `ConjectureD.proportionalGapFamilyExists` | 固定实数小比例 \(\kappa>0\)，全部充分大实数 \(a\)，精确 gap 和实变量维数比极限 |
| Theorem 2.2(ii) | `ConjectureD.fixedGapFamilyExists` | 任意固定 \(\delta\ge0\)，全部充分大实数 \(a\)，精确 shifted gap 及两个极限 |
| Theorem 2.2 | `ConjectureD.gap_families` | 两部分合并陈述 |
| Proposition 2.3 | `BTZEntropy.smoothBTZEntropy_fixedGap` | 同一固定 gap 谱族的两条 gap 极限，以及每个平滑核和有限阶的完整态计数正性、紧能量比区间一致余项 |
| 固定 cutoff 强结论 | `BTZEntropy.smoothBTZFamily_fixedCutoff`、`smoothBTZFamily_exists` | 对 \(\delta\in[0,B)\) 与实际非空可容许选择类一致 |

## 数学对应

`PureAdmissible` 描述原文谱类：唯一重数一真空模，非真空 pure 权重下界、整数自旋、正整数重数、按重数的局部有限性、所有正参数的热收敛和完整 S/T 模不变性。构造选择单位标量首能级，给出主定理的存在性见证。

熵的平滑核类是非空的归一化非负 \(C_c^\infty\) 函数类，使用 `ContDiff ℝ ∞`。完整计数包括全部自旋、左右 Virasoro descendant 和独立真空模，并排除真空 level-one null state。计数正性保留在公开展开性质中。

BTZ 系数先由指定振幅的有限 Taylor–Gaussian 鞍点算法和形式对数定义，再证明真实逆 Laplace 积分具有这些系数及每阶一致余项。精确 cylinder shift 与 \(c=12a+1\) 贯穿参考变换，能量中心为精确的 \(E=\lambda c\)。实际谱族在核与阶数之前选择。

核验对象是 §2 中 Theorem 2.2 与 Proposition 2.3 的主陈述。正文中的任意首能级自旋和重数自由度、Gaussian 核、正比例 gap 的熵以及 sharp window 加强结论，没有对应的独立交付定理。Appendix F 的闭式微分算子和通用递推也没有另行写成 Lean 等式；主命题的系数通过同一实际 BTZ 积分的全阶渐近展开识别。

固定 cutoff 的真实初始化、尾部单元、永久谱和可容许选择类连接到整数参考计数；完整自旋比较再连接到真实 BTZ 计数。全部谱族门槛、比较门槛和余项量词均采用实参数。

## 验证

在项目 `output/` 目录执行：

```sh
lake build
lake env lean Audit.lean
lake env lean GapAudit.lean
lake env lean EntropyAudit.lean
```

四项检查全部成功。默认两库构建共 5725 个任务，复用有效缓存；三个审计入口覆盖公开命题、实际接口与最终公理。此次验证没有另行执行洁净全量重建或空环境内核重放。

工具链为 Lean `v4.34.0`，mathlib 为 `5ed2965256430c3649e86755f9576b54eca72435`。独立分发所需源码、vendor 许可证、依赖配置和恢复说明位于项目内。完整展开说明见 [Gap 核验指南](../research/modular-bootstrap-conjecture-d-lean-3/output/HUMAN-REVIEW.md) 与 [熵核验指南](../research/modular-bootstrap-conjecture-d-lean-3/output/ENTROPY-REVIEW.md)，当前来源快照见 [source-map.md](../research/modular-bootstrap-conjecture-d-lean-3/input/source-map.md)。

## 交付完整性

当前 17 份论文源文件与采用提交逐字节一致，核验时远端 main 也指向该提交。正式项目 `output/` 的 1645 个 Lean 源模块均位于公开入口与审计的依赖闭包，所有本地 import 均有源码；Markdown 链接与论文 include 均可解析，正式项目没有指向研究单元外的源码依赖。可复用的额外证明在 [draft/lean](../research/modular-bootstrap-conjecture-d-lean-3/draft/README.md) 的独立补充工程中维护，单向引用正式项目。

本机缓存中没有源码已不存在的模块产物，也没有 `.DS_Store`。`.lake/` 仅承担可再生成的构建缓存和本机依赖配置；交付源码保留必要的第三方许可证、适配补丁及来源信息。
