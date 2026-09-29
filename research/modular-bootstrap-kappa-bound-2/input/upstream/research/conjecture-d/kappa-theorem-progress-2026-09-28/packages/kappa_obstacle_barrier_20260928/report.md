# 下界 0.142351 與任意有限實補償支撐的超調和障礙

日期：2026-09-28。Repository：`chimingchang/modular-bootstrap`。固定 commit：
`9116027bf2876591a0283459e8a1dd0d26270f43`。

只新增本地研究檔，沒有修改 manuscript 或 repository。這是作者側解析證明與
嚴格算術核查，不是獨立審稿或 proof-assistant formalization。

## 0. 兩項結果的不同邏輯地位

**有限存在定理（相對原 P1–P4）。** 對每個固定
\[
 0<\kappa\le K=\frac{142351}{1000000}=0.142351,
\]
存在有限 a_0(κ)，使**所有實數** a≥a_0(κ) 都有
\[
 Z_{a,\kappa}\in\mathcal U_{12a+1},\qquad
 \widehat E_1(Z_{a,\kappa})=\kappa a.
\]
首層仍可取 multiplicity-one scalar，其餘非真空 primaries 嚴格高於 gap。
故 κ_*≥.142351。相較上一輪 .14235 增加 10^(-6)。
這一小幅數值提升沿用原有限-gauge 機制，重新選取 s,z,d,P 並驗證所有條件；
不宣稱只是參數微調本身構成新的解析機制，也不宣稱 numerical a_0 變小。

**新增的主要解析定理**在 `obstacle_barrier.md`。它證明臨界飽和解可以跨
接觸割線延伸為一個最小 superharmonic majorant。由此得到：任意有限實補償
區間（可以不連通）、任意內部 regular 外域與 bounded harmonic gauge，
只要仍滿足本文系列使用的兩個嚴格 exponential-envelope inequalities，
就必須 κ<K_env(q)。在 q=12.56656 時，K_env=.14235166444674035…。

這個障礙**比前輪只處理飽和單區間 family 更強**，直接涵蓋原有限 chart 的
harmonic inequalities；但它仍然**不是 κ_* 的上界**，不能限制不經過此
harmonic envelope 的所有模不變譜或其他存在方法。

### 0.1 原有條件性

- **P1：canonical/spectral。** 固定 canonical continued kernel 的 symmetry、
  uniform all-spin arithmetic estimates、完整 modular completion 和 ordinary-measure
  spectral identities；MWK 的 vacuum factorization、signed remainder、scalar-origin
  integrability；scalar threshold −6。
- **P2：同一 shaped inverse/anchor。** 固定 R11 的 Ω_B positive compression、
  ordinary-measure inverse、all-spin anchor、real observations、analytic-part bounds、
  normalization 與全部 exterior points 的 estimates。M=10^16 的 actual operator 不變。
- **P3：integer design。** 固定 S4 的 quantitative unit-weight theorem、exact
  integer-mass endpoint 和 positive-inset/half-open nodes，適用有 variation reserve
  的 signed functional。
- **P4：真正的 tail repair。** 固定 CG 的 rectangular band、scalar [2C,3C]
  anchor 和完整 short-cell bound，常數 373000，對全部實數 C≥2 成立，包含
  direct anchor。它與 initial shaped operator 各用自己的 estimates。

P1–P4 未在本輪被獨立全盤重證。主算術和 Fraction checker 不是 foundations
的證明。本輪不增加 new-source exterior smallness 的未證假設。
能量 e 始終表示 Ē=Δ−a，c_L=c_R=c=12a+1；譜類是唯一真空、正整數 primary
重數、整數 spins、e≥|J|、計重數的局部有限性、全正溫度收斂、精確 S,T 不變。

### 0.2 本輪核查

透過 Files 完整讀取前輪 `report.md` 590 行、`global_model.md` 234 行及
`provenance.json` 174 行。從原 ZIP 取得 dependencies，實際重跑前輪 61/61
及 independent Fraction checker；validation/certificate 與保存結果逐 byte 相同。
重新從 GitHub 讀取固定 commit 的 R11 235–505 行，回傳 blob
`852be21957ac90e0752c163d6cba5d5e2eb4de10`。
其餘原 S2/D/S4/CG/PORT 按保存在 inputs/provenance.json 的 fixed ledger 繼承，
不聲稱 fresh full audit，也沒有讀取 unpinned main。

## 1. 新固定参数

全部有限小數都是精確有理數：

| 量 | 值 |
|---|---:|
| K | .142351 |
| β | .3561546 |
| s | .14235135 |
| z | .3555046 |
| ℓ | .07 |
| g | 10^(-10) |
| ρ | .999999 |
| zero mass m | 2 |
| d | .670121621065589717563370 |
| α=m+d | 2.670121621065589717563370 |
| nonraw q | 12.56656 |
| legacy deep/anchor q_0 | 12.567 |
| proof-only ν | 628327950 |
| actual observation M | 10^16 |
| complex root cap D | 10^6 |
| background binomial order | 192 |
| analytic gauge degree | 40 |
| circle Laurent degree | 96 |
| initial safe decay δ | 10^(-10) |

κ 在 a→∞ 前固定，b=κa、B=βa。s−K=3.5×10^(-7) 固定為正，不隨 a 縮小。

定義
\[
 \Omega_B=\{e>0,e\ge|J|:\sqrt{e+J}+\sqrt{e-J}\le2\sqrt B\},
 \qquad\tau_J=B+J^2/(4B).
\]
Relevant input rows |J|≤Ka；output rows 不截斷。所有 rows 共用 scalar-β chart
\[
 Y(x)=\sqrt{\frac{x-g}{\beta-x}},\quad S=Y(s),\quad Z=Y(z),\quad c=\sqrt{SZ},
\]
\[
 \xi(x)=\frac{Y(x)-c}{Y(x)+c},\qquad
 \omega=\frac{\sqrt Z-\sqrt S}{\sqrt Z+\sqrt S}.
\]
其 inverse 是
\[
 x(\xi)=\frac{g+\beta y^2}{1+y^2},\qquad y=c\frac{1+\xi}{1-\xi}.
\]
Target [s,z] 映到 [−ω,ω]，|ξ|≤ρ 的整個反像位於合法雙割線域內。
在 source 上令 v(x)=−ξ(x)、η(x)=acosh(v(x)/ω)、r(x)=exp(−η(x))。
本輪
\[
 \omega=.685217967199644176916\ldots,\qquad
 \eta(K)=.001259125160560015542\ldots,
\]
\[
 \log[\rho/v(\ell)]>.22741708>0.
\]

## 2. 原完整 nonraw lemma 的全部適用條件

此處是同一 P2 actual inverse/anchor，沒有更換算子。
令 m_y=c(1−ρ)/(1+ρ)、M_y=c(1+ρ)/(1−ρ)、T_+=β+K²/(4β)。整個 disk 有
\[
 \Re y\ge m_y>0,\quad |y|\le M_y,
 \quad |u_J|^2/\tau_J\le1+(2m_y)^{-1}<228920<D,
\]
其中 u_J=√(τ_J−E) 取 Re u_J>0。從 τ_J 到 E 的 scalar reconstruction segment
保持同一半平面或正實軸，且
\[
 |z_\lambda|\ge\frac{2\sqrt{g\beta}}{T_+}\frac{m_y}{1+M_y^2}
 >9.22134\times10^{-25}>0.
\]
其固定前因子 <10^60。這些 tiny distances 在 a→∞ 前固定；本輪不給 a_0。

保留 high-ellipse parameter 101/100、G_0=6252004 及原 normalization
I_B≥exp(−25.2B)。用同一 proof-only ν，
\[
 \nu\log(101/100)-G_0-54-12.6=.3867928525014493\ldots>1/4,
\]
\[
 q_{\nu,D}=\frac{2\nu}{\sqrt{M-1-D}}
 =12.566559000628328578\ldots<q.
\]
完整 complex targets 仍在原 analytic ellipse。

理由與前輪命題 1 相同：exact Chebyshev identity 控制 propagation exp(NG)，
N=ceil(ν√(Bτ_J))，保留 observation/remainder 的共同因子，relative remainder
以正 margin 衰減。Scalar 的 A(z)+c′√z 用 exact reconstruction，不誤稱 rank
已被 weighted moments 消去。Complex E 只指 analytic Hilbert column，不是
complex-energy Borel atom。Energy duality 給 √Q_E bound；同一 normalization
在 ζ 與 actual anchor numerator 間相消。

真正 nonraw column 是
\[
 \mathcal N_B=-(\mathcal R f_E)
 -\zeta_B(E,J)[(\mathcal R\theta_B)+\psi_B^{\rm num}], \tag{1}
\]
**含 direct anchor numerator**。因此在整個 disk 與全部 exterior points，
\[
 \sup_{\rm exterior}\sup_{|\xi|\le\rho}
 \frac{|W_{0,J}(E(\xi))\mathcal N_B|}{H_{a,j}(e)}
 \le P(a)e^{-4\pi a\sqrt\beta},\quad
 W_{0,J}(e)=e^{-q\sqrt B\sqrt{\tau_J-e}}. \tag{2}
\]
沒有 projection 後再乘 worst inverse norm。Raw 留到實軸 TV 處理。
Deep 和 extra anchors 仍使用 q_0，而不是把 q 的 complex estimate 擅自套到 origin。

## 3. 背景、正零點測度與精確補償

令 U(x)=4π√x+q√(β(β−x))。寫 w=ξ/ω，
\[
 x(w)=\frac{g(1-\omega w)^2+\beta c^2(1+\omega w)^2}
 {(1-\omega w)^2+c^2(1+\omega w)^2}.
\]
設 R_c=(c²−1)/(c²+1)、D_0=1+ω²，
\[
 A_0=\frac{4\pi\sqrt\beta c+q\sqrt{\beta(\beta-g)}}{\sqrt{1+c^2}},
 \quad A_1=\frac{\omega[4\pi\sqrt\beta c-q\sqrt{\beta(\beta-g)}]}{\sqrt{1+c^2}},
\]
\[
 \widehat h(w)=\frac{2R_c\omega w+\omega^2(w^2-1)}{D_0},
 \quad H=2R_c\omega/D_0<1.
\]
本輪 R_c>ω，故 |hhat|≤H 於全 target。
定義精確 degree-385 polynomial
\[
 \mathsf V(w)=\frac{A_0+A_1w}{\sqrt{D_0}}
 \sum_{j=0}^{192}(-1)^j\frac{\binom{2j}{j}}{4^j}\widehat h(w)^j
 -\varepsilon_{192},
\]
\[
 \varepsilon_{192}=\frac{A_0+|A_1|}{\sqrt{D_0}}\frac{H^{193}}{1-H}
 <1.476\times10^{-13}.
\]
丟掉 sqrt(x) 中正 g 項並扣除完整二項尾項，得到 \mathsf V≤U∘x 於整個 target。
這不是 polynomial fitting；ε 只指二項截斷，不是整個 U−V 差距。

取附錄的固定 degree-40 P(ξ)，令
\[
 V(w)=\mathsf V(w)-P(\omega w)=\sum_{j=0}^{385}v_jT_j(w).
\]
嚴格 finite coefficient certificate 給
\[
 \sum_{j\ge1}j|v_j|<1.865051390004671<2.
\]
所以
\[
 d\lambda(w)=\frac{2-\sum_{j\ge1}jv_jT_j(w)}{2\pi\sqrt{1-w^2}}dw
\]
是正 probability measure；其分子全區間 >.134948609995329。
此 measure 只描述 multiplier zeros，不是 primary spectrum。

以 N_a=ceil(a) 個等質量分位區間重心作 roots，平方後生成 M_a(ξ)。
原 quantile lemma 給全 target/circle 上 M_a≤C(1+a)^8exp(a\mathscr V)，
source 端 M_a^(-1)≤C′exp(−a\mathscr V)。其理由是 CDF discrepancy≤1/N、
截斷 log 的 variation 和 1/2-Hölder mass bound；source 下界是逐 bin Jensen。
不以弱收斂取代 uniform one-sided bound。

質量 2λ 的 potential 精確為
\[
 \mathscr V(\omega w)=2\log(\omega/2)+V(w)-v_0,
\]
\[
 \mathscr V(\zeta)=2\log(\omega/2)+2g_\omega(\zeta)
 +\sum_{j\ge1}v_j\Re\mathcal Q(\zeta)^{-j}.
\]
這由有限 Fourier-log orthogonality 直接證明。

令 n_a=floor((2+d)a)、W_(a,J)=W_(0,J)M_a exp(aP)。對 ordinary signed source
σ_J=[μ^MWK_(a,J)]_(max(ℓa,|J|),b]，以 ordinary-dξ Legendre reproducing kernel
L_n 定義
\[
 h_J(e)=\mathbf1_{[sa,za]}W_{a,J}(e)\frac{d\xi(e/a)}{de}
 \int L_n(\xi(e/a),\xi(e'/a))W_{a,J}(e')^{-1}d\sigma_J(e'),
 \quad\nu_J=h_Jde-\sigma_J.
\]
對全 analytic tests f，F(ξ)=W(E(ξ))f(E(ξ))，精確有
\[
 \int f\,d\nu_J=-\int W_{a,J}(e')^{-1}
 [F-\Pi_nF](\xi(e'/a))\,d\sigma_J(e'). \tag{3}
\]
普通 mass、central、scalar rank 未被聲稱單獨消去。Reciprocal 在有限 a 的有限
零點集可不定義；没有 atoms，積分以 a.e. 約消或有限 kernel sum 定義。

## 4. Cauchy 配對、全 source 與全 circle

在 I=[−ω,ω] 外令 Q=ξ/ω+√((ξ/ω)^2−1)、|Q|>1，g_ω=log|Q|。Cauchy–Legendre lemma
\[
 |F(x)-\Pi_nF(x)|\le C(n+1)^2e^{n\eta(x)}
 \max_{|\zeta|=\rho}\{|F(\zeta)|e^{-ng_\omega(\zeta)}\}
\]
保留同一圓周點的配對。它由 monic Chebyshev interpolation 的 Cauchy remainder
及 Π_n reproduction 證明；不把兩個 supremum 相乘。其 constants 只依固定幾何，
適用隨 a 變化的完整 tests。

完整 scalar-source action 是
\[
 \Psi_t(x)=U_t(x)+d\eta(x)-F_v(r(x))-P(-v(x)),
 \quad F_v(r)=\sum_{j\ge1}v_j(-r)^j,
\]
\[
 U_t(x)=2\pi(\sqrt{x+t}+\sqrt{x-t})+q\sqrt{\beta(T-x)},
 \quad T=\beta+t^2/(4\beta).
\]
零點質量2所帶的η/g成本與projection degree的相同部分抵消，其餘reciprocal
costs全部保留。令 E(x)=|η′(x)|，原精確log derivative給
\[
 E'/E\ge1.68624953263444560\ldots>0
\]
於整段 [ℓ,K]，沒有假設 Y 處處凸。

設
\[
 \mathcal B(r)=d+\sum_{j\ge1}jv_j(-r)^j+
 \frac\omega2(r^{-1}-r)P'[-\omega(r+r^{-1})/2].
\]
在任一閉子區間 [L,R]，對完整 r-box 作 outward inclusion，不假設 B 單調。
以 m_E(x)=2π/√x−q√β/(2√(β−x)) 的遞減性取得
\[
 \Psi_t'(x)\ge m_E(R)-E(R)[\sup\mathcal B([r(L),r(R)])]_+.
\]
**624 個無縫有理閉區間**的嚴格證書給
\[
 \Psi_t'(x)\ge .000026565256445635760849\ldots>10^{-5}. \tag{4}
\]
這不是檢查625個導數點值。固定spins的單側edge limits也被涵蓋。

由 Jensen，∂_(t²)A(x,t)≤−π/(2x^(3/2))；本輪source的strict margin為正。
另對 U_t(K)−U_t(y) 作差，repair-square-root差的derivative非正，得到
\[
 U_t(K)\le U(K),\qquad
 U_t(K)-U_t(y)\le U(K)-U(y),\quad s\le y\le z.
\]
所有chart/quantile/gauge項不依spin，因此source與target/background均由scalar控制。

令 S_*=Ψ_0(K)。Target cancellation給
\[
 F_C=S_*-v_0=-2.5176131548032501966\ldots\times10^{-9}. \tag{5}
\]
圓周函數為
\[
 \mathcal H(\zeta)=-dg_\omega(\zeta)+\sum v_j\Re Q(\zeta)^{-j}+\Re P(\zeta).
\]
附錄gauge由同一finite Fourier matching產生候選，再用固定有理數重新驗證。
Exact Laurent series及其非負係數尾項，截到degree96，給完整圓周
\[
 \sup_\varphi|\mathcal H(\rho e^{i\varphi})-h_0|
 <1.181968938582\times10^{-10}.
\]
所有無窮尾項總量 <1.340×10^(-18)。沒有角度網格。
因此完整nonraw rate滿足
\[
 F_N=S_*+\sup\mathcal H-4\pi\sqrt\beta
 \le-2.3994162609451199900\ldots\times10^{-9}. \tag{6}
\]

## 5. 完整初始化、所有實數 a 與整數化

Raw 不在同一complex domain估計。先獨立由(5)得到補償ordinary-TV≤P(a)exp(4πa√z)，
再用physical real kernel bound |R_(jJ)(e,E)|≤D_0(1+logB)√(eE)，得到全外域
rate 4π(√z−√β)。Deep與extraanchors仍用q_0=12.567的原arbitrary-input estimate。
Origin用獨立可積bound，six-anchor bound用固定B下positive scalar input→0的極限；
不逆origin atom，也不把六份anchor視為免費。

| 項目 | 已證 upper rate |
|---|---:|
| 全target | −2.5176131548032501966…×10^(-9) |
| 完整nonraw，全circle | ≤−2.3994162609451199900…×10^(-9) |
| Raw real-TV | −.00684655709325386036… |
| Deep，q_0 bound | −.16278544705702978575… |
| Unit＋six anchors，q_0 bound | −3.02365046275884550895… |

全部與 −δ=−10^(-10) 有嚴格餘量。
取
\[
 \nu_a=-[\mu_a^{\rm MWK}]_{0<e\le\min(b,\ell a)}
 +\sum_J\nu_J+\delta_{(b,0)},
\qquad F_0=F_{\rm MWK}+6\mathcal A_{\Omega_B}
 +\operatorname{Repair}_{\Omega_B}[\nu_a].
\]
Exact identities清空e≤b continuum、插入b的scalar unit、補償一次原threshold−6。
由(2)–(6)和所有strict margins，對每個固定κ≤K及所有充分大實數a，
\[
 \boxed{\sup_{e>b,e>|j|}
 \frac{|\rho_{0,j}(e)-\rho^{\rm MWK}_{a,j}(e)|}{H_{a,j}(e)}
 \le e^{-a/10^{10}}.} \tag{7}
\]
624個source boxes只處理固定normalized變數，不限制a格點。
Quantile的(1+a)^8、projection degree、O(a)inputrows、Jacobian、可積edges只增
polynomial/bounded factors。Output不截斷：S(e,j)>2√B、e≤S²/2在整個半直線
吸收全部前因子。κ≤ℓ時thinlayer自動為零，因此同一formulas涵蓋整段κ。

P1的MWK remainder/H在e≥κa另行一致趨零，最終有|ρ_0−ρ^(1)|≤H/2。
保留P4真正rectangular/scalar-anchor tail，取
\[
 A_{tail}=1500000,\quad D_{tail}=1500002,\quad\epsilon=(2^{20}D_{tail}^6)^{-1},
\]
\[
 H_{a,j}(e)=\epsilon(a+e+1)^{-10}e^{2\pi\sqrt a(\sqrt{e+j}+\sqrt{e-j})}.
\]
Least-front cell(L,V]，V∈[L+1/2,L+1]，取C=L+2、k=ceil(A_tail(a+L))。
全非負degree-k多項式的weighted inequality
\[
 \int\xi^2wp\ge\frac{3d_\xi^2}{4096(k+1)^6}\int wp,
 \qquad d_\xi\ge1/(4\sqrt{L+1})
\]
配對degreecap與ε，使正項至少為invariant error三倍。Variation reserve的
exp(2π√(2aL)) growth僅扣fixed polynomial，對所有L≥κa、大a一致壓過k。
P3給exact integer mass endpoint和positive-inset unit nodes。

P4 fullbound（含direct scalar anchor）
\[
 |r_{C,j}[\nu](e)|\le\|\nu\|_{TV}\sqrt C\,2^{-k}\sqrt e\,
 e^{373000C+5\sqrt e}
\]
給每cell預算≤exp(−3985(a+L))<(2+L)^(-4)/64，總和≤9/128<1/2。
因此閉合invariant。Least-front schedule保護全部已有原子；front每步≥1/2，
有限能域僅有限spins/cells/unitcounts。
全溫度使用fixed-a lowresidual真正的poly(L)exp(O(√(aL)))而非粗exp(14L)，
與summable exterior budgets結合，完整modular updates在緊集絕對收斂。
極限精確S,T不變，唯一vacuum不變，所有primary multiplicities為正整數。
Prescribed b不入continuum cell，其餘nodes>L≥b，所以gap精確κa。
所有constants先固定，取整不限制a子序列；合併eventual thresholds即a_0(κ)。

## 6. 真正的新障礙定理及仍未完成事項

`obstacle_barrier.md`完整證明：臨界飽和解H_β在Ω_β上superharmonic，且
\[
 \Delta H_\beta=\frac{2}{\pi\sqrt x}\int_{s_c}^x
 \frac{I'(r)}{\sqrt{x-r}}dr\,\mathbf1_{(s_c,\beta)}dx\,\delta_0(dy)\le0.
\]
它majorizes U在整個實interval，並在接觸集[s_c,β)精確等於U。
因此任意compact internal domain D、任意有限實補償區間E、bounded-above harmonic h，
若target h≤U而outer sup=M，兩個strict inequalities
\[
 h(x)>U(x),\qquad h(x)>U(x)+M-C
\]
必須x<s_c(β)。證明把h改成h−(M−C)乘outerharmonicmeasure，再與H_β比較。
這直接涵蓋目前有限chart/gauge的同一兩條leadingrate判據。

對所有β最佳化後，q=12.56656的框架上限是.1423516644467403558…；
所有q≥4π的此類框架均不超過.1423559551946693111…。
**這些不是κ_*的上界**：沒有證明所有U_c譜都需要符合該harmonic-envelope系統。

達到.15若仍維持完全相同的U_q、C和兩條harmonic判據，必要
\[
 q<12.2419909575116101500\ldots<4\pi.
\]
這不是宣稱此operator estimate可證；它量化了為何只增加零點、gauge degree或
實補償區間數不足以取得大幅提高。

未完成：P1–P4獨立foundationaudit；數值a_0、actualquantiles/MWKmoments/primary
nodes/spectrum；κ_*真值；更一般且不經此harmonic-envelope的存在方法。
原quantitative saturated-to-finite bridge仍未完成，本輪有限下界不依賴它。

## 7. 重現、核查邊界

```
python3 verify.py --output validation.json --certificate-output certificate.json
python3 check_saved_certificates.py --output certificate_recheck.json
python3 verify_obstacle_constants.py --output obstacle_validation.json
PYTHONPATH=. python3 inputs/verify.py --output prior_replay.json --certificate-output prior_certificate_replay.json
```

主證書61/61；624個完整source inclusion boxes、精確targetlowerpolynomial、全圓周
Fourier l1及完整尾項。獨立Fractionchecker重核386個potential coefficients、41個
P-targetcoefficients、386個sourcecoefficients、624段boxes和97個finiteFouriercoefficients。
障礙常數另有14/14checks；其normaljump和全supporttheorem由解析證明，不由算術代替。

Candidate design使用100-place Decimal線性求解；主定理只依賴附錄固定有理
coefficients和重新驗算的outwardenclosures。探索時曾有24層source細分不足，
後續以完整inclusionboxes進一步細分而通過；這不是把pointgrid加密當成proof。

原inputs及hashes見provenance.json。主arithmetic為標準庫80-place integeroutward
intervals，independentchecker為另一套100-place Fraction包含算術。它們不重證
原operatorfoundations。本文新增的法向導數、superharmonicextension與多區間比較
全部在另一份完整證明中列出。

## 附錄 A：固定 gauge coefficients

P(ξ)=Σ_(j=1)^40 p_jξ^j。下表有限小數精確解讀；主證明不依赖designsolver。

| j | p_j |
|---:|---:|
| 1 | 0.202676962960151790882481 |
| 2 | -0.059930854140753220295986 |
| 3 | 0.017472462600489905088250 |
| 4 | -0.008424051167172851265872 |
| 5 | 0.003236697194543790241896 |
| 6 | -0.001828315804689734239017 |
| 7 | 0.000782447760477463450353 |
| 8 | -0.000482913503636763035645 |
| 9 | 0.000218092568253850635472 |
| 10 | -0.000143054792835081160259 |
| 11 | 0.000066514725417072011869 |
| 12 | -0.000045722020399193007624 |
| 13 | 0.000021593527780120365206 |
| 14 | -0.000015428445224301165018 |
| 15 | 0.000007340514301298709906 |
| 16 | -0.000005423164231587595453 |
| 17 | 0.000002585290272372344081 |
| 18 | -0.000001968024180433993373 |
| 19 | 0.000000936486934370980206 |
| 20 | -0.000000732708142664271865 |
| 21 | 0.000000347078907698299977 |
| 22 | -0.000000278591566911179970 |
| 23 | 0.000000131098582448034983 |
| 24 | -0.000000107806848782080686 |
| 25 | 0.000000050317508081695405 |
| 26 | -0.000000042345969328846520 |
| 27 | 0.000000019578594860748508 |
| 28 | -0.000000016848259854515046 |
| 29 | 0.000000007708680583762609 |
| 30 | -0.000000006778671821809791 |
| 31 | 0.000000003066636648986083 |
| 32 | -0.000000002754133992695013 |
| 33 | 0.000000001231096621693073 |
| 34 | -0.000000001128714960380057 |
| 35 | 0.000000000498222488379330 |
| 36 | -0.000000000466155592959225 |
| 37 | 0.000000000203086257075728 |
| 38 | -0.000000000193855235193238 |
| 39 | 0.000000000083319169457063 |
| 40 | -0.000000000081120034967434 |
