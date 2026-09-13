# Conjecture D

本文件整理[原始 LaTeX](source/notes/conjectures/conjectures.tex)第 1、3、5 节，权威题面仍以原文为准。

## Torus 谱类

取实数 \(c>1\)，\(c_L=c_R=c\)，总中心荷为 \(2c\)。令 \(\Delta=h+\bar h\)、\(J=h-\bar h\)。对上半平面 \(\mathbb H\) 中的 \(\tau\)，令 \(q=e^{2\pi i\tau}\)，\(\eta\) 为 Dedekind eta 函数，并定义

\[
\chi_0^{(c)}(\tau)=\frac{q^{-(c-1)/24}(1-q)}{\eta(\tau)},\qquad
\chi_h^{(c)}(\tau)=\frac{q^{h-(c-1)/24}}{\eta(\tau)}\quad(h>0).
\]

\(\mathcal T_c\) 由下列 partition functions 构成：

\[
Z(\tau,\bar\tau)=|\chi_0^{(c)}(\tau)|^2+
\sum_a d_a\chi_{h_a}^{(c)}(\tau)\overline{\chi_{\bar h_a}^{(c)}(\tau)}.
\]

真空唯一、重数为一。所有互异非真空权重对满足 \(h_a,\bar h_a>0\)、\(d_a\in\mathbb Z_{>0}\)，并满足：

* 任意有限 \(D\) 下，\(h_a+\bar h_a\le D\) 的权重对只有有限个。
* 对每个 \(y>0\)，\(\sum_a d_a e^{-2\pi y(h_a+\bar h_a)}<\infty\)。
* 对每个 \(\tau\in\mathbb H\)，具有完整的 \(S,T\) 模不变性，即 \(Z(-1/\tau,-1/\bar\tau)=Z(\tau,\bar\tau)\) 及 \(Z(\tau+1,\bar\tau+1)=Z(\tau,\bar\tau)\)。

这是 bosonic、无 gravitational anomaly 的完整 torus 谱类，不假定 parity。\(T\) 不变性要求整数自旋 \(J\)，不要求维度 \(\Delta\) 为整数。整数自旋与虚轴 crossing 不能替代全上半平面的模不变性。本题不额外要求 OPE、高 genus 一致性或实际 CFT 实现。

## Pure 谱类

令 \(a_c=(c-1)/12\)、\(\xi_c=(c-1)/24=a_c/2\)，定义

\[
\mathcal T_c^{\mathrm{pure}}
=\{Z\in\mathcal T_c:h_a,\bar h_a\geq\xi_c\text{ 对每个非真空 primary }a\}.
\]

等价地，要求

\[
t_{\mathrm{gap}}(Z)=\inf_a(\Delta_a-|J_a|)
=2\inf_a\min(h_a,\bar h_a)\geq a_c.
\]

这是每个有限 \(c\)、所有自旋上的精确支持条件，包括随 \(c\) 增长的自旋；允许等号，twist 的 infimum 不必取得。只限制总维度比此条件弱。在 \(E=\Delta-a_c\) 坐标中，该条件为 \(E\geq|J|\)。

阈值使用 \((c-1)/24\)，不能替换成 \(c/24\) 或只要求渐近 twist 系数。真空模及其 boundary-graviton descendants 原样保留，不受非真空 primary 支持条件限制。

## 渐近目标

优化对象是维度谱隙，定义

\[
\Delta_1(Z)=\min_a(h_a+\bar h_a),\qquad
G_{\mathrm{pure}}(c)=\sup\bigl(\{0\}\cup\{\Delta_1(Z):Z\in\mathcal T_c^{\mathrm{pure}}\}\bigr).
\]

空谱类采用零约定，不假定 supremum 取得，也不假定每个充分大的实数 \(c\) 都存在可容许谱。conjecture D 为

\[
\limsup_{c\to\infty}\frac{G_{\mathrm{pure}}(c)}c\leq\frac1{12}.
\]

等价地，对每个 \(\varepsilon>0\)，存在 \(C_\varepsilon>1\)，使每个实数 \(c\geq C_\varepsilon\) 和每个 \(Z\in\mathcal T_c^{\mathrm{pure}}\) 都有

\[
\Delta_1(Z)\leq(1/12+\varepsilon)c.
\]

完整反例需要固定 \(\varepsilon>0\)、无界序列 \(c_n\to\infty\) 和 \(Z_n\in\mathcal T_{c_n}^{\mathrm{pure}}\)，满足 \(\Delta_1(Z_n)>(1/12+\varepsilon)c_n\)。单个有限 \(c\) 上的偏离、随 \(c\) 消失的裕量、连续谱、非整数重数或任何不满足 pure 支持条件的 primary 都不够。

## 相关命题

\(\mathcal T_c^{\mathrm{pure}}\subseteq\mathcal T_c\)，故 C 蕴含 D；C 的反例不自动反驳 D。已知 twist-gap 上界或大自旋 twist 聚集也不能替代 D 的维度谱隙结论。

D 本身不包含存在性要求。若存在 \(C_0>1\)，使所有实数 \(c\geq C_0\) 都满足 \(\mathcal T_c^{\mathrm{pure}}=\varnothing\)，则 D 成立。

D-sharp 是 D 与无界中心荷序列上的 pure 谱饱和存在性之合取。由于每个 pure 谱都有 \(\Delta_1(Z)\geq(c-1)/12\)，在 D 成立时，无界谱序列的存在性已迫使 \(\Delta_1/c\to1/12\)。因此 D-sharp 等价于 D 加上任意大中心荷处 pure 谱类非空。原文所述早期 D 的存在性内容现归于 D-sharp。

本单元不承担 D-sharp 的额外目标，也不要求某个 scalar 精确处于 \(c/12\) 或 \((c-1)/12\)。
