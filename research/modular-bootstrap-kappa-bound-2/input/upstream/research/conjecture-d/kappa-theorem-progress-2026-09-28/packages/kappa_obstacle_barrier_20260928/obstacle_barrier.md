# 任意有限實補償支撐的超調和障礙

日期：2026-09-28。這是一個解析的 harmonic-envelope 定理，不依賴 P1–P4。
它限制下文精確定義的「嚴格指數充分判據」，不是所有模不變譜的必要上界。
原始 Abel 公式與飽和模型保存在 `inputs/global_model.md`；以下補上此前未證的
跨接觸集超調和性，以及對非連通支撐、有限外域與非恆定外邊界的比較。

## 1. 背景、基本域與已知 Abel identity

固定 q>0、β>0，令
\[
 U(x)=4\pi\sqrt x+q\sqrt{\beta(\beta-x)},\qquad C=4\pi\sqrt\beta,
 \quad 0\le x\le\beta,
\]
\[
 \Omega_\beta=\mathbb C\setminus(( -\infty,0]\cup[\beta,\infty)).
\]
對 0<s<β，h_s 是 Ω_s 上的 bounded harmonic function，兩岸邊界在 [s,β]
取 U，在其餘割線取 C。兩側資料相同，所以 h_s 對實軸反射不變。

設
\[
 I(s)=4\pi\sqrt{\beta-s}-q\beta\,\mathbf E(1-s/\beta),
\]
其中 E 的 argument 是 elliptic parameter m，而非 modulus。
前輪的全 source identity 為
\[
 h_s(x)-U(x)=\frac{\sqrt x}{\pi}\int_x^s
 \frac{I(r)}{r\sqrt{r-x}}\,dr,\qquad 0<x<s<\beta. \tag{1}
\]
同時
\[
 I'(s)=-\frac{2\pi}{\sqrt{\beta-s}}
       +\frac{q}{2m}[\mathbf E(m)-\mathbf K(m)]<0,
 \quad m=1-s/\beta. \tag{2}
\]
(1) 可從右半平面 Poisson representation 經分部積分和 shape differentiation
直接推得，原完整證明隨包附上。本文不以 Poisson 數值積分代替此 identity。

當 β<(4π/q)^2 時，I(0+)>0、I(β−)<0，故有唯一 s_c∈(0,β) 使 I(s_c)=0。
由 (1)，h_(s_c)(x)>U(x) 對 0<x<s_c 成立。問題是：這個只在單一割線域內
harmonic 的函數，能否比較其它補償支撐？以下給出肯定答案。

## 2. 接觸集上的精確法向導數

### 命題 1：解析表示與兩岸邊界值

在上半平面，定義
\[
 f_s(z)=C-\frac{\sqrt z}{\pi}\int_s^\beta
       \frac{I(r)}{r\sqrt{r-z}}\,dr. \tag{3}
\]
√z 取 principal branch，√(r−z) 在上半平面 z 時取負虛部的 principal root。
此式 holomorphic；對 real 0<x<s，所有根為正。
它的實部是 h_s，並且對 s<x<β 有
\[
 f_s(x+i0)=U(x)-\frac{i}{\pi}J_s(x),
 \quad J_s(x)=\sqrt x\int_s^x\frac{I(r)}{r\sqrt{x-r}}\,dr. \tag{4}
\]

**證明。** 前輪的 complex shape derivative 是
\[
 \partial_s f_s(z)=\frac{\sqrt z}{\pi s\sqrt{s-z}}I(s).
\]
也可先在 0<x<s 由 Poisson formula 證明，再用 analytic identity theorem。
在 s=β 時 bounded solution 為 C，積分 shape derivative 得 (3)。
對 s<x<β，r<x 部分有 √(r−x−i0)=−i√(x−r)，r>x 部分為正實根。
因此虛部正是 (4)，實部為
\[
 C-\frac{\sqrt x}{\pi}\int_x^\beta\frac{I(r)}{r\sqrt{r-x}}dr=U(x),
\]
最後等式是 (1) 在 s→β、h_β=C 的情形。
負實割線及 x>β 的邊界實部是 C，故與原 Poisson 解一致。端點奇性可積；
對 compact subsets 的 holomorphic dependence 由局部 dominated convergence 保證。□

### 命題 2：法向導數的 Abel 表示

對 s<x<β，
\[
 \boxed{\partial_y h_s(x+i0)=\frac1{\pi\sqrt x}
 \left[\frac{I(s)}{\sqrt{x-s}}+
       \int_s^x\frac{I'(r)}{\sqrt{x-r}}dr\right].} \tag{5}
\]

**證明。** 精確 primitive 是
\[
 \int \frac{\sqrt x}{r\sqrt{x-r}}dr
 =-2\operatorname{artanh}\sqrt{1-r/x}.
\]
故對固定 s>0，分部積分得
\[
 J_s(x)=2I(s)\operatorname{artanh}\sqrt{1-s/x}
 +2\int_s^x I'(r)\operatorname{artanh}\sqrt{1-r/x}\,dr.
\]
微分後
\[
 J_s'(x)=\frac1{\sqrt x}
 \left[\frac{I(s)}{\sqrt{x-s}}+\int_s^x\frac{I'(r)}{\sqrt{x-r}}dr\right].
\]
所有微分的 singularity 都只有 integrable inverse-square-root 型。
由 Cauchy–Riemann 與 (4)，∂_y Re f=−∂_x Im f=J_s'/π，得到 (5)。□

在 s=s_c，I(s_c)=0，因而
\[
 \boxed{\partial_y h_{s_c}(x+i0)
 =\frac1{\pi\sqrt x}\int_{s_c}^x\frac{I'(r)}{\sqrt{x-r}}dr<0.} \tag{6}
\]
甚至由 I'(r)≤−2π/√β，
\[
 \partial_y h_{s_c}(x+i0)\le
 -\frac{4\sqrt{x-s_c}}{\sqrt{\beta x}}<0. \tag{7}
\]
這是整個接觸區 (s_c,β) 上的解析符號，不需要 normal-derivative 網格。

## 3. 最小超調和主函數

假設 0<β<(4π/q)^2。把 h_(s_c) 在 [s_c,β) 上以 U 連續延伸，記為
\[
 H_\beta(z)=\begin{cases}
 h_{s_c}(z),&z\in\Omega_\beta\setminus[s_c,\beta),\\
 U(z),&z\in[s_c,\beta).
 \end{cases} \tag{8}
\]

### 定理 3：H_β 的超調和性、主函數性和最小性

H_β 在 Ω_β 有界、連續、superharmonic，且
\[
 H_\beta\ge C\quad\hbox{在整個}\ \Omega_\beta,
\]
\[
 H_\beta(x)>U(x)\ (0<x<s_c),\qquad
 H_\beta(x)=U(x)\ (s_c\le x<\beta). \tag{9}
\]
其 distributional Laplacian 是明確的非正 measure：
\[
 \boxed{\Delta H_\beta=
 \frac{2}{\pi\sqrt x}\left(\int_{s_c}^x\frac{I'(r)}{\sqrt{x-r}}dr\right)
 \mathbf1_{(s_c,\beta)}(x)\,dx\,\delta_0(dy)\le0.} \tag{10}
\]
此外，H_β 是所有 bounded-below superharmonic functions W 的最小者，若 W 在
Ω_β 內滿足 W(x)≥U(x) 對全部 0<x<β，且在外割線（含無窮遠的可去界點）
的 lower boundary limits ≥C。也可只用 bounded W 的版本。

**證明。** 上、下兩岸反射對稱，所以 distributional normal jump 是
2∂_y h(x+i0)。代入 (6) 得 (10)。在 s_c 端點沒有額外 point mass：
由 (3) 將 I(r)=I'(s_c)(r−s_c)+O((r−s_c)^2) 分離，可得局部 gradient
至少滿足 O(1+|z−s_c|^(−1/2)) 的安全界；小圓 boundary flux 是 O(√ε)，趨零。
事實上 critical case 的 nonanalytic 部分為 O(|z−s_c|^(3/2))，更強。
因此對 compactly supported smooth test functions 分部積分合法，得 (10)。
連續函數的 distributional Δ≤0 蘊含 superharmonicity；可由 mollification 的
mean inequality 再取局部一致極限證明，不假設跨 cut 後仍 harmonic。

(9) 的 strict part 來自 (1) 及 I(r)>0 於 (0,s_c)。又
\[
 U(s_c)-C=-\frac{\sqrt{s_c}}\pi\int_{s_c}^\beta
              \frac{I(r)}{r\sqrt{r-s_c}}dr>0.
\]
U 嚴格凹且 U(β)=C，所以 U≥C 於 [s_c,β]。Poisson/minimum principle 給
h_(s_c)≥C， hence H_β≥C 於整個基本域。

若 W 是所述 superharmonic majorant，在 Ω_(s_c) 上與 bounded harmonic
h_(s_c) 比較：內割線 W≥U，外割線 W≥C，故 W≥h_(s_c)。在接觸集亦有
W≥U=H_β。無窮遠可透過基本域的 conformal disk exhaustion 處理；有界的
比較差在有限個例外 boundary points 上不改變最大值原理。這證明最小性。□

### 大 β 情形

若 β≥(4π/q)^2，I(s)<0 對全部 s>0；由 (5)，每個 h_s 以 U 延伸到 [s,β)
後都是 superharmonic。U 的凹性與 U(0)≥C、U(β)=C 給 U≥C。
取 s↓0，得到上、下半平面上以 U|_(0,β)、C|_(R\(0,β)) 為資料的 Poisson 解，
在 (0,β) 以 U 連續拼合，記 H_β。它 bounded、superharmonic，H_β≥C，
且 H_β(x)=U(x) 對全部 0<x<β。

此極限不作 spectral construction 使用，只證 barrier 存在。嚴格化如下：
上、下半平面的 boundary data 只可能在 (0,s) 不同，差一致有界，其 Poisson
integral 在非實 compact sets 上一致趨零；對固定 real x>0 最終已在 contact set。
局部 bounded convergence 將每個非正 distributional Laplacian 的性質保留到
limit，或直接從 (5) 取 locally integrable limit。Ω_β 的邊界點 0 不在域內。

## 4. 新的非連通／有限域比較定理

讓 D 是任意 bounded regular domain，其閉包 compactly contained in Ω_β。
在 D 中取任意有限個非退化、互不相交的實閉區間之並 E⊂(0,β)；E 可不連通。
取 source x_0∈(D\E)∩(0,β)。令 h 在 D\E harmonic、bounded above，
在 E 的兩岸 limsup h≤U。記外邊界成本
\[
 M=\sup_{\partial D}\limsup h<\infty.
\]
此處 D\E 的 source component 可以獨立處理。令 p 是該域的 outer harmonic
measure，即 outer boundary 取 1，E 取 0，故 0≤p≤1。

### 定理 4：任意有限實補償支撐的必要條件

若同時要求
\[
 h(x_0)>U(x_0),\qquad h(x_0)>U(x_0)+M-C, \tag{11}
\]
則
\[
 \boxed{H_\beta(x_0)>U(x_0).} \tag{12}
\]
因此在 β<(4π/q)^2 時必須 x_0<s_c(β)；在大 β 情形沒有解。

**證明。** 令 δ=M−C，\tilde h=h−δp。在 E 上 \tilde h≤U≤H_β；在 outer
boundary 上 \tilde h≤C≤H_β。由 H_β superharmonic，\tilde h−H_β subharmonic，
最大值原理給 \tilde h≤H_β。
另一方面，由 (11)，
\[
 \tilde h(x_0)>U(x_0)+\max(0,\delta)-\delta p(x_0)\ge U(x_0).
\]
結合即得 (12)。此證明沒有要求 M=C，也沒有要求 h 為反射對稱。
即使 h 在某個 target 零點趋向 −∞，bounded-above 與 boundary limsup 版本的
最大值原理仍適用。□

D 的圓周、E 的區間数和區間長度都沒有進入條件。可以取任何有限個實補償
區間；也可先比較任意內部有限 analytic domain，再做安全的 exhaustion。
對一般 irregular/polar sets 的最廣版本，本文不額外宣稱，有限正長區間已涵蓋
此處欲比較的多區間方案。

## 5. 對目前有限 gauge／potential 證明的確切含義

對本系列的單區間 finite chart，令 Q 為 Joukowski exterior map、g_ω=log|Q|，
定義
\[
 h(z)=v_0-dg_\omega(\xi(z))
      +\sum_{j\ge1}v_j\Re Q(\xi(z))^{-j}+\Re P(\xi(z)). \tag{13}
\]
這裡 z 已是 normalized energy，D 是 |ξ|<ρ 的反像；g>0、ρ<1 保證
\bar D⊂Ω_β。Target 上 h=V_bg≤U，source 上
\[
 h(x)=U(x)-\Psi_0(x)+v_0.
\]
若 M 是 outer sup of h，兩個 strict rates
\[
 \Psi_0(x)-v_0<0,\qquad \Psi_0(x)+M-v_0-C<0
\]
正好就是 (11)。所以本定理**直接限制這個有限的嚴格指數 envelope 系統**，
不只限制 ideal g=0、ρ=1、z=β 的模型。

更一般的多區間設計，只要仍可歸結成 (11) 的 bounded harmonic function、
real compensation boundary h≤U、同一 external cost C，就同樣被限制。
這排除了「只增加零點、只增加 gauge 次數、只把實補償支撐分成更多區間」
作為超越下列閾值的充分策略。它**沒有**排除那些不滿足 (11) 的估計方法。

## 6. 模型係數与有限 envelope 的上限

由前輪已證的單調橢圓積分最佳化，
\[
 \sup_\beta s_c(\beta)=K_{\rm env}(q)
 =\left(\frac{4\pi}{q}\right)^2\frac{m_*(1-m_*)}{\mathbf E(m_*)^2},
\]
其中 m_* 是唯一根
\[
 (1-m_*)\mathbf K(m_*)=m_*\mathbf E(m_*).
\]
因此定理 4 的任意 D、有限實區間 E、任何 h 與 β，若滿足 (11)，必須
\[
 \boxed{x_0<K_{\rm env}(q).} \tag{14}
\]
在固定 q=12.56656 下，
\[
 K_{\rm env}(q)=0.142351664446740355838728526403\ldots.
\]
更一般地，所有 q≥4π 的這類 envelope 都有
\[
 x_0<K_{\rm env}(4\pi)=0.14235595519466931115\ldots.
\]
這裡 **q=4π 沒有被當成已證 operator bound**；它只用於把所有 q≥4π 的
上述必要條件作共同比較。

若要在完全相同的 U_q、C 與 harmonic-envelope 架構內使 x_0=.15 成立，必要
\[
 q<4\pi\sqrt{K_{\rm env}(4\pi)/.15}. \tag{15}
\]
驗算程式提供嚴格數值包絡；不聲稱這個 q 的 operator estimate 可成立。

## 7. 界線与真正尚缺的部分

* (14) **不是 κ_* 的上界**：沒有證明任意 admissible torus spectrum 必須产生
  一個滿足 (11) 的 harmonic envelope。不同比較背景、不同 outer rate、
  符號／振盪性估計或完全不同存在方法，可能不受此框架限制。
* 定理限制的是 strict exponential sufficient inequalities，不把某個 majorant
  失敗說成 actual residual 的下界；也不排除僅靠 polynomial reserve 的端點處理。
* 對本報告的新有限參數，存在性由 `verify.py` 的完整證書得到，並非從障礙
  模型推論存在。把每個 x<K_env 都轉成有效有限構造，仍需要原來的 quantitative
  saturation-to-finite bridge 和 operator-domain compatibility；本文未完成它。
* 新障礙已比舊 bridge 討論更強：改用**有限非連通實補償支撐**，但保持 (11)，
  不會避開這個上限。這一項現在不能再當作未驗證的突破候選。

## 8. 驗算與來源

`python3 verify_obstacle_constants.py --output obstacle_validation.json`
核查唯一橢圓積分根的包絡、q-dependent constants、.15 所需 q，以及本轮有限
參數的 Abel margin。超調和性、法向符號和任意支撐比較由本文解析證明，不由
這些有限算術 checks 代替。

來源：前輪完整 `inputs/global_model.md`；NIST DLMF 19.2/19.4/19.5 的 elliptic
定義、導數與級數，本文以 parameter m=modulus² 表示。本文的接觸集法向導數、
distributional extension 與任意有限實支撐比較是本輪新增推導。
