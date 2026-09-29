# κ 研究主問題：Theorem 2.2 的最優存在範圍

原紀錄日期：2026-09-26。性質：使用者確認的研究目標與範圍紀錄。
原紀錄沒有新增數值界；2026-09-28 的成果更新另列於第 5 節，未改寫論文。

**主問題是 Theorem 2.2(i) 中的 \(\kappa_0\) 最大可以是多少。定理的 formulation 不限定 construction；保持原矩形 repair、長 initial cells、anchor 或 selector 只是較窄的子問題，不再作為 κ 範圍研究的預設限制。**

這是本次對話中使用者明確提出並確認的方向。後續 κ 研究與研究 prompts 應先依本紀錄界定目標，再引用各構造的結果。先前固定構造的研究仍有其原來的數學意義與適用域。

## 1. 精確目標與量詞

目前 [Theorem 2.2(i)](../../paper/sections/02-setup.tex) 的穩定標籤是 thm:analytic／item:positive-fraction；譜類的標籤是 def:class。它要求對每個固定 \(0<\kappa<\kappa_0\)，在所有充分大的實數 \(a\) 存在

\[
Z_{a,\kappa}\in\mathcal U_{12a+1},\qquad
\widehat E_1(Z_{a,\kappa})=\kappa a,\qquad
\Delta_1(Z_{a,\kappa})=(1+\kappa)a.
\]

為區分定理已證可用的常數與真正最優範圍，定義

\[
\begin{aligned}
\mathcal P(K):\quad&
\forall\kappa\in(0,K)\ \exists a_0(\kappa)>0\
\forall a\in\mathbb R,\ a\ge a_0(\kappa),\\
&\exists Z\in\mathcal U_{12a+1}
\quad\text{such that}\quad \widehat E_1(Z)=\kappa a,\\
\kappa_*:=\;&\sup\{K>0:\mathcal P(K)\}.
\end{aligned}
\]

研究目標是擴大可證的 \(\kappa_0\)，並理解或求出 \(\kappa_*\)。論文目前沒有聲稱其 \(\kappa_0\) 已最優；本紀錄也沒有將 \(\kappa_*\) 寫入論文定理。

必須保留以下區分：

- 結論覆蓋整個 \(0<\kappa<K\)，而非只找到一個较大的可行 κ。若可行 κ 的集合可能有空洞，單個點不能自動給出同樣大的 K。
- 對每個固定 κ，都要涵蓋所有充分大的**實數** a；僅有某個 central-charge 子序列不夠。
- Gap 是精確等式 \(\widehat E_1=\kappa a\)。只證漸近斜率或 gap ≥ \(\kappa a\)，尚需額外論證才符合原 statement。
- \(a_0\) 可以依賴 κ；不要求 \(\kappa\uparrow K\) 時有一致的 \(a_0\)。構造與輔助參數也可依 κ 選擇，定理沒有要求所有 κ 共用一組固定幾何。
- 這裡研究的是 part (i)；part (ii) 的固定 \(\delta\) 家族是另一個量詞問題。

## 2. 可改變的構造與必須保留的定理條件

為改善 \(\kappa_0\)，可研究不同 repair 區域、inverse／anchor、初始化、cell schedule、moment degrees、selector，或完全不同的存在性方法。無須保留目前長 initial cells 的近 gap packet。

Theorem 2.2(i) 本身也沒有要求第一個 primary 必須為 scalar、其 multiplicity 必須為一，或產生與現稿相同的 near-gap／BTZ entropy 公式。這些可作為額外研究目標，但不能默認成 κ 最佳化的限制。若要同時保留其他命題，應另行列明並核查。

必須完整滿足 \(\mathcal U_c\)：唯一真空、uncensored support、正整數 multiplicities、整數 spins、局部有限性、每個正 inverse temperature 的熱收斂，以及完整 S、T 模不變性。此類不要求 parity，也不要求已構造 OPE 或 higher-genus amplitudes；完整 CFT 是更強的另一項問題。

## 3. 既有數字相對於主問題的意義

| 結果 | 原適用範圍與邏輯地位 | 對 \(\kappa_*\) 的意義 |
|---|---|---|
| \(\kappa_g=(5\sqrt5-11)/2\approx0.09016994374947\) | 優化 shaped／delayed-gap／all-short-cell 家族的充分開區間端點；保留其解析前提 | 若完整核查其定理條件與全實數量詞，得到 \(\kappa_*\ge\kappa_g\)。這是條件性下界基準，不是普遍不可能性上界 |
| \(0.00691234782173\ldots\) | 原 F1 輔助參數條件下，在 response-domination 適用域內，原 selector／長-cell 構造的必要界 | 不能用來限制所有 \(Z\in\mathcal U_c\)，故不能當成 \(\kappa_*\) 的上界 |
| \(1.12335809883\ldots\times10^{-10}\) | 固定保守組 \(R_0=3\times10^7,\ R=5\times10^9\) 的全域必要界 | 「全域」指這組固定構造的所有 κ；不代表所有 constructions，不能當成 \(\kappa_*\) 的上界 |
| \(0.22950591646\ldots\) | 上述原 F1 家族的自動 response-domination 證明域端點 | 既不是可行範圍端點，也不是 \(\kappa_*\) 的普遍必要界 |
| \(1.75\times10^{-12}\) | 小幾何組 \(R_0=5.01,\ R=80.2\) 的充分範圍，保留原解析 inputs | 合法構造可以提供 \(\kappa_*\) 的下界，但這個數值小於黃金方案的條件性基準 |

黃金值来自充分誤差模型的最佳化；超出該模型的端點只說明這套估計不能證明可行。固定構造的 packet 障礙則能證明該構造不可完成，但必須將其依賴的初始化、selector 與參數條件保留在結論內。兩者不矛盾。

來源：

- [黃金方案及 no-Theta／半開 cell 相容性](https://github.com/chimingchang/modular-bootstrap/blob/cab0bd30072d431e98c73019602580531cd4713a/research/conjecture-d/kappa-upper-bound-2026-09-19/packages/no_theta_half_open_kappa/comparison.md)。
- [黃金方案的條件命題、全實數量詞及待補引理](https://github.com/chimingchang/modular-bootstrap/blob/cab0bd30072d431e98c73019602580531cd4713a/research/conjecture-d/kappa-compatibility-2026-09-24/minimal-variant-analysis.md)。
- [原固定構造的 9 月 24 日界](https://github.com/chimingchang/modular-bootstrap/blob/cab0bd30072d431e98c73019602580531cd4713a/research/conjecture-d/kappa-current-bound-2026-09-24/report.md)。
- [9 月 26 日 Pro 結果核查](https://github.com/chimingchang/modular-bootstrap/blob/cab0bd30072d431e98c73019602580531cd4713a/research/conjecture-d/kappa-pro-review-2026-09-26/review.md)。

## 4. 後續研究應如何表述進展

1. **提高可證的 \(\kappa_0\)：** 採用任何符合定理條件的構造或存在性證明，擴大完整開區間。這是在提高 \(\kappa_*\) 的下界。
2. **給出 \(\kappa_*\) 的上界：** 從 \(\mathcal U_c\) 的共同條件與定理量詞推出障礙，例如適用所有候選譜的 modular functional。不得以某個 selector 強迫產生的 packet 當作所有譜都必須具備的性質。
3. **分析某個構造的極限：** 明確標為子問題，用來選擇或淘汰證明路線；不能代替前兩項主問題。

黃金方案應作為優先核查並嘗試超越的條件性基準。新的研究 prompt 不應默認要求保留矩形 repair、scalar anchor、長 initial cells 或原 compact lexicographic selector；若為某個子問題暫時固定它們，應寫明這項限制。

所有成果仍須列出未證解析前提。有限數值檢查不能取代 all-spin、所有充分大實數 a、所有後續步驟的 uniform proof。本次方向確認不會自動補證舊研究包中的算子命題，也沒有取消另行進行的 entropy 或實際 atom-table 工作。

## 5. 2026-09-28 成果更新：新基準與方法上限

[新一批 Pro 成果及本地核查](kappa-theorem-progress-2026-09-28/README.md)
已保存全部 15 個原始研究包。最新有限參數構造在明列的 P1–P4 下，支持
每個固定 `0<κ≤0.142351` 與所有充分大的實數 a，gap 精確等於 κa。
所以目前這條構造路線的條件性基準更新為 **κ_*≥0.142351**，比黃金值提高
約 57.87%；第 3、4 節的黃金基準保留為原日期的歷史紀錄。

最新主算術 61/61、Fraction 係數檢查、障礙常數 14/14 均在本地重跑通過，
輸出與原件逐 byte 相同。本地另獨立核算橢圓積分常數並檢查來源完整性。
這些核查沒有重證全部基礎算子假設，也沒有計算 numerical a₀ 或 actual spectrum。

新的超調和障礙定理將 **指定的兩條嚴格 harmonic-envelope 判據** 限制在
`K_env(12.56656)=0.142351664446740…` 以下；全部 `q≥4π` 的此類判據有共同
上限 `0.142355955194669…`。有限非連通實補償支撐也受該比較定理約束。
這仍是方法障礙，**不能代換為 κ_* 的普遍上界**，也未證該上限可由有限構造達到。

構造無關的必要界另有 HMR Virasoro 文獻係數的換算
`κ_*≤0.411209376108…`；更強的 repository 上界研究須保留其尚待完整審查的
地位，詳見 [評估第 5 節](kappa-theorem-progress-2026-09-28/review.md#5-普遍必要界及其他本地研究)。
後續仍應以 Theorem 2.2 的最優存在範圍為主問題，允許改變估計框架或構造。
