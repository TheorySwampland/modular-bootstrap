# 旧研究结果

[旧 unit 结果总览](../../modular-bootstrap-kappa-bound/output/RESULT.md) 记录已完成的证明、计算与复核；版本见 [输入说明](README.md#prior-unit)。以下沿用原记录中的证据状态。

## 适用范围

旧 unit 优化的是某个中心荷子列上的 gap 下界，本题要求整段 κ、所有充分大实数 a 和精确 gap。旧存在性结果须核对这些量词的衔接；对全部可容许谱成立的旧上界仍适用。旧文档的 \(E\) 对应本题的 \(\widehat E\)，不是圆柱能量。

## 可复用结论

| 结论 | 证据与假设 | 适用范围 |
| --- | --- | --- |
| 存在固定整数 \(M>100\)，对所有充分大整数 n，在 \(c=12Mn+1\) 有精确 gap \((M+1)n\) | Lean 的 [公开定理](https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-2/output/ConjectureD/Counterexample.lean) 与 [谱定义](https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-2/output/ConjectureD/Contract.lean) | 子列上的小正参数基线，不能单独推出本题完整存在区间 |
| 黄金值 \(\kappa_g=(5\sqrt5-11)/2\approx0.09016994374947424\) | [rate](../../modular-bootstrap-kappa-bound/output/rate.md) 与 [feasibility audit](../../modular-bootstrap-kappa-bound/work/feasibility-audit.md)；依赖 canonical completion、all-spin 算术界、Gram 正性、矩形逆界、shaped 定量估计及 prescribed-count 求积 | 旧问题的条件性下界；迁移至本题须保留解析前提并衔接全实数量词 |
| \(\kappa_*\le K_{\rm HMR}\approx0.411209376108679245\) | [普适界](../../modular-bootstrap-kappa-bound/output/universal-bound.md) 与 [复核](../../modular-bootstrap-kappa-bound/work/universal-review.md)；移植 HMR 解析 functional theorem，使用局部有限、正性与所有温度热收敛 | 覆盖完整谱类，不依赖 MWK 构造、OPE 或 higher genus |
| \(\kappa_*\le1\) | [热界证明](../../modular-bootstrap-kappa-bound/output/thermal-bound.md) | 较弱但不依赖 HMR 特殊函数定理的普适界 |
| full/even/Schur inverse 的 sharp 指数率为 \(8\pi\)，指定 uniform repair 范数须 \(q\ge4\pi\) | [inverse rate](../../modular-bootstrap-kappa-bound/output/inverse-rate.md) 与 [复核](../../modular-bootstrap-kappa-bound/work/inverse-review.md)；保留 inherited upper estimate 等前提 | 约束指定算子与范数，不能充当 κ 的普适上界 |
| 任意保护形状不能改善原 global-energy/minimum-vacuum 证书的黄金阈值 | [保护区域证明](../../modular-bootstrap-kappa-bound/output/protection-geometry.md)；固定 canonical kernel 与源 | 限制这类证书优化，不排除新源、新机制或不同空间估计 |

## 进展与缺口

旧 unit 还给出 [full S/T 相对修补 duality](../../modular-bootstrap-kappa-bound/output/relative-duality.md)、[受约束空间转移](../../modular-bootstrap-kappa-bound/output/constrained-frame-transfer.md) 与 [固定自旋 Gram 估计](../../modular-bootstrap-kappa-bound/output/fixed-spin-gram.md)。后期结果扩大了可匹配的热窗与角向族，并在小比例能区控制直接场。

这些结果未同时控制完整逆响应、真实阈值、全部比例能区与正整数离散谱完成。因此旧 unit 自身没有扩大 κ 区间，也没有证明 \(\kappa=1/10\) 可行。上游此后的条件性进展另见 [reference 评估](reference-assessment.md)。
