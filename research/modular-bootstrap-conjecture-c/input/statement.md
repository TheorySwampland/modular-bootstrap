# Conjecture C

本文件是 reference 仓库 `modular-bootstrap` 原始题面的中文整理。[原始 LaTeX](source/notes/conjectures/conjectures.tex)第 1、3 节的约定与定义及第 4 节的 conjecture C 是权威题面；本文件若与原文不一致，以原文为准并纠正本文件。题面权威性不预设猜想为真。

## 谱类

取实数 \(c>1\)，\(c_L=c_R=c\)，总中心荷为 \(2c\)。对上半平面 \(\mathbb H\) 中的 \(\tau\)，令 \(q=e^{2\pi i\tau}\)，\(\eta\) 为 Dedekind eta 函数，并定义

\[
\chi_0^{(c)}(\tau)=\frac{q^{-(c-1)/24}(1-q)}{\eta(\tau)},\qquad
\chi_h^{(c)}(\tau)=\frac{q^{h-(c-1)/24}}{\eta(\tau)}\quad(h>0).
\]

\(\mathcal T_c\) 由下列 partition functions 构成：

\[
Z(\tau,\bar\tau)=|\chi_0^{(c)}(\tau)|^2+
\sum_a d_a\chi_{h_a}^{(c)}(\tau)\overline{\chi_{\bar h_a}^{(c)}(\tau)}.
\]

其中真空唯一，所有互异非真空权重对满足 \(h_a,\bar h_a>0\)、\(d_a\in\mathbb Z_{>0}\)，并满足：

* 任意有限 \(D\) 下，\(h_a+\bar h_a\le D\) 的权重对只有有限个。
* 对每个 \(y>0\)，\(\sum_a d_a e^{-2\pi y(h_a+\bar h_a)}<\infty\)。
* 对每个 \(\tau\in\mathbb H\)，具有完整的 \(S,T\) 模不变性，即 \(Z(-1/\tau,-1/\bar\tau)=Z(\tau,\bar\tau)\) 及 \(Z(\tau+1,\bar\tau+1)=Z(\tau,\bar\tau)\)。

这是 bosonic、无 gravitational anomaly 的完整 torus 谱类，不假定 parity。\(T\) 不变性要求整数自旋 \(J=h-\bar h\)，不要求维度 \(\Delta=h+\bar h\) 为整数。整数自旋与虚轴 crossing 不能替代全上半平面的模不变性。本题不额外要求 OPE、高 genus 一致性或实际 CFT 实现。

## 渐近目标

定义

\[
\Delta_1(Z)=\min_a(h_a+\bar h_a),\qquad
G_{\mathrm{torus}}(c)=\sup\bigl(\{0\}\cup\{\Delta_1(Z):Z\in\mathcal T_c\}\bigr).
\]

空谱类采用零约定，不假定 supremum 取得，也不假定每个充分大的实数 \(c\) 都存在可容许谱。conjecture C 为

\[
\limsup_{c\to\infty}\frac{G_{\mathrm{torus}}(c)}{c}\le\frac1{12}.
\]

等价地，对每个 \(\varepsilon>0\)，存在 \(C_\varepsilon>1\)，使每个实数 \(c\ge C_\varepsilon\) 和每个 \(Z\in\mathcal T_c\) 都有

\[
\Delta_1(Z)\le(1/12+\varepsilon)c.
\]

完整反例需要固定 \(\varepsilon>0\)、无界序列 \(c_n\to\infty\) 和 \(Z_n\in\mathcal T_{c_n}\)，满足 \(\Delta_1(Z_n)>(1/12+\varepsilon)c_n\)。单个有限 \(c\) 上的偏离、随 \(c\) 消失的裕量、连续谱或非整数重数都不够。

本任务不要求 conjecture C-sharp 的 \(1/12\) 饱和序列，也不要求精确无质量 BTZ 态。
