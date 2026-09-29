# 從局部邊緣到全 source：飽和 Dirichlet 模型的 Abel 公式

日期：2026-09-28。這是獨立的解析模型定理，**不是所有模不變譜的上界**，也不是有限構造存在性的替代證明。它不依赖 P1–P4；這些 operator inputs 只用於另一本 `report.md` 的有限存在構造。

## 1. 定義

固定 q>0、β>0，令
\[
 U_\beta(x)=4\pi\sqrt x+q\sqrt{\beta(\beta-x)},\qquad
 C_\beta=4\pi\sqrt\beta,\qquad0\le x\le\beta.
\]
對 0<s<β，在
\[
 D_s=\mathbb C\setminus(( -\infty,0]\cup[s,\infty))
\]
取 bounded harmonic function h_(s,β)，其邊界在 [s,β] 為 U_β，在其餘兩條割線上為 C_β。上下岸採相同的實值資料。明確定義如下：對實 0<x<s，設
\[
 Y=\sqrt{\frac{x}{s-x}},\qquad t_\beta=\sqrt{\frac\beta{\beta-s}},
\]
\[
 B_s(t)=\begin{cases}
 C_\beta,&|t|<t_\beta,\\
 U_\beta\!\left(\dfrac{st^2}{t^2-1}\right),&|t|\ge t_\beta.
 \end{cases}
\]
則
\[
 h_{s,\beta}(x)=\frac1\pi\int_{\mathbb R}
 B_s(t)\frac{Y}{Y^2+t^2}\,dt. \tag{1}
\]
其保角映射是 sqrt(z/(s-z))，到右半平面。邊界資料有界且連續（包括 β 處），故 Poisson 公式給出相應的唯一 bounded solution。

前輪已證的局部係數是
\[
 \mathcal I(s,\beta)=4\pi\sqrt{\beta-s}
 -q\beta\mathbf E(1-s/\beta). \tag{2}
\]
本文把它提升成全域 shape derivative 和精確 Abel transform。

**橢圓積分 convention：**
\[
 \mathbf E(m)=\int_0^{\pi/2}\sqrt{1-m\sin^2\theta}\,d\theta,
 \quad \mathbf K(m)=\int_0^{\pi/2}\frac{d\theta}{\sqrt{1-m\sin^2\theta}}.
\]
這裡 m 是 parameter，不是 DLMF 的 modulus k；m=k²。

## 2. 精確 shape derivative

### 命題 1

對每個 0<x<s<β，
\[
 \boxed{\partial_s h_{s,\beta}(x)
 =\frac{\sqrt x}{\pi s\sqrt{s-x}}\,\mathcal I(s,\beta).} \tag{3}
\]

**證明。** 從 (1) 對 t 分部積分，使用 U_β(β)=C_β，得到
\[
 h_{s,\beta}(x)=U_\beta(s)
 +\frac2\pi\int_s^\beta U_\beta'(u)
 \arctan\sqrt{\frac{u(s-x)}{x(u-s)}}\,du. \tag{4}
\]
此式在 s<β 下所有端點奇性可積。u↓s 時 arctan→π/2；u↑β 時 U'(u)=O((β-u)^(-1/2))。

直接微分得
\[
 \partial_s\arctan\sqrt{\frac{u(s-x)}{x(u-s)}}
 =\frac{\sqrt{ux}}{2s\sqrt{s-x}\sqrt{u-s}}. \tag{5}
\]
對固定 0<x<s<β，在 s 的小鄰域內用 lower-endpoint substitution u=s+v² 可以嚴格化 Leibniz 微分；(5) 的端點奇性為 (u-s)^(-1/2)，與另一端的 (β-u)^(-1/2) 都可積。下限項恰好抵消 (4) 前面的 U'(s)。因此
\[
 \partial_s h_{s,\beta}(x)
 =\frac{\sqrt x}{\pi s\sqrt{s-x}}
 \int_s^\beta\sqrt{\frac{u}{u-s}}U_\beta'(u)\,du.
\]
第一個 derivative term 積分是 4πsqrt(β-s)。第二個代換 u=s+(β-s)sin²θ 給 qβ E(1-s/β)。所以積分就是 I(s,β)。□

### 命題 2：精確 Abel 公式

對全部 0<x<s<β，
\[
 \boxed{h_{s,\beta}(x)-U_\beta(x)
 =\frac{\sqrt x}{\pi}\int_x^s
 \frac{\mathcal I(r,\beta)}{r\sqrt{r-x}}\,dr.} \tag{6}
\]

**證明。** 從 (4) 以 dominated convergence 取 s↓x，得到 h_(s,β)(x)→U_β(x)。對 (3) 從 r=x 積分到 s；I 在 [x,s] 連續，下端的 square-root singularity 可積，得到 (6)。□

這不是 edge expansion；它控制所有 source/target 分離程度。

## 3. 全 source 的最佳 target 起點

對固定 β，
\[
 \partial_s\mathcal I(s,\beta)
 =-\frac{2\pi}{\sqrt{\beta-s}}
 +q\frac{\mathbf E(m)-\mathbf K(m)}{2m}<0,
 \quad m=1-s/\beta. \tag{7}
\]
這裡 E(m)<K(m) 對 0<m<1 直接由 integrands 比較可見。

又
\[
 \mathcal I(0+,\beta)=4\pi\sqrt\beta-q\beta,\qquad
 \mathcal I(\beta-,\beta)=-\frac\pi2q\beta.
\]
若 β≥(4π/q)²，I(s,β)<0 對所有 s>0；(6) 立即給 h_(s,β)(x)<U_β(x)。

若 0<β<(4π/q)²，存在唯一 s_c(β)∈(0,β) 使 I(s_c,β)=0。

### 定理 3：固定 β 的完整判據

1. 對 0<x<s_c(β)，函數 s↦h_(s,β)(x)、x<s<β，在 s=s_c(β) 取得唯一最大值；該最大值嚴格大於 U_β(x)。
2. 對 s_c(β)≤x<s<β，有 h_(s,β)(x)<U_β(x)。
3. 因而
\[
 \boxed{\exists s\in(x,\beta):h_{s,\beta}(x)>U_\beta(x)
 \iff x<s_c(\beta).} \tag{8}
\]

**證明。** (3) 的前因子正，而 I 對 s 嚴格遞減且只變號一次，給唯一最大點。若 x<s_c，(6) 於 s=s_c 的 integrand 在 (x,s_c) 嚴格正。若 x≥s_c，则任意 r>x 都有 I(r)<0，再用 (6)。□

所以 source 遠離邊緣並不能在這個飽和模型內突破 s_c。這比前輪只排除「source 足夠靠近 target 左端」更強；它仍然只限制這個明確的模型。

## 4. 全區間的定量正餘量；零 edge coefficient 也可以處理

若 I(s,β)>0，則由 I(r,β)≥I(s,β)、(6) 和 elementary integral，
\[
 \boxed{h_{s,\beta}(x)-U_\beta(x)
 \ge\frac{2\mathcal I(s,\beta)}\pi
 \arctan\sqrt{\frac{s-x}{x}}>0.} \tag{9}
\]
右側隨 x 增加而減小。因此對任何固定 0<ℓ≤κ<s，其在 [ℓ,κ] 上的 uniform lower bound 可以直接取 x=κ 的值；不需要 source grid。

在臨界 s=s_c、I(s_c)=0 的情形，(7) 還給
\[
 -\mathcal I'(r,\beta)\ge2\pi/\sqrt\beta,
 \qquad \mathcal I(r,\beta)\ge\frac{2\pi}{\sqrt\beta}(s_c-r).
\]
將它代入 (6)，精確積分得到
\[
 \boxed{h_{s_c,\beta}(x)-U_\beta(x)
 \ge\frac4{\sqrt\beta}\left[
 s_c\arctan\sqrt{\frac{s_c-x}{x}}-\sqrt{x(s_c-x)}\right]>0.} \tag{10}
\]
方括號對 x 的導數為 -sqrt((s_c-x)/x)<0，且在 x↑s_c 時趨零，因此它在每個 x<s_c 嚴格正。

更精確地，對固定 β 的臨界邊緣，(6) 給
\[
 \boxed{h_{s_c,\beta}(x)-U_\beta(x)
 =\frac{-4\mathcal I'(s_c,\beta)}{3\pi\sqrt{s_c}}
 (s_c-x)^{3/2}+o((s_c-x)^{3/2}).} \tag{11}
\]
證明是置 r=x+v，對 I 在 s_c 作一階 Taylor，並用
∫_0^ε(ε-v)v^(-1/2)dv=4ε^(3/2)/3。

這同時解析處理了前輪 I=0 時 leading sqrt coefficient 無法判斷的情形。它也說明逼近臨界值時 uniform margin 為何快速縮小。所有這些結論都是對 h 的模型結論，不是 actual spectrum 的 entropy 或 degeneracy 漸近。

## 5. 對全部 β 和全部 source 分離距離的模型上界

在臨界點令 m=1-s_c/β。由 I=0，
\[
 \beta=\left(\frac{4\pi}{q}\right)^2\frac{m}{\mathbf E(m)^2},
 \quad
 s_c=\left(\frac{4\pi}{q}\right)^2
 \frac{m(1-m)}{\mathbf E(m)^2}. \tag{12}
\]
上一節的完整判據，將對所有 β,s 的 source 可行性化成 s_c 的最大值。

令 D(m)=(1-m)K(m)-mE(m)。對 F(m)=m(1-m)/E(m)²，
\[
 \frac{F'(m)}{F(m)}=
 \frac{D(m)}{m(1-m)\mathbf E(m)},
 \qquad
 D'(m)=\frac{(1-3m)\mathbf E(m)-\mathbf K(m)}{2m}<0.
\]
且 D(0+)=π/2，D(1-)=-1。所以唯一根 m_* 給全 0<m<1 的唯一最大值。

### 定理 4：飽和模型的全域 source threshold

令
\[
 \kappa_{\rm sat}(q)=\left(\frac{4\pi}{q}\right)^2
 \frac{m_*(1-m_*)}{\mathbf E(m_*)^2}.
\]
則對任意 x>0，
\[
 \boxed{\exists\beta>s>x:\ h_{s,\beta}(x)>U_\beta(x)
 \iff x<\kappa_{\rm sat}(q).} \tag{13}
\]
對任何 compact source [ℓ,κ]、κ<κ_sat，右側也可同時對整段成立，並具有 (9) 或 (10) 的正 uniform margin。

這個 threshold **不是只對局部 edge**。但它仍不是 κ_* 的上界，不限制所有 finite charts、非飽和/不連通補償支撐、不同背景或其他 operator。

## 6. 嚴格常數與有限構造的區別

主程式不使用橢圓積分黑箱。令 a_n=binom(2n,n)²/16^n，使用
\[
 \mathbf K(m)=\frac\pi2\sum_{n\ge0}a_nm^n,\qquad
 \mathbf E(m)=\frac\pi2\left[1-\sum_{n\ge1}\frac{a_n}{2n-1}m^n\right].
\]
截到 384 階，a_n≤1 給幾何尾項；兩個精確有理端點的異號和 D 的嚴格單調性包住唯一 m_*。

結果：

- 舊 q=12.567：κ_sat=0.142341696493233156896061945782…。
- 本輪 nonraw gauge q=12.56656：κ_sat=0.142351664446740355838728526403…。
- 本輪固定有限譜 certificate：K=0.14235。不是直接把模型值當作有限譜存在端點。
- 假想 q=4π 的同一模型：κ_sat=0.14235595519466931115…；這裡沒有聲稱 q=4π 的完整 operator theorem。

對本輪固定 β=.3561546、s=.142351、κ=.14235，(9) 給整段 [ℓ,κ] 的明確 lower bound
\[
 h_{s,\beta}(x)-U_\beta(x)\ge
 2.2881503115401751\ldots\times10^{-8}.
\]
它是模型的 margin；有限構造另行得到约 1.9556×10^(-8) 的 target rate 餘量。

## 7. 尚缺的 bridge，現在精確剩下哪一部分？

全 source strict positivity 的那部分已由 (9)–(13) 解決；不能再把它列為只知局部 edge 的未證前提。

但是，仍缺從任意給定正 source margin 到**可用的有限構造**的量化逼近：找固定 g>0、ρ<1、z<β、有限 V_bg≤U、P,d,m，使有限 harmonic envelope 在整段 source 逼近 h_(s,β)、在整個外圓周保持相應上界，誤差各小於給定 margin/4，同時保持複數 image 的 D cap、scalar branch 路徑及 q_{ν,D}<q。尤其固定 M 時不能不核查地令 ρ↑1、z↑β。

本文不使用這個未證 bridge 來證明 κ_*≥κ_sat。新的 κ_*≥.14235 只由 `verify.py` 的有限係數與完整 source/circle estimates 證明。

## 8. 重現及來源

```
python3 verify_global_model.py --output global_model_validation.json
```
11 個 arithmetic checks 驗證模型常數、唯一根包絡、舊/新 q 的區別，以及 (9) 在表列 source 的正餘量。shape derivative、Abel formula、global maximization 和單調性由上文解析證明，而不是取樣。

原模型與 Poisson formula：`inputs/edge_analysis.md`，固定前輪附件。
橢圓積分定義、導數與 parameter/modulus convention：NIST DLMF §§19.2、19.4、19.5。此文使用的新增 shape derivative、Abel formula 和全域 source 定理均在本文推導。
