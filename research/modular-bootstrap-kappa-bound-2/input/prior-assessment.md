# 旧 unit 评估

核对日期：2026-09-29。旧 unit 为 `research/modular-bootstrap-kappa-bound/`，其最近一次变更提交为 `a8130c432b65cf1443a37768260c45b3c5257142`，本地证据固定在仓库提交 `42e01cd7e1eac08bfd5422edbc92533d0ee07f73`。来源和逐文件 SHA-256 见 [清单](prior/manifest.json)，原始证据与所引用的同仓库数学依赖位于 [压缩包](prior/evidence.tar.gz)。不假设该本地提交已推送到远端。

已分别核对旧 unit 的 `output/RESULT.md`、`work/STATUS.md`、题面、输入说明、下列关键推导及既有复核记录。初始化期间没有运行旧研究程序，也没有重新证明这些结论；“已复核”描述旧记录中的证据状态。

## 可复用结论

旧 unit 优化的是某个中心荷子列上 gap 下界的能力；本题采用 [上游目标](upstream/research/conjecture-d/kappa-theorem-goal-2026-09-26.md) 的整段 κ、所有充分大实数 a 与精确 gap 等式。这两个优化量不能同名混用。旧存在性结果须另核对量词衔接；旧普适谱上界仍约束本题。

| 结论 | 证据与假设 | 对本题的意义 |
| --- | --- | --- |
| 存在一个固定整数 \(M>100\)，对所有充分大整数 n，在 \(c=12Mn+1\) 有精确 gap \((M+1)n\) | 旧 RESULT 采用的 lean-2 存在性输入；其 theorem、contract 及源码依赖随包保留 | 旧子列问题的小正参数存在性基线；不单独给出本题整段 κ／所有充分大实数 a 的下界。本次没有重跑 Lean |
| \(\kappa_g=(5\sqrt5-11)/2\approx0.09016994374947424\) 是旧问题的条件性下界基准 | `output/rate.md`、`work/feasibility-audit.md`，依赖 canonical completion、all-spin 算术界、Gram 正性、矩形逆界、shaped 定量估计及 prescribed-count 求积 | 旧记录的中心荷族不能直接替代本题的全实数量词；黄金方案须保留解析前提并完成该衔接。当前更高的条件性基准见上游评估 |
| \(\kappa_*\le K_{\rm HMR}\approx0.411209376108679245\) | `output/universal-bound.md`、`work/universal-review.md`，移植 HMR 已发表的解析 functional theorem；局部有限、正性及所有温度热收敛用于交换求和与轮廓积分 | 覆盖上游完整谱类；不依赖 MWK 构造、OPE 或 higher genus |
| 较弱的 \(\kappa_*\le1\) | `output/thermal-bound.md`，直接由谱条件证明 | 可独立于 HMR 特殊函数定理及旧修补框架使用 |
| 旧 full/even/Schur inverse 的 sharp 指数率为 \(8\pi\)，指定 uniform repair 范数的系数须 \(q\ge4\pi\) | `output/inverse-rate.md` 与 `work/inverse-review.md`；完整等式保留其列明的 inherited upper estimate 等前提 | 约束特定对象与范数；不等于 κ 的普适上界 |
| 指定源下任意保护形状也不能改善原 global-energy/minimum-vacuum 证书的黄金阈值 | `output/protection-geometry.md`、相关复核；沿用 canonical kernel 与固定源 | 排除继续只调保护形状的这类证书优化，不排除新源、新机制或不同的空间估计 |

HMR 常数的精确定义为

\[
(2r-1)\mathbf K(r)^2=\pi^2/2,\quad 1/2<r<1,\qquad
K_{\rm HMR}=\left[\mathbf K(1-r)/\mathbf K(r)\right]^2,
\]

其中 \(\mathbf K(m)=\int_0^{\pi/2}(1-m\sin^2\theta)^{-1/2}d\theta\) 使用 elliptic parameter。相应 \(\Delta_1/c\) 斜率为 \((1+K_{\rm HMR})/12\)。不把近似倒数或数值外推换成精确常数。

## 研究进展与缺口

旧 unit 已得到 full S/T 相对修补的 duality／minimax、增长矩族的低成本匹配、有限自旋／标量修补的能量障碍，以及保留真实符号抵消的空间转移表达式。后期结果扩大了可匹配的热窗与角向族，并在小比例能区控制直接场。它们仍未同时控制完整逆响应、真实阈值、全部比例能区与正整数离散谱完成。因此该旧 unit 自身的 κ 区间没有改变，尤其没有证明 \(\kappa=1/10\) 可行。这不是对当前上游的判断：2026-09-28 更新另在 P1–P4 下给出了覆盖至 0.142351 的完整区间。

`output/RESULT.md` 与 STATUS 顶部注明 Batch 3.0 研究运行完成、最优 κ 未解决。工作日志后段保留的活动任务与继续旧路线的安排是历史记录，不是本 unit 的研究指令。各局部证明原有适用范围和条件保留，不因设计初始化升级为无条件定理。

## 本轮使用方式

可直接复用可信且匹配假设的旧结论，包括普适约束、存在性基线和能够帮助排除重复工作的障碍。新的主线应回答 Theorem 2.2(i) 在全部谱类上的最优存在范围，并主动发展不同于旧构造优化的机制。旧方法尚未完成的计算、矩阵或修补任务不是默认待办清单。
