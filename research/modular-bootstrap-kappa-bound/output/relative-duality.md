# 完整相对修补的精确对偶

本文给出固定参数下的完整 \(S,T\) 连续修补定理，以及继承离散化前提后的大尺度必要条件。它不扩大已证明的 κ 可行区间，也不把连续修补问题等同于全部正整数离散谱的优化。完整推导见 [研究记录](../work/relative-repair.md)，独立复核见 [复核记录](../work/relative-review.md)。

## 定义

固定 \(a>0\)、\(B>0\)、\(p\ge10\)，采用题面的整数自旋 pure 锥与

\[
\mathcal S(E,J)=\sqrt{E+J}+\sqrt{E-J},\quad
\Omega_B=\{E>0,\ E\ge|J|,\ \mathcal S(E,J)\le2\sqrt B\},\quad
X_B=\Omega_B^c.
\]

补集只在正能量 pure 锥内取。设

\[
d\omega_0=dE/E,\qquad d\omega_J=dE/\sqrt{E^2-J^2}\ (J\ne0),
\]

\[
H_{a,p,J}(E)=\frac{\epsilon}{(a+E+1)^p}
e^{2\pi\sqrt a\mathcal S(E,J)},\qquad
\epsilon=\frac1{2^{20}66^6}.
\]

令 \(\nu\) 为 \(\Omega_B\) 上有限实有符号普通测度，可含正能量边界原子，但没有零能量阈值原子。对 \(\tau=x+iy\)，写 \(\tau'=-1/\tau=x'+iy'\)，定义

\[
k_\tau(E,J)=\sqrt y\,e^{-2\pi yE+2\pi ixJ}
-\sqrt{y'}\,e^{-2\pi y'E+2\pi ix'J}.
\]

令 \(V\) 为 \(\Re k_\tau,\Im k_\tau\) 的有限实线性组合。实可测外部分子 \(r\) 可行，是指

\[
\int_{X_B}k_\tau r\,d\omega=-\int_{\Omega_B}k_\tau\,d\nu
\qquad(\tau\in\mathbb H).
\tag{1}
\]

记 \(D_{a,B,p}(\nu)=\inf_{r\text{ 可行}}\|r/H_{a,p}\|_\infty\)，其中范数为本质上确界；没有有限范数解时取 \(+\infty\)。这里优化完整外部输出，并允许它超出 canonical 紧支撑 seed 的像。

## 固定参数定理

对以上全部固定参数和源，

\[
\boxed{D_{a,B,p}(\nu)=
\sup_{\substack{v\in V\\\int_{X_B}|v|H_{a,p}d\omega>0}}
\frac{\left|\int_{\Omega_B}v\,d\nu\right|}
{\int_{X_B}|v|H_{a,p}d\omega}.}
\tag{2}
\]

当此值有限时，存在达到它的实可测 \(r\)。不主张有限线性组合达到对偶上确界。值为无穷时没有有限范数修补。

有限范数解的完整有符号测度 \(\rho=\nu+r\,d\omega|_{X_B}\) 在所有正温度下绝对热收敛，约化函数在整个上半平面满足 \(S,T\)，并且既不改变真空，也不增加阈值原子。这些是精确固定参数结论；正性、整数重数及离散性尚未得到。

**证明要点。** \(X_B\subset\{E>B\}\)，且所有 crossing 核属于 \(L^1(Hd\omega)\)。有限核组合若在外部几乎处处为零，则在每个整数自旋行的能量尾部为零；它是能量的整函数有限指数和，故也在源上恒为零，包括边界原子。因此 \(\ell(v)=-\int v\,d\nu\) 定义良好。实 Hahn–Banach 延拓和 σ 有限测度上的 \((L^1)^*=L^\infty\) 给出达到性，Hölder 给出反向界。热支配保证局部一致收敛，式 (1) 给出完整 \(S\)，整数自旋给出 \(T\)。详见复核记录的“Exact duality and attainment”与“Full modular function and absent atom”。

若继承的 canonical 局部修补定理在所选 \(B\) 上适用，其多项式外部界使式 (2) 有限。这只是每个固定参数的存在性；没有给出随 \(a,B\) 增长的统一小范数。

## 有限约束层次

在上半平面的某个可数稠密集合上枚举实、虚 crossing 约束。只保留前 \(N\) 个约束、但保留整个连续全自旋外部，所得最小值记作 \(D_N\)。每个 \(D_N\) 有有限达到解，且

\[
\boxed{D_N\uparrow D_{a,B,p}(\nu).}
\tag{3}
\]

有限维源泛函自动有界；若 \(\sup_ND_N<\infty\)，共同有界的 \(L^\infty\) 球弱星紧，有限交性质给出满足所有稠密集约束的解，连续性再推广到全部 \(\tau\)。能量网格或自旋截断改变了分母，不能直接作为式 (3) 的证书。

对实际正能量删隙源，新的[固定有限约束定理](finite-crossing-limit.md)证明：当 \(0<\kappa<\beta<1\) 时，每个固定的有限取值集合都有 \(D_N(a)\le Ca^{p+4}e^{-2\pi(1-\sqrt\kappa)^2a}\)。系数可以任意依赖 \(a\)，分母仍保留全域。这并非全部模约束的上界；在条件性 HMR 禁区中，先取尺度极限与先补全模约束得到不同结果。因此一个大尺度有效的固定正障碍需要随尺度改变取值集合或增加约束。

## 符号与正性

绝对范数下界不决定修补的符号或位置。对合法对偶核 \(v\ge0\) 于 \(X_B\)，若 \(A=\int_{\Omega_B}v\,d\nu>0\)，才有

\[
\int_{X_B}v\,r_-d\omega\ge A,\qquad
\|r_-/H\|_\infty\ge\frac A{\int_{X_B}vH\,d\omega},
\quad r_-=\max(-r,0).
\tag{4}
\]

相反号的源配对不提供负修补结论。进一步定位到保护边界还需对偶权重的集中估计。

若指定外部基准分子 \(m\)，要求 \(m+r\ge0\) 是额外限制。固定候选范数 \(D\)，置 \(l_D=\max(-D,-m/H)\)。在 \(l_D\le D\) 几乎处处时，正性修补存在当且仅当对全部 \(v\in V\)，

\[
-\int_{\Omega_B}v\,d\nu
\le\int_{X_B}H(Dv_++l_Dv_-)d\omega,
\quad v_+=\max(v,0),\quad v_-=\min(v,0).
\tag{5}
\]

这是弱星紧盒的支撑函数与有限维分离判据，只处理外部正性。已有 signed-cell 离散化使用积分正矩条件，不能把它与初始逐点正性混同。证明和符号检查见复核记录的“Contour closure and positivity box”。

## 固定阈值基准与条件性必要界

本节另引入大尺度族，结论依赖已列的构造与文献定理。先固定 \(D_0\ge2\)，取原始完整阈值 anchor \(\mathcal A_{D_0}\)，再令 \(a\) 无界。定义

\[
F_a^{\rm fix}=F_a^{\rm MWK}+6\mathcal A_{D_0},\qquad
\nu_b^{\rm fix}=-(\mu_a^{\rm fix})_{0<E\le b}.
\tag{6}
\]

MWK 的阈值是 \(-6\)，anchor 的阈值是 1，所以基准阈值恰为零。\(\mu_a^{\rm fix}\) 包括六份 anchor 的直接和诱导连续输出；源不能替换为纯真空连续源。固定 anchor 的全自旋尾部为与 \(a\) 无关的多项式界，故在 \(E\ge\kappa a\)、固定 \(\kappa>0\) 时相对 \(H_{a,10}\) 一致指数小。依据是 [anchor-only 初始化](https://github.com/TheorySwampland/modular-bootstrap--lean/blob/main/research/modular-bootstrap-conjecture-d-lean-2/input/source/repair/anchor-only-initialization.md)；本节不使用随 \(a\) 增长的阈值 anchor。

取固定 \(0<\kappa<\beta\)，\(b=\kappa a\)、\(B=\beta a\)，记 \(D_p(a)=D_{a,B,p}(\nu_b^{\rm fix})\)。保留以下前提：

* canonical 核、Gram、逆和完整单 cell 修补的分析输入，以及相应的全自旋尾部界。
* [第 13 轮](../input/source/round-13/analysis.md)的临界正矩、整数质量与 prescribed-count 求积，以及保护调度和热模极限定理；初始总误差预算按原证明包含基准缺陷和后续修补。
* [HMR 普适上界](universal-bound.md)所援引的解析泛函定理及其迁移，常数记为 \(K_{\rm HMR}\)。

则

\[
\boxed{\kappa>K_{\rm HMR}\Longrightarrow
D_p(a)>\frac14(a+\beta a+1)^{p-10}
\quad\text{对全部充分大的适用 }a.}
\tag{7}
\]

**证明要点。** 若式 (7) 失败，达到性的最小解满足 \(|r|\le H_{a,10}/4\)。充分大 \(a\) 时，真空余项加上固定 anchor 的完整输出也至多 \(H_{a,10}/4\)。于是既有 \(1/2\) 初始不变量与后续预算成立，signed-cell 完成得到满足完整题面、gap 至少为 \(a+b\) 的正整数离散谱，违反 HMR。可测分子足够：积分比较给出正矩与 reserve，局部可积性给出连续累计质量，最后半个 cell 的几乎处处正下界保证严格质量增长。全局完成仍需上述继承前提，不能仅从对偶定理推出。

式 (7) 对 \(p=10\) 只给固定正下界，对 \(p=12\) 给至少二次增长；没有证明正的线性指数率。一般离散可容许谱未必产生这里的有限范数连续修补，因此不能反向把这个极小值当作全部谱类的判据。HMR 相函数的鞍点联系及尚缺的全域一致估计保留在研究记录中，没有被升级为本定理的已证结论。
