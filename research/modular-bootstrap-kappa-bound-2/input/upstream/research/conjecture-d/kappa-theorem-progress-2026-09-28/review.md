# 2026-09-28：κ 存在下界與方法障礙的核查

來源：[更新後的 Pro 對話](https://chatgpt.com/share/6ab78f4c-5264-83e9-833c-565bbe6f2d7b)。
審查對象為保存的原始附件，固定 commit `9116027bf2876591a0283459e8a1dd0d26270f43`。
本文是本地解析閱讀、算術重現與適用範圍核查；不是 P1–P4 的全盤獨立證明。

## 1. 對主問題的結論

沿用 [主問題的精確定義](../kappa-theorem-goal-2026-09-26.md)，新構造的結論為

\[
\forall\kappa\in(0,0.142351]\quad\exists a_0(\kappa)<\infty\quad
\forall a\in\mathbb R,\ a\ge a_0(\kappa)\quad
\exists Z\in\mathcal U_{12a+1}:\ \widehat E_1(Z)=\kappa a.
\]

因此它給出 **\(\kappa_*\ge0.142351\)**，而非 \(\kappa_*\) 的上界。
原報告甚至保留第一層為 scalar unit，這是比 Theorem 2.2(i) 更強的額外性質，
不是今後最佳化的必要限制。量詞涵蓋整段 κ 與所有充分大的實數 a。

黃金方案的端點為 `(5√5−11)/2 = 0.090169943749474…`。新下界相對提高
`57.869678166…%`。舊構造的 `0.006912…` 或 `1.123358…×10⁻¹⁰` 必要界仍有
其原適用範圍，但沒有與這項新構造矛盾。

| 數字 | 正確地位 |
|---|---|
| `0.142351` | 相對 P1–P4，已給出有限參數、完整估計及延續論證的存在下界 |
| `0.142351664446740…` | 固定 `q=12.56656` 的嚴格調和判據上限 |
| `0.142355955194669…` | 全部 `q≥4π` 的同類判據共同上限；未證它可由有限譜構造達到 |
| `0.411209376108679…` | 採用既有 HMR Virasoro 泛函定理得到的普遍必要界；不是本輪的新文獻結果，也不宣稱文獻最優 |

來源前提分為：P1 canonical completion／譜恆等式／MWK 估計；P2 同一 shaped
positive compression、inverse、anchor 與完整外域估計；P3 定量整數矩匹配；
P4 真正 rectangular／scalar-anchor short-cell repair 的完整估計。
最新核查没有把這些前提自動升格為已獨立重證。

## 2. 提升的實質原因

黃金方案直接估計刪去低能連續譜的絕對值成本。新方案在 gap 以上加入補償
密度，讓刪除項與補償項在完整修補函數上抵消。這改變初始化，並非只換原來
長 cell 的參數。較晚階段的主要機制如下。

1. **加權矩抵消。** 在固定正距離分離的 source／target 區域，用 Legendre
   reproducing kernel 將 signed source 的作用化為解析投影餘項。普通 mass、
   central term、scalar rank 並沒有被冒稱各自為零。
2. **正零點密度與分位實現。** 先設計一個能匹配背景的對數勢，再用等質量
   分位區間的重心作多項式零點。這是 multiplier 的零點，不是 primary nodes。
3. **同一圓周點上的 Cauchy 配對。** 保留 multiplier 增長與插值分母衰減之間
   的相關性。將兩者分別取最壞值會丟失這項改善。
4. **有限 Fourier 消去。** 用 degree-40 解析因子將外圓周上的增長率壓得接近
   常數；所有 source、target、contour 成本均須重新計入。後續降低的是證明
   截斷係數，actual inverse／anchor 保持同一組。

早期 `kappa_star` 報告中的 `κ≤0.1` hard-gap 矩匹配仍缺 HRE。後來的下界
走完整補償與解析估計路線，未把那項未證 HRE 當作新存在定理的前提。

## 3. 已做的解析核查

### 分位多項式

若 `λ(I)≤C|I|^σ`，等質量分箱重心的 empirical CDF 誤差不超過 `1/N`。
截斷對數核的總變差至多 `2 log(D/ε)`，截斷積分誤差為 `O(ε^σ)`。
取 `ε=N^(−1/σ)` 得到整個固定複緊集上的單側上界

\[
|P_N(z)|\le C_E N^{2/\sigma}
\exp\!\left(N\int\log|z-t|\,d\lambda(t)\right).
\]

對支撐外的實 source，`log|z−t|` 對 t 凹，逐箱 Jensen 給相反方向的精確
下界。這足以處理 reciprocal weight；不需要在多項式零點上不可能成立的
雙側 uniform log 漸近。平方及 `N=ceil(a)` 的取整只留下固定次冪前因子。

### Cauchy–Legendre 與 all-spin 估計

以 degree-`n+1` monic Chebyshev 多項式的零點插值，Cauchy 餘式保留
`|F(ζ)| exp(−n g_ω(ζ))` 的共同圓周 supremum。再用 Legendre reproduction
及 source evaluation norm 得所需餘項界。source 與 target／circle 的固定
分離確保常數可依幾何而不依 a。

核對 `E=|η′|` 的對數導數、`Ψ_t′≥m_E−E[B]_+` 及 spin 比較的符號後，
624 份完整區間包絡確實控制連續 source 區間，不只是 625 個導數點值。
Jensen 與 repair 平方根的導數比較，將所有 spin 的 source 和 target 比值
歸到 scalar 情形；這裡沒有用有限 spin mesh 代替證明。

### 同一算子的較小 q

核對原 R11 §§4–5 的解析觀測、normalization 與 full exterior chain。
新證明保留舊 `I_B≥exp(−25.2B)`，只將 proof truncation 改成
`ν=628327950`。共同 propagation 因子約去後，relative remainder 所需的是

\[
\nu\log(101/100)-6252004-54-12.6>0,
\]

本組值約 `0.38679285`，正餘量足以吸收固定多項式。複數域 cap `D=10⁶` 給
`q_(ν,D)=12.566559000628… < 12.56656`。較早要求很大餘量是保守選擇，
不是不能降低 ν 的算子障礙。最新 source 補償使用新 q，deep clearing 與額外
anchor 仍用已保留的 `q₀=12.567`。沒有混淆兩種估計，也沒有漏 direct anchor。

### 量詞與延續

`s−K=3.5×10⁻⁷`、`g=10⁻¹⁰`、`ρ=0.999999` 在 a 趨於無限前固定。
`floor/ceil` 及整數 spin 行數的跳變只增加多項式或有界因子；`κ≤ℓ` 時 thin
layer 消失。這支持全實數 a 與整段 κ 的量詞，沒有子序列替代。

來源再接上完整短 cell 整數化、保護規則與模不變極限；這部分沿用 P1–P4。
本次未另行重建所有無限步極限估計，亦未重證其與目前另行編輯中稿件的全部
接口。新構造不自動繼承舊 selector 的 near-gap entropy 公式。

## 4. 超調和障礙為何比局部模型更強

設

\[
U_\beta(x)=4\pi\sqrt x+q\sqrt{\beta(\beta-x)},\quad C_\beta=4\pi\sqrt\beta,
\quad I(s)=4\pi\sqrt{\beta-s}-q\beta\mathbf E(1-s/\beta).
\]

Abel identity 將飽和 Dirichlet 解寫成

\[
h_s(x)-U_\beta(x)=\frac{\sqrt x}{\pi}
\int_x^s\frac{I(r)}{r\sqrt{r-x}}\,dr.
\]

本地逐步核對了 Poisson 公式的分部積分、shape derivative 及此 Abel identity。
`I′<0` 給唯一接觸點 `s_c`。接觸割線上的法向導數為

\[
\partial_y h_{s_c}(x+i0)=\frac1{\pi\sqrt x}
\int_{s_c}^x\frac{I'(r)}{\sqrt{x-r}}\,dr<0.
\]

反射拼合後的 Laplacian 是兩倍此法向導數乘線測度，符號為非正。
`I(s_c)=0` 消掉端點的低階奇性，小圓 flux 趨零，因此沒有遺漏正的端點
point mass。這給出在整個基本域上的 superharmonic majorant `H_β`。

對任意有限實補償區間之並、內部有限外域，以及 bounded-above harmonic f，
若 target 上 `f≤U_β`、外邊界 supremum 為 M，兩條嚴格判據是

\[
f(x)>U_\beta(x),\qquad f(x)>U_\beta(x)+M-C_\beta.
\]

令 p 為外邊界 harmonic measure，比較 `f−(M−C_β)p` 與 `H_β`，最大值原理
迫使 `H_β(x)>U_β(x)`，故 `x<s_c`。這一步不要求補償支撐連通，也不要求
外邊界資料為常數；因此它已直接約束有限 chart 的這組嚴格判據。

最佳化 β 得

\[
K_{\rm env}(q)=\left(\frac{4\pi}{q}\right)^2
\frac{m_*(1-m_*)}{\mathbf E(m_*)^2},\qquad
(1-m_*)\mathbf K(m_*)=m_*\mathbf E(m_*).
\]

這裡 m 是 elliptic parameter，即 modulus 的平方。根函數的導數
`[(1−3m)E−K]/(2m)<0`，端點異號，唯一根與全域最大值的論證一致。
本地另寫的有理區間程式獨立重算了兩個 envelope 常數。

**適用範圍不可擴張：** 定理限制上述嚴格指數充分判據；沒有證明任意
`Z∈U_c` 都必須產生此 f。它也不把 majorant 失敗轉成 actual residual 的
下界，不排除以其他估計或端點多項式餘量完成構造。

同框架要達 `.15`，必要 `q<12.2419909575…<4π`。僅讓 q 從上方逼近 `4π`、
提高 gauge 次數或增加有限實補償區間，均不足以越過共同 envelope 上限。
這是選擇研究路線的限制，不是 `.15` 在譜類中不可能的證明。

## 5. 普遍必要界及其他本地研究

[HMR 原文](https://arxiv.org/pdf/1905.01319) §2 採 `c_L=c_R=c`；§7.3，
式 (7.29)–(7.30) 的 Virasoro 大 c 係數為 `μ_V=0.117600781342…`。
零 angular potential 的正 character 展開與 S crossing 屬於其輸入類。
由 `Δ₁/c→(1+κ)/12`，換算為 `κ_*≤12μ_V−1=0.411209376108…`。
此處採用外部泛函定理，本次只核查適用類別、慣例與常數，未重證整篇論文。

另須保留 repository 的 [Conjecture C 研究狀態](https://github.com/chimingchang/modular-bootstrap/blob/cab0bd30072d431e98c73019602580531cd4713a/research/2512-methods-for-conjectures-a-c.md)：
其中已有報告 `Δ₁<0.11714c`，完整獨立核查仍待完成。若其全域 theorem 成立，
將給更小的條件性必要界 `κ_*≤0.40568`。因此本文不把 HMR 數字稱為 repository
所有研究聲稱中的最佳上界，也不把該未完成核查的研究當成既定外部定理。

## 6. 重現結果與證據邊界

最新原件的主程式 `61/61`、Fraction checker、障礙常數 `14/14` 均已重跑。
主結果、完整係數證書、Fraction 結果、障礙結果四份檔案與原件逐 byte 相同。
Fraction checker 重核 386 個 potential 係數、41 個 target-gauge 係數、386 個
source 係數、624 個 source 區間、97 個 finite Fourier 係數。它沿用主證書的
transcendental／無限尾項包絡，不能說成第二次獨立證明所有解析 inputs。

本地 `verify_review.py` 不匯入 Pro 程式，以另一份有理區間運算及 1600 階
橢圓積分級數重算 envelope／HMR 常數，連同原件完整性及 byte comparison
共 **48 項通過**。15 個 ZIP 均通過 CRC，15 份來源 manifest 全部吻合。
較早 HMR 階段另重跑 `29/29` 並得到相同輸出。

最新相對誤差 rate 上界為

| 部分 | rate 上界（約數） |
|---|---:|
| target 補償 | `−2.51761315×10⁻⁹` |
| 完整 nonraw | `−2.39941626×10⁻⁹` |
| raw real-TV | `−0.0068465571` |
| deep clearing | `−0.1627854471` |
| prescribed unit 與額外 anchors | `−3.0236504628` |

它們全都嚴格低於選定的 `−10⁻¹⁰`。這足以作 eventual existence 的 rate
證書，但餘量非常小；未計算 numerical `a₀(κ)`，不能推論在實用中央荷已可計算。
也未計算 actual quantiles、MWK moments、primary nodes 或完整 spectrum。

## 7. 建議的下一步

目前最有價值的工作是獨立審查最新完整存在鏈，尤其 P2 的 complex column
與 full exterior 接合，及 P3/P4 的 signed matching／無限步 continuation。
同時尋找可改變 `U_β`、外部成本、或保留符號與振盪抵消的估計。Theorem 2.2
允許任何構造，毋須把研究困在已證受限的兩條 harmonic-envelope inequalities。

若只想把數字從 `.142351` 再靠近 `.142356`，仍有有限參數與量化逼近工作可做；
但目前沒有把任意飽和正餘量轉成可用有限構造的完整 bridge，故不能直接宣布
`κ_*≥K_env(4π)`。真正的 \(\kappa_*\) 仍未決定。
