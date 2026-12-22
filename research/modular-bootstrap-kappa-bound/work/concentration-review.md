# 典范壳层集中估计的独立复核

复核日期：2026-09-22。完整阅读[待审论证](../output/concentration-transfer.md)，并核对[尖锐逆算子定理](../output/inverse-rate.md)、[round 16](../input/source/round-16/analysis.md)、[原始低频核](https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-2/input/source/common/low-band-kernel.md)及明确的[全局核常数](../input/source/reference/research/conjecture-d/exact-levels/2026-09-14-first-three/parameters/frozen/global-inverse-constants.md)。另由独立子审查直接核对两篇原始 Hankel 集中文献。

## 结论

核心分析通过：在继承的对称核、正性和可逆性前提下，全自旋 Hilbert–Schmidt 估计、壳层补偿提升、有限秩计数及逆能量分裂均成立。它们给出有限数量的实际危险谱方向及条件性的能量控制，没有建立允许的点态谱预算能完成那些投影匹配。

**最终复核通过。** 审查所要求的尺度范围已落实：式 (1) 明确 \(C\ge1\)；文献式 (2) 明确 \(b\ge0,r\ge1\)；标量显式逆界明确 \(B\ge1000\)；有限秩 \(O(C^2)\) 明确要求固定误差或 \(\log(1/\delta)=O(C)\)。新增式 (8b) 将独立算子压缩定理的误差和秩界正确代入计数，不再仅作为未来条件性路线。

## 全自旋核积分

原始全局常数文档的 (GI5) 给出 \(D_0=345895983\) 及
\[
|\mathcal R_{jJ}(e,E)|
\le D_0(1+\log L)\sqrt{eE}
\]
于物理输入 \(E\le L\)、\(L\ge2\)，包括继续的 Kloosterman 项、正负自旋及标量秩一项。取 \(L=2C\) 适用于整个 \(\Omega_C\)，因为该形状区域的能量小于 \(2C\)。常数既未删除算术项，也未把标量阈值原子插入 Hilbert 空间。

(GI6) 及尖锐逆定理的累计矩界给出
\[
\int_{\Omega_C}E\,d\omega\le N(2C)\le12C^2.
\]
因此双积分直接分离为两个有限的一阶能量矩，
\[
\|\mathcal R_C\|_{\rm HS}^2
\le D_0^2(1+\log(2C))^2
\left(\int_{\Omega_C}E\,d\omega\right)^2
\le144D_0^2C^4(1+\log(2C))^2.
\]
标量参考测度 \(dE/E\) 在零端点的无限质量没有被当作有限质量；核的 \(eE\) 平方因子正是可积性的原因。其他自旋的边界奇点已由同一个累计矩估计覆盖。

形状空间中的 \(|J|<2C\) 及上界 \(C+J^2/(4C)\) 正确；\(|J|=2C\) 只给零长度区间，不增加 Hilbert 自旋行。正算子 \(P_C=I+\mathcal R_C\) 是恒等加紧自伴算子，故阈值 \(\varepsilon<1\) 以下的本征值离散且有限。对应的 \(\mathcal R_C\) 本征值小于 \(-(1-\varepsilon)\)，以平方奇异值和计数正好得到式 (7)。即使 \(\varepsilon\) 指数变小，分母 \((1-\varepsilon)^2\) 仍有统一正下界。

## 壳层提升方向

令
\[
T\eta=(-P_B^{-1}K\eta,\eta).
\]
直接块乘法给出
\[
P_CT\eta=(0,S_{B,C}\eta),\qquad
\langle T\eta,P_CT\eta\rangle
=\langle\eta,S_{B,C}\eta\rangle.
\]
因此 \(T\) 单射，且 \(\|T\eta\|\ge\|\eta\|\)。任何在壳层上满足
\[
\langle\eta,S\eta\rangle<\varepsilon\|\eta\|^2
\]
的子空间，其像满足同一方向的全空间 Rayleigh 上界：
\[
\langle T\eta,P_CT\eta\rangle
<\varepsilon\|\eta\|^2
\le\varepsilon\|T\eta\|^2.
\]
于是 \(N_\varepsilon(S)\le N_\varepsilon(P_C)\)。这一步不需要给 \(T\) 的算子范数上界；很大的 \(P_B^{-1}\) 不进入本征值数量。

\(S=I_A+\) 紧自伴算子也得到核查：\(K\) 是全 Hilbert–Schmidt 核的非对角压缩，\(K^*P_B^{-1}K\) 在固定切点有界且紧。若 \(P_C\ge\underline m_CI\)，同一恒等式还给出 \(S\ge\underline m_CI\)，方向无误。

## 有限秩细化

若 \(\operatorname{rank}F_C=r\)、\(\|\mathcal R_C-F_C\|\le\delta<1\)，则 \(\ker F_C\) 的余维至多 \(r\)。在该核上
\[
\langle f,P_Cf\rangle
=\|f\|^2+\langle f,(\mathcal R_C-F_C)f\rangle
\ge(1-\delta)\|f\|^2.
\]
这里左侧为实数，且误差的模不超过 \(\delta\|f\|^2\)。不需要 \(F_C\) 自伴。若 \(P_C\) 有超过 \(r\) 个低于 \(\varepsilon<1-\delta\) 的谱方向，其子空间与 \(\ker F_C\) 有非零交集，立即矛盾。结合上一节即可得到壳层计数式 (8a)。

这个论证使用的是完整算子范数误差。单独的 Hilbert–Schmidt 大小界不提供给定低秩近似误差，也不提供 Taylor 近似次数。任何 \(O(C^2)\) 结论必须另外使用[完整核解析压缩](../output/operator-compression.md)所给的近似定理及其明确容差范围；本复核只核对从那类范数前提到本征值数量的推论。

若一般阶数为 \(O(C+\log(1/\delta))\)、行数为 \(O(C)\)，一般秩量级是 \(O(C[C+\log(1/\delta)])\)。固定 \(\delta\)，或 \(\delta=e^{-qC}\) 且 \(q>0\) 固定，都给 \(O(C^2)\)。特别地，计数所有低于 \(1/2\) 的模式只需某个固定 \(\delta<1/2\)，无需指数精度，也无需经过 Schur 补误差放大。最终稿新增式 (8b) 采用伴随压缩定理的
\[
\tau_N=\frac{\sqrt{1+2D\log(2D)}}{999}
e^{12700D}1000^{-N},\qquad
\operatorname{rank}F_N\le(2D+1)(N+1),\quad D=2C.
\]
选取 \(\tau_N\le1/4\) 可使 \(N=O(C)\)，从而对全部 \(0<\varepsilon\le1/2\) 得到 \((4C+1)(N+1)=O(C^2)\)。这一代入和常数已经核对，未多算一次自伴化所需的秩因子。

## 能量分裂及所需投影

因为 \(S\) 正可逆，谱投影
\[
\Pi_\varepsilon=\mathbf1_{(0,\varepsilon)}(S)
\]
与 \(S^{-1}\) 交换，且不存在零谱贡献。坏谱块上 \(S^{-1}\le\underline m_C^{-1}\)，补块上 \(S^{-1}\le\varepsilon^{-1}\)，交叉项为零，故式 (9) 精确成立。

对 \(h=r-g\)，所谓匹配危险模式意味着实际的
\[
\Pi_\varepsilon(r-g)=0;
\]
等价地，匹配该实际有限谱空间中一组完整正交基的所有矩。数量上界不能把随便选取的同数量热窗、取值约束或近似特征向量变成这组投影。若只证明某个近似基上的矩，需要另估子空间误差及它作用于 \(r-g\) 的范数。

若实际投影误差满足 \(\|\Pi_\varepsilon(r-g)\|\le d\)，坏块代价至多 \(d^2/\underline m_C\)；好块仍需估计 \(\|(I-\Pi_\varepsilon)(r-g)\|\)。已知 \(e^{-50.6C}\) 下界来自既有充分大切点定理，尖锐率形式也仅在继承的分析前提下有效。没有把计数界误作最小本征值下界。

## 原始文献范围

独立子审查直接检查 [Abreu–Bandeira，arXiv:1111.6963v1](https://arxiv.org/pdf/1111.6963v1) 的 Lemma 1、Proposition 1 及式 (21)、(26)。固定阶 \(\alpha>-1/2\)、固定有限区间并 \(S\) 的条件及平移一致性归属正确。带 \(\log r\) 的下界是大区间尺度估计；写成 \(r\ge1\) 可避免小 \(r\) 歧义。它不提供随阶数增长的一致控制。

[Boulsane–Karoui，arXiv:1701.04622v1](https://arxiv.org/pdf/1701.04622v1) 的 Theorem 5、Corollary 1 及式 (50)、(55)–(56) 确实支持稿件写出的阶数单调性和 \(\alpha\ge1/2\) 的上尾估计，没有提供本问题需要的逆谱界。其另一 Proposition 3 的额外假设未被误用。

有限 Hankel 归一化可直接核对：
\[
c(H_c^\alpha)^2(x,z)
=c^2\sqrt{xz}\int_0^1
yJ_\alpha(cxy)J_\alpha(czy)\,dy
=\sqrt{xz}\int_0^c
tJ_\alpha(xt)J_\alpha(zt)\,dt.
\]
因此 \(c\) 因子正确。式 (4) 的标量计数不等式在 \(\lambda=t\) 处也保持方向。对签名压缩 \(A\)，平方只保留 \(A^2\) 的大小，丢失正负分支；文稿没有把集中特征值数量推成 \(I+A\) 小本征值的下界或源逆能量界。

## 对应关系的限制

辅助零阶 Hankel 空间与标量参考测度不同；真实标量的算术乘子传递带有明确的定义域和 Sobolev 损失。round 16 中的 \(e^{300\sqrt B}\) 上界适用于 \(B\ge1000\)，而其渐近 \(\Theta(\sqrt B)\) 与完整自旋的线性 \(B\) 指数率不是同一量级。因而更精确的标量 prolate 计数不会自动控制全部自旋 Schur 残余。

若某个假设的全局自伴压缩算子有酉的标量对角块，其收缩性确实迫使混合块为零；已有非零混合核排除这种最直接的全局酉识别。有限频段 Gram 正性也没有把分析映射变成等距映射。稿件保留这些障碍，没有把两个真实 Hankel 对象与壳层算子混同。

本复核没有使用数值扫描，也没有从有限矩阵实验推断谱数量、算子误差或可行谱。
