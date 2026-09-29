# 證明截斷重估與全 source Abel 公式：條件性下界提高至 0.14235

日期：2026-09-28。Repository：`chimingchang/modular-bootstrap`。固定 commit：
`9116027bf2876591a0283459e8a1dd0d26270f43`。

只新增本地研究檔，沒有修改論文或 repository。這是作者側解析推導及嚴格算術核查，不是獨立審稿或 proof-assistant verification。

## 0. 主結論及不同邏輯地位

**主定理（相對原有 P1–P4）。** 對每個固定
\[
 0<\kappa\le K=\frac{2847}{20000}=0.14235,
\]
存在有限 a_0(κ)，使**每個實數** a≥a_0(κ) 都有
\[
 Z_{a,\kappa}\in\mathcal U_{12a+1},\qquad
 \widehat E_1(Z_{a,\kappa})=\kappa a.
\]
第一層仍可取 multiplicity-one scalar，其餘非真空 primaries 嚴格高於 gap。因此
\[
 \boxed{\kappa_*\ge0.14235.}
\]

相較前輪 .1423，增加 .00005，即 1/2846 的相對提升，約 0.035137%。本輪沒有聲稱閾值 a_0 變小；更小的 exponential margins 可能使實用的起始尺度更大。

數值改善使用的是**同一實際 inverse/anchor，重選 proof-only 截斷係數**：將 nonraw gauge 從 q_0=12.567 改成 q_1=12.56656。Deep clearing 和額外 anchor 仍使用 q_0 的原始 bound；沒有把尚未證的 q_1 origin estimate 代入。

另一項新的、獨立的解析定理在 `global_model.md`：用 shape derivative 與 Abel transform，把前輪只知局部的飽和 Dirichlet 障礙提升成**完整 source 距離的判據**。其新 q_1 下的模型 threshold 是
\[
 \kappa_{\rm sat}(q_1)=0.142351664446740355838728526403\ldots.
\]
它**不是 κ_* 的上界**、不是所有有限 charts 的上界，也不是已經達成的存在端點。本輪的譜存在性只使用固定有限參數 K=.14235，不使用任何飽和域 bridge。

### 0.1 保留的前提

- **P1：canonical/spectral。** 固定 canonical continued kernel 的 symmetry、uniform all-spin arithmetic estimates、完整 modular completion 與 ordinary-measure spectral identities；MWK vacuum factorization、signed remainder、scalar-origin integrability，scalar threshold −6。
- **P2：同一 shaped inverse/anchor。** 固定 R11 的 Ω_B positive compression、ordinary-measure inverse、all-spin anchor、高區間 real observations、analytic-part bounds、normalization 與所有 exterior points 的 estimates。M=10^16 的 actual operator 不變；本輪只修改證明中的多項式截斷 N_J。
- **P3：integer design。** 固定 S4 的 quantitative unit-weight matching theorem、exact integer-mass endpoint 及 positive-inset/half-open nodes，適用有 variation reserve 的 signed functional。
- **P4：實際 tail repair。** 固定 CG 的 rectangular band、scalar [2C,3C] anchor 及 full short-cell bound，常數 373000，適用全部實數 C≥2，包含 direct anchor。

P1–P4 未在本輪被獨立全盤重證。61 個主算術 checks 和獨立係數檢查器不是這些 foundations 的證明。新 source 的 full exterior smallness 不另列為未證假設，而由以下推導取得。

能量始終是 e=Ē=Δ−a，c_L=c_R=c=12a+1。固定 S2 定義要求唯一 vacuum、正整數 primary 重數、整數 spin、e≥|J|、計重數的局部有限性、全部正溫度的熱收斂與精確 S,T 不變；不聲稱構造了 OPE 或完整 CFT。

### 0.2 本輪實際核查

完整讀取前輪 `report.md`（664 行）、`edge_analysis.md`（132 行）和 provenance。從附 ZIP 解壓原始 dependencies，重跑前輪 59/59、Fraction checker 和 8/8 edge constants；主 validation、certificate 和 edge JSON 均與保存結果逐 byte 相同。

重新讀取同 commit：S2 lines 1–200；R11 lines 235–505；R13 lines 1–220（只作原 critical-weight/quantitative inputs 核對，不使用其不同 initial-anchor geometry）。R11 blob 是 `852be21957ac90e0752c163d6cba5d5e2eb4de10`，S2 blob 是 `fb6382317fbf93ebbdf99c2ec23fc44a2b380c0f`。沒有讀取或假定 unpinned main 的版本。

## 1. 新解析命題：proof-only 截斷係數可下降

保留原 P2 高觀測區間 [τ_J,Mτ_J]，M=10^16，ρ_g=101/100，G_0=6252004。原 inputs 是
\[
 I_B\ge e^{-25.2B},\quad \Delta_J(\zeta)\le10^4\sqrt{I_B},\quad
 \Delta_J(\mathcal Rf)\le2\cdot10^{33}B^{3/2}\sqrt{Q_f},
\]
\[
 \mathcal M_\zeta\le e^{G_0\sqrt{B\tau_J}+54B},\qquad
 \mathcal M_f\le e^{G_0\sqrt{B\tau_J}+28B}\sqrt{Q_f}. \tag{1}
\]
這裡只有 A(z) entire；scalar full function 為 A(z)+c√z。舊 n_0=628340000 是證明用的截斷，不是 inverse 或 anchor 的定義。

### 命題 1：可調的方向性傳播係數

取固定 D<M−1、ν>0，假設
\[
 \Delta_\nu:=\nu\log\rho_g-G_0-54-12.6>0, \tag{2}
\]
\[
 G_{\max}=\frac{2\sqrt D}{\sqrt{M-1-D}}<\log\rho_g,
 \qquad q_1>q_{\nu,D}:=\frac{2\nu}{\sqrt{M-1-D}}. \tag{3}
\]
對一個固定 compact complex domain，若 Re u_J>0、|u_J|²≤Dτ_J、E=τ_J−u_J²，且 scalar reconstruction paths 與零/branch cut 一致分離，則以
\[
 N_J=\lceil\nu\sqrt{B\tau_J}\rceil
\]
作**證明截斷**，有
\[
 \frac{|\zeta_B(E,J)|}{\sqrt{I_B}}
 \le P(a)e^{q_{\nu,D}\sqrt B\Re u_J},\qquad
 |(\mathcal Rf)_J(E)|\le P(a)e^{q_{\nu,D}\sqrt B\Re u_J}\sqrt{Q_f}. \tag{4}
\]
P 為固定多項式，與 source row、complex point 及 a 無關；可依固定幾何。

**證明。** Chebyshev coordinate 的 exact identity 是
\[
 -1-2w^2=-\cosh(2\operatorname{arsinh}w),\qquad
 w=u_J/\sqrt{(M-1)\tau_J}.
\]
沿水平線積分 arsinh'，得到 degree-N 增長 exp(NG)，且
\[
 G=2\Re\operatorname{arsinh}w
 \le\frac{2\Re u_J}{\sqrt{(M-1-D)\tau_J}}\le G_{\max}.
\]
對整條實際 scalar path 保留
\[
 p_N(z)+c\sqrt z=\sqrt z\,q_N(1)+
 \frac{\sqrt z}{2}\int_1^z(2w\partial_w-1)p_N(w)w^{-3/2}\,dw.
\]
通過 target 的 polynomial-growth ellipse 是凸集，包含從 focus 1 到 target 的線段；path 的固定分離保證 reconstruction cost 只改固定前因子。Real-polynomial L²-to-sup/Markov loss 只增加 N 的固定次冪。

保留 observation 和 remainder 共用的 exp(NG)，normalized threshold 的相對 remainder 至多
\[
 P(a)\exp\{-(\nu\log\rho_g-G_0)\sqrt{B\tau_J}+66.6B\}
 \le P(a)e^{-\Delta_\nu\sqrt{B\tau_J}}.
\]
因 sqrt(Bτ_J)≥B，任何嚴格正的 Δ_ν 都足以在全部充分大實數 B 吸收這些前因子，**不需要它大於 120**。Energy-norm 版本的餘量更大。最後 N_JG≤q_(ν,D)sqrt(B)Reu+O(1) 給 (4)。□

### 本輪的證明常數

\[
 \nu=628327950,\quad D=10^6,\quad q_1=12.56656=78541/6250.
\]
嚴格得到
\[
 \Delta_\nu=0.38679285250144931676\ldots>\frac14,
\]
\[
 q_{\nu,D}=12.56655900062832857838\ldots<q_1.
\]
因此可以回收舊 proof 的一部分過大餘量，降低 nonraw gauge cost。**I_B 的定義、支撐和舊 e^(-25.2B) 下界仍完全保留**；沒有用新 ν 偷換 normalization theorem。

對 deep clearing 和額外 anchor，我們仍取
\[
 q_0=12.567,
\]
並使用 R11 原始實軸 arbitrary-input bound。q_0 與 q_1 是同一 actual operator 的兩個不同估計用途，不是拼接不同參數組的譜。

## 2. 固定有限構造

精確參數：

| 量 | 值 |
|---|---:|
| K | 2847/20000 = .14235 |
| β | 1780773/5000000 = .3561546 |
| s | 142351/1000000 = .142351 |
| z | 1775773/5000000 = .3551546 |
| ℓ | .07 |
| g | 10^(-10) |
| ρ | .999999 |
| zero mass m | 2 |
| d | .668599330436067878993388 |
| α=m+d | 2.668599330436067878993388 |
| q_1 | 12.56656 |
| q_0 | 12.567 |
| background binomial order | 192 |
| analytic gauge degree | 40 |
| circular Laurent degree | 96 |
| initial decay δ | 10^(-9) |

先固定 κ，再令 b=κa、B=βa。保留
\[
 \Omega_B=\{e>0,e\ge|J|:\sqrt{e+J}+\sqrt{e-J}\le2\sqrt B\},
 \quad \tau_J=B+\frac{J^2}{4B}.
\]
Relevant source rows |J|≤Ka；output spins 不截斷。記 t=|J|/a、T=β+t²/(4β)、T_+=β+K²/(4β)。

所有 rows 共用
\[
 Y(x)=\sqrt{\frac{x-g}{\beta-x}},\quad S=Y(s),\quad Z=Y(z),\quad c=\sqrt{SZ},
\]
\[
 \xi(x)=\frac{Y(x)-c}{Y(x)+c},\quad
 \omega=\frac{\sqrt Z-\sqrt S}{\sqrt Z+\sqrt S}.
\]
其 inverse 是
\[
 x(\xi)=\frac{g+\beta y^2}{1+y^2},\qquad y=c\frac{1+\xi}{1-\xi}.
\]
雙割線域映到 unit disk；target [s,z] 映到 [−ω,ω]。固定 s−K=10^(-6)>0，ρ<1、g>0，沒有在 a→∞ 時讓它們縮小。

令 v(x)=−ξ(x)、η(x)=acosh(v(x)/ω)、r(x)=exp(−η(x))。本輪
\[
 \omega=.65551840097027997913\ldots,\quad
 \eta(K)=.00225618047424414715\ldots.
\]
整段 source [ℓ,K] 位於 (−ρ,−ω) 的固定 compact interval。

### 完整複數域和 scalar path

令 m_y=c(1−ρ)/(1+ρ)、M_y=c(1+ρ)/(1−ρ)。完整 disk 上 Re y≥m_y、|y|≤M_y，因此
\[
 \frac{|u_J|^2}{\tau_J}\le1+\frac1{2m_y}
 =255012.07658775177\ldots<10^6.
\]
這裡 u_J=sqrt(τ_J−E) 的 branch 有 Reu_J>0；共用 [β,∞) cut 包含每個 row 的 [T,∞) cut。

從 τ_J 到 E 的 scalar reconstruction segment 有 normalized distance
\[
 |z_\lambda|\ge
 \frac{2\sqrt{g\beta}}{T_+}\frac{m_y}{1+M_y^2}
 >1.02724378094\times10^{-24}.
\]
非實 target 的 segment 留在同一半平面，正實 target 的 segment 留在正實軸。Path prefactor <10^60，是固定常數，不依 a。此界小不影響 eventual existence，但沒有给 numerical a_0。

## 3. 精確背景多項式、正零點測度和 multiplier

這裡 U 始終使用 **q_1**：
\[
 U(x)=4\pi\sqrt x+q_1\sqrt{\beta(\beta-x)}.
\]
在 w=ξ/ω 中，
\[
 x(w)=\frac{g(1-\omega w)^2+\beta c^2(1+\omega w)^2}
 {(1-\omega w)^2+c^2(1+\omega w)^2}.
\]
設 R_c=(c²−1)/(c²+1)、D_0=1+ω²，
\[
 A_0=\frac{4\pi\sqrt\beta c+q_1\sqrt{\beta(\beta-g)}}{\sqrt{1+c^2}},
\quad A_1=\frac{\omega[4\pi\sqrt\beta c-q_1\sqrt{\beta(\beta-g)}]}{\sqrt{1+c^2}},
\]
\[
 \widehat h(w)=\frac{2R_c\omega w+\omega^2(w^2-1)}{D_0},\qquad
 H=\frac{2R_c\omega}{D_0}<1.
\]
因 R_c>ω，整段 target 的 |hhat|≤H。

定義有限 degree-385 polynomial
\[
 \mathsf V(w)=\frac{A_0+A_1w}{\sqrt{D_0}}
 \sum_{j=0}^{192}(-1)^j\frac{\binom{2j}{j}}{4^j}\widehat h(w)^j
 -\varepsilon_{192},
\]
\[
 \varepsilon_{192}=\frac{A_0+|A_1|}{\sqrt{D_0}}
 \frac{H^{193}}{1-H}<3.519\times10^{-17}.
\]
丟掉 sqrt(x) 中正的 g 項降低背景，二項級數尾項有明確界，故
\[
 \mathsf V(w)\le U(x(w))\quad(-1\le w\le1).
\]
這不是擬合；ε 只控制二項截斷，不把被丟掉的正 g 項當成零。

固定 P(ξ)=Σ_(j=1)^40 p_jξ^j，全部有理係數列於附錄。令
\[
 V(w)=\mathsf V(w)-P(\omega w)=\sum_{j=0}^{385}v_jT_j(w).
\]
證書給
\[
 \sum_{j=1}^{385}j|v_j|<1.740665339129237<2.
\]
所以
\[
 d\lambda(w)=\frac{2-\sum_{j=1}^{385}jv_jT_j(w)}{2\pi\sqrt{1-w^2}}\,dw
\]
是 probability measure，分子對全 target >.259334660870763。它只設計 multiplier zeros，不是 primary 譜。

取 N_a=ceil(a) 個等質量分位區間的重心 t_(k,N_a)，
\[
 \mathcal M_a(\xi)=\prod_{k=1}^{N_a}(\xi-\omega t_{k,N_a})^2.
\]
其 probability density 相對 arcsine 有固定正上下界，所以有 1/2-Hölder 質量界。CDF discrepancy≤1/N、truncated-log variation 和 Jensen 給
\[
 |\mathcal M_a(\xi)|\le C(1+a)^8e^{a\mathscr V(\xi)}
\]
於完整 target/circle compact sets；實 source 在支撐左側，有
\[
 \mathcal M_a(\xi)^{-1}\le C'e^{-a\mathscr V(\xi)}.
\]
這是逐有限 a 的單側估計，不以弱收斂替代 uniform proof。移動零點上不宣稱 target 的兩側 log-potential 漸近。

質量 2λ 的 potential 精確是
\[
 \mathscr V(\omega w)=2\log(\omega/2)+V(w)-v_0,
\]
\[
 \mathscr V(\zeta)=2\log(\omega/2)+2g_\omega(\zeta)
 +\sum_{j=1}^{385}v_j\Re\mathcal Q(\zeta)^{-j},
\]
其中 Q 是 C\[−ω,ω] 的 Joukowski exterior branch、|Q|>1，g_ω=log|Q|。有限 Fourier-log orthogonality 直接證明此式。

## 4. 真正的 compensator 與 Cauchy 配對

令 n_a=floor((2+d)a)，保留每 row 的真實 gauge
\[
 W_{0,J}(e)=e^{-q_1\sqrt B\sqrt{\tau_J-e}},\qquad
 \mathcal W_{a,J}(e)=W_{0,J}(e)\mathcal M_a(\xi(e/a))e^{aP(\xi(e/a))}.
\]
對 ordinary signed MWK 薄層
\[
 \sigma_J=[\mu^{\rm MWK}_{a,J}]_{(\max(\ell a,|J|),b]},
\]
取 ordinary-dξ Legendre reproducing kernel
\[
 L_n(\xi,\xi')=\frac1{2\omega}\sum_{j=0}^n(2j+1)P_j(\xi/\omega)P_j(\xi'/\omega).
\]
定義
\[
 h_J(e)=\mathbf1_{[sa,za]}\mathcal W_{a,J}(e)\frac{d\xi(e/a)}{de}
 \int L_n(\xi(e/a),\xi(e'/a))\mathcal W_{a,J}(e')^{-1}\,d\sigma_J(e'),
\quad \nu_J=h_Jde-\sigma_J.
\]
對所有 p∈Π_n 精確有 ∫W^(-1)p(ξ)dν_J=0。對 analytic f、F(ξ)=W(E(ξ))f(E(ξ))，
\[
 \boxed{\int f\,d\nu_J=-\int\mathcal W_{a,J}(e')^{-1}
 [F-\Pi_nF](\xi(e'/a))\,d\sigma_J(e').} \tag{5}
\]
這是 finite reproduction、symmetry、Fubini 與正確 ordinary Jacobian 的恆等式。Zeros 只造成逐 a 的有限 measure-zero set，沒有 atoms；reciprocal 與 h 幾乎處處約消。普通 mass、central、scalar rank **不**被聲稱單獨消去。

沿用但在此說明 Cauchy–Legendre estimate：
\[
 |F(x)-\Pi_nF(x)|\le C(n+1)^2e^{n\eta(x)}
 \max_{|\zeta|=\rho}|F(\zeta)|e^{-ng_\omega(\zeta)}. \tag{6}
\]
用 monic Chebyshev polynomial Q_(n+1) 的零點做輔助插值，其 Cauchy remainder 含 Q_(n+1)(x)/Q_(n+1)(ζ)。Exact identity Q_N=(ω/2)^N(\mathcal Q^N+\mathcal Q^(-N)) 控制分母；Legendre reproduction 和外點 norm≤(n+1)²e^(nη) 轉回 actual projection。這些插值點不是 primary nodes，也不是 quantile roots。

(6) 保留同一輪廓點的 pointwise product，不是把 max|F| 與 min g 分開取。

## 5. 全 source 與全部 spins

寫
\[
 F_v(r)=\sum_{j=1}^{385}v_j(-r)^j,\qquad
 U_t(x)=2\pi(\sqrt{x+t}+\sqrt{x-t})+q_1\sqrt{\beta(T-x)}.
\]
完整 source action（除去最終相消的 2logcap）是
\[
 \Psi_t(x)=U_t(x)+d\eta(x)-F_v(r(x))-P(-v(x)).
\]
所有 reciprocal costs 均在其中。零點總質量提供的 2η/2g，與 projection degree 的相同部分逐項抵消，並非省略成本。

令 E(x)=|η'(x)|。精確有
\[
 \frac{E'}E=\frac{Y''}{Y'}+Y'\left[
 \frac1{2(S-Y)}+\frac1{2(Z-Y)}-\frac1{c+Y}\right].
\]
方括號遞增且非負；用全區間分母 bound（不假設 Y 全區間凸）給
\[
 E'/E\ge1.63878854127124\ldots>0.
\]
並且
\[
 \Psi_t'(x)=\partial_xU_t(x)-E(x)\mathcal B(r(x)),
\]
\[
 \mathcal B(r)=d+\sum_{j=1}^{385}jv_j(-r)^j
 +\frac\omega2(r^{-1}-r)P'\!\left[-\frac\omega2(r+r^{-1})\right].
\]
不能省略 P'，也不假設 B 單調。

對每個 rational closed interval [L,R]，用整個 r-box [r(L),r(R)] 作 inclusion arithmetic。因 E 遞增，且
\[
 m_E(x)=2\pi/\sqrt x-q_1\sqrt\beta/(2\sqrt{\beta-x})
\]
遞減，該段每點都有
\[
 \Psi_t'(x)\ge m_E(R)-E(R)[\sup\mathcal B([r(L),r(R)])]_+.
\]
**357 個無縫閉區間**的全區間證書給
\[
 \Psi_t'(x)\ge.00019487042843611894\ldots>10^{-4}. \tag{7}
\]
這不是函數的 358 個格點值；每個 box 包含整段代數表達式。所有 relevant source 最大點因此由 x=K 控制。

對 t² 使用 Jensen，
\[
 \partial_{t^2}A(x,t)=-\frac\pi4\int_{-1}^1(x+tr)^{-3/2}\,dr
 \le-\frac\pi{2x^{3/2}}.
\]
本輪 scalar-source margin
\[
 \frac\pi{2K^{3/2}}-\frac{q_1}{8\sqrt\beta\sqrt{\beta-K}}
 >23.5547
\]
為正。因此 U_t(K)≤U(K)。對每個 y>K，另對差用凸性，且 repair-root 差對 t² 的導數非正，得到
\[
 U_t(K)-U_t(y)\le U(K)-U(y),\quad y\in[s,z]. \tag{8}
\]
兩個比較分別控制 source 和 compensation/background；涵蓋全部連續 spins，不使用 spin mesh。

## 6. 全 target、全圓周和完整 exterior

令 S_*=Ψ_0(K)。因 V+P=Vbg≤U，全 target 的 rate 至多
\[
 F_C=S_*-v_0=-1.95559473288523559\ldots\times10^{-8}. \tag{9}
\]
這是整個區間的 exact potential cancellation，不尋找 target 最大點。

真正 nonraw column 是
\[
 \mathcal N_B=-(\mathcal Rf_E)
 -\zeta_B(E,J)[(\mathcal R\theta_B)+\psi_B^{\rm num}]. \tag{10}
\]
**Direct anchor numerator 始終保留。** 同一 P2 的實際 exterior estimates
\[
 |Rf_j(e)|\le10^8B(e+2)^2\sqrt{Q_f},\quad
 |R\theta_{B,j}(e)|\le10^{67}B^4(e+2)^2I_B^{-1/2},\quad
 |\psi^{\rm num}_{B,j}(e)|\le10^{14}BI_B^{-1/2}
\]
與命題 1、energy duality 使 I_B^(±1/2) 因子相消。q_1>q_(ν,D) 使 W_0 抵消增長，故
\[
 \sup_{\rm exterior}\sup_{|\xi|\le\rho}
 \frac{|W_{0,J}(E(\xi))\mathcal N_B|}{H_{a,j}(e)}
 \le P(a)e^{-4\pi a\sqrt\beta}. \tag{11}
\]
沒有在 projection 之後再乘一次 worst inverse norm，也沒有用 (11) 控制複數 raw kernel。

由 (5)–(6)，正確圓周函數是
\[
 \mathcal H(\zeta)=-d g_\omega(\zeta)
 +\sum_{j=1}^{385}v_j\Re\mathcal Q(\zeta)^{-j}+\Re P(\zeta).
\]
它的 Fourier coefficients 對 d,p_j 是 affine-linear。設計方程仍是 h_1=…=h_40=0 和 v_0+h_0=4πsqrtβ。實際使用的是附錄中有理 rounding 後的係數；solver 只找候選，證明用重新計算的 residual。

正常收斂 Laurent series：
\[
 g_\omega(\rho e^{i\varphi})=\log(2\rho/\omega)
 -\sum_{k\ge1}\frac{\binom{2k}{k}}{2k4^k}(\omega/\rho)^{2k}\cos(2k\varphi),
\]
\[
 \mathcal Q(\rho e^{i\varphi})^{-1}
 =\sum_{k\ge0}\frac{\binom{2k}{k}}{2(k+1)4^k}(\omega/\rho)^{2k+1}e^{-i(2k+1)\varphi}.
\]
後者的係數非負；總和 r_0<1，所以各次冪截到 degree96 的完整尾項由省略係數總和控制，j>96 時用 r_0^j。Green series 用幾何尾項。由有限係數 l1 norm，
\[
 \sup_\varphi|\mathcal H(\rho e^{i\varphi})-h_0|
 <1.456012382779\times10^{-11}.
\]
全部無窮尾項總量 <1.605×10^(-20)。因此
\[
 F_N=S_*+\sup\mathcal H-4\pi\sqrt\beta
 \le-1.95413872050245723\ldots\times10^{-8}. \tag{12}
\]
這是全圓周係數界，不是角度取樣。

Raw 另行由 (9) 先證補償/H 小，得到 ordinary-TV≤P(a)exp(4πa√z)，再用 P1/R11 的 real physical kernel bound |R_(jJ)(e,E)|≤D_0(1+logB)sqrt(eE)。其全外域 rate 是 4π(√z−√β)。這沒有循環，先有 target bound 才有 raw-TV。

**Deep 與額外 anchors 不使用 q_1！** 使用已證的 q_0=12.567 原始實軸 arbitrary-input bound：
\[
 F_D=4\pi\sqrt\ell+q_0\sqrt{\beta(\beta-\ell)}-4\pi\sqrt\beta,
 \qquad F_A=q_0\beta-4\pi\sqrt\beta.
\]
Deep source 的 maximum 在 (ℓ,0)，由原 monotonicity condition 驗證。Scalar origin 用可積 estimate，extra-anchor bound 用固定 B 的 positive scalar input→0 limit；不逆 origin atom、不省掉六份 anchor 的成本。

| 項目 | 嚴格 upper rate |
|---|---:|
| 全 target | −1.95559473288523559…×10^(-8) |
| 完整 nonraw／全圓周 | ≤−1.95413872050245723…×10^(-8) |
| Raw real-TV | −.01053575736855659247… |
| Deep，q_0 bound | −.16278544705702978575… |
| Unit＋six anchors，q_0 bound | −3.02365046275884550895… |

全部與 −10^(-9) 有嚴格餘量。

## 7. 初始化、整數化與全部大實數 a

取
\[
 \nu_a=-[\mu_a^{\rm MWK}]_{0<e\le\min(b,\ell a)}
 +\sum_J\nu_J+\delta_{(b,0)},
\]
\[
 F_0=F_{\rm MWK}+6\mathcal A_{\Omega_B}
 +\operatorname{Repair}_{\Omega_B}[\nu_a].
\]
所有 source/target physical，K<s<z<β。Exact band identities 清空 e≤b continuum、在 b 插入 scalar unit、補償一次原 threshold −6。保護域內用 (9)，外部合併 raw/nonraw/deep/extra anchors，得到
\[
 \boxed{\sup_{e>b,e>|j|}
 \frac{|\rho_{0,j}(e)-\rho^{\rm MWK}_{a,j}(e)|}{H_{a,j}(e)}
 \le e^{-a/10^9}.} \tag{13}
\]

Quantile 的 (1+a)^8、degree、O(a) input rows、Jacobian、可積 spin edges、取整只增加固定多項式或有界因子。所有 output spins/energies 不截斷；外域 S(e,j)>2sqrtB、e≤S²/2 控制全半直線的 polynomial-times-exponential supremum。κ≤ℓ 時薄層自動為零，其餘 bounds 繼續成立，所以是一整段 family。

MWK remainder/H 在 e≥κa 上另行一致趨零，得到 |ρ_0−ρ^(1)|≤H/2；其起始尺度可以依 κ，不交換 κ↓0 和 a→∞。

後續保留 P4 的實際 rectangular/scalar-anchor tail，取 A_tail=1500000、D_tail=1500002、ε=(2^20 D_tail^6)^(-1)，
\[
 H_{a,j}(e)=\epsilon(a+e+1)^{-10}e^{2\pi\sqrt a(\sqrt{e+j}+\sqrt{e-j})}.
\]
每步 least front L，cell (L,V]、V∈[L+1/2,L+1]，cutoff C=L+2、degree k=ceil(A_tail(a+L))。在 ξ=sqrt(e−|J|) 中，原全非負多項式 inequality
\[
 \int\xi^2wp\ge\frac{3d_\xi^2}{4096(k+1)^6}\int wp,
 \qquad d_\xi\ge1/(4\sqrt{L+1})
\]
與 paired degree/ε，使 positive coefficient 至少為 invariant error 的三倍。Variation reserve 的 exp(2πsqrt(2aL)) growth 只扣固定次多項式；對每個固定 κ、全部 L≥κa，大 a 一致壓過 degree。P3 給 exact integer-mass endpoint 與 positive-inset unit nodes。

P4 full bound（含 direct scalar anchor）
\[
 |r_{C,j}[\nu](e)|\le\|\nu\|_{TV}\sqrt C\,2^{-k}\sqrt e\,
 e^{373000C+5\sqrt e}
\]
給
\[
 \sup|r_C[\nu]|/H\le e^{-3985(a+L)}<\frac1{64}(2+L)^{-4}.
\]
全部 budgets 和≤9/128<1/2，與初始化 H/2 閉合 invariant。Least-front schedule 保護全部已插入原子；front 每步前進至少1/2，有限能域只有有限 spins/cells/unit counts。

全溫度證明用 fixed-a low residual 真正的 poly(L)exp(O(sqrt(aL))) bound，不能用粗 exp(14L) 預算代替。配合 summable full exterior budgets，完整 modular updates 在上半平面緊集絕對收斂，極限精確 S,T 不變。Prescribed scalar b 不進入 continuum cells，其餘 nodes>L≥b，所以 exact gap 為 κa。

全部 constants 在 a→∞ 前固定。N_a=ceil(a)、n_a=floor((2+d)a)、tail ceilings、integer-spin row jumps 不限制 a 的格點或子序列。合併所有 eventual thresholds 得 a_0(κ)，完成主定理。

## 8. 新的全 source 模型定理與尚缺 lemma

完整證明在 `global_model.md`。核心新公式為
\[
 \boxed{h_{s,\beta}(x)-U_\beta(x)
 =\frac{\sqrt x}{\pi}\int_x^s
 \frac{\mathcal I(r,\beta)}{r\sqrt{r-x}}\,dr,}
\]
\[
 \mathcal I(r,\beta)=4\pi\sqrt{\beta-r}
 -q\beta\mathbf E(1-r/\beta).
\]
I 對 r 嚴格遞減。在 0<β<(4π/q)² 時，其唯一零點 s_c 同時是對固定 source x<s_c 的最佳 target 起點。對全部 source 分離程度，存在 s>x 使 h_(s,β)(x)>U_β(x)，**當且僅當** x<s_c(β)。再對 β 最佳化，得到模型的全域 source threshold κ_sat(q)，不是只有局部 edge。

在 I(s_c)=0 的退化邊緣，還有
\[
 h_{s_c,\beta}(x)-U_\beta(x)
 =\frac{-4\mathcal I'(s_c,\beta)}{3\pi\sqrt{s_c}}
 (s_c-x)^{3/2}+o((s_c-x)^{3/2}),
\]
其係數正；此前 leading square-root coefficient 為零時未處理的符號，現在得到解析答案。

數字的地位：

- .14235：本輪有限譜構造的條件性下界。
- .142341696493…：舊 q_0=12.567 的飽和模型 source threshold。
- .142351664446…：新 q_1=12.56656 的飽和模型 source threshold。

本輪的 .14235 高於舊模型值，並無矛盾：nonraw gauge coefficient 已合法下降，且舊模型本來就不是全譜上界。也不能把新模型值當成 κ_* 的右端點。

仍缺的 bridge 現在更明確：全 compact source 上的 strict Dirichlet margin 已可由 Abel formula 定量保證；尚需把任意給定 margin 的飽和解，逼近成固定 g>0、ρ<1、z<β、有限 Vbg/P/d 和正零點測度，並同時維持全部 source/circle 誤差及同一 P2 的 complex cap/q_(ν,D)<q 條件。固定 M 時不能自動令 ρ→1。本文不用這個未證 bridge。

仍未完成 P1–P4 的 independent foundational audit、數值 a_0、actual quantiles/MWK moments/primary nodes/spectrum、所有 finite charts 的最優值或 κ_* 真值。沒有證 .15。全 source 飽和模型 theorem 不限制不同補償支撐拓撲、不同背景或其他存在性方法。

## 9. 重現和證據範圍

```
python3 verify.py --output validation.json --certificate-output certificate.json
python3 check_saved_certificates.py --output certificate_recheck.json
python3 verify_global_model.py --output global_model_validation.json
```

主證書 61/61；獨立 Fraction checker 重核 386 個 potential coefficient 關係、41 個 target-gauge coefficient、386 個 source polynomial coefficient、357 個完整 source boxes，以及97個 finite Fourier coefficients 與全角度 l1 inequality。它還以另一套有理算術核對新的 proof-only ν、q_(ν,D)² 與 relative-remainder inequality；不重新證明 transcendental enclosures 或 P1–P4。

模型常數另有 11/11 checks；Abel identity 與全域定理由解析證明，不以有限積分取樣代替。主 verifier 使用與前輪相同的 80 位小數 integer outward arithmetic，没有靠提高 precision 來宣稱解析改善。gauge 的40個有理係數由 finite linear design 得候選，再逐項重新驗證 residual。

`prepare_background.py` 和 `design_gauge.py` 可以重現候選設計；主存在命題只依賴 verify.py 中已固定的係數與證書，不依賴 numerical solver 的狀態。

原始 inputs、read scopes 和檔案 hashes 見 `provenance.json`。主要原始 source：固定 S2、R11，前輪完整 report/code/certificate；P1/P3/P4 的其他版本來源沿用保存在 inputs/provenance.json 的 ledger。

## 附錄 A：本輪固定 gauge 的全部有理係數

P(ξ)=Σ_(j=1)^40 p_jξ^j，以下有限小數精確解讀。與 verify.py 中 GAUGE 一致。

| j | p_j |
|---:|---:|
| 1 | 0.173921272462776448863011 |
| 2 | -0.051722821503813091779512 |
| 3 | 0.013327205186800914838148 |
| 4 | -0.006520148185138726552762 |
| 5 | 0.002215621063393507286967 |
| 6 | -0.001282580634878380161752 |
| 7 | 0.000482848522873896450229 |
| 8 | -0.000308522219959214263626 |
| 9 | 0.000121625456766330728200 |
| 10 | -0.000083453441841623272177 |
| 11 | 0.000033570889464971480039 |
| 12 | -0.000024394060957904354811 |
| 13 | 0.000009872453467219868552 |
| 14 | -0.000007536090469999072629 |
| 15 | 0.000003041839316737130624 |
| 16 | -0.000002426866042580222022 |
| 17 | 0.000000971375933170578457 |
| 18 | -0.000000807244514925713477 |
| 19 | 0.000000319113952549478978 |
| 20 | -0.000000275574652890522696 |
| 21 | 0.000000107273417750172083 |
| 22 | -0.000000096099263563625141 |
| 23 | 0.000000036753868543494353 |
| 24 | -0.000000034113240269005795 |
| 25 | 0.000000012795636314489833 |
| 26 | -0.000000012293411062484751 |
| 27 | 0.000000004515843458553800 |
| 28 | -0.000000004487890903807590 |
| 29 | 0.000000001612548669304155 |
| 30 | -0.000000001656875657688777 |
| 31 | 0.000000000581725063677760 |
| 32 | -0.000000000617746603211244 |
| 33 | 0.000000000211741363371995 |
| 34 | -0.000000000232329488935648 |
| 35 | 0.000000000077681903851603 |
| 36 | -0.000000000088055171420755 |
| 37 | 0.000000000028699555418752 |
| 38 | -0.000000000033605483016978 |
| 39 | 0.000000000010669489412578 |
| 40 | -0.000000000012905373698767 |
