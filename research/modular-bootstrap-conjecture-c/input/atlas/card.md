# MB001-C 完整雙評題卡

完整 C 的雙評支持假設成果 M3，但已解聲稱的適用範圍尚未核清、A1 未建立、完整方法與 H/T 成本未知，暫緩接入研究。

四卡指定交付與正式資格分開；本卡 `defer`。原判來源查閱日由下表／原件保存，打包日期不刷新open。

|評者|Open|A1|M最佳級／門檻|新聞N最佳級／門檻|D任何完整解|R/G/H/S/Lm/T|F|Statement|
|---|---|---|---|---|---|---|---|---|
|R2|unknown|B_new_general_argument|3 / meets_3|2 / not_established|[8.5, 9.5]|3/2/unknown/2/3/unknown|None|medium / related_only_full_statement_not_located|
|V2|unknown_pending_source_scope_resolution|B|3 / meets_3|2–3 / not_established|None|3/3/unknown/2/3/unknown|None|medium / related_only|

分歧保留各自理由和區間，不平均、不挑高分；分项证據區間见 assessment.json。

## 一次聚焦比較（root；原判保留）

兩份完整原判封存後，由 root 比較同一 C-positive／C-stage-v1；沒有讓仍在 C-sharp 首輪的評者接觸他評分數。這是唯一一次聚焦比較，未重評或合成分數。

共同點是完整 C 的假設成果價值 M3、現有主路線屬 B 類一般解析論證、A1 尚不支持、H/T 全成本未知、S2 與 L_m3。兩位都實際取得並核對 Gliozzi 2019/2020、Tierz 2025 的承重範圍；直接聲稱不能僅靠摘要採為完整解。2019 附加假設、2020 固定 n 到 m(c)+1 的一致性及 Cardy 適用域、Tierz 推導及全 T_c 範圍，都是具名尚未核清責任。root 對 2020 原文的有界補讀支持保留適用性缺口，但未證明論文錯誤，也未修補論證。

分歧逐項保留：R2 的 N 最佳2，V2 自身證據區間2–3；兩者都未建立 N≥3。R2 的 D_any=[8.5,9.5]、低至中信心；V2 認為直接已解聲稱的範圍衝突使首次發現難度無法可靠定量，保留 unknown。兩者都有完整正反方向與難度带檢視，不以較窄數字覆蓋未知。

G 是 R2=2、V2=3。R2 重視仍無完整 uniform-family 判定；V2 對既有符號／swapping／整數區間能驅動有用拒收給3，同時明說不支持完整 stage 反覆完成。這是相同 stage 的反馈充分性判斷差異，不是把兩套 stage 或成本拼接；root 不裁成2.5，也不以3宣告方法ready。兩位 H/T/F 均未知，C 累積能力另列，不把局部lemma當已完成普遍主張。

成本採 R2 完整情境作主閱讀参照，V2 整套備選保留。V2 可估的準備／收尾7–18真人時不能代替全stage，R2 無全總額也不表示零。十題共享兩 Studio、每題完整責任與服務/人力/失敗/收尾上限都不變。完整方法和全帳尚未成立，不能作便宜 conditional 開工條件。

Statement 兩位均 medium、只有相關元件。R2 的較廣 repo 搜索及 V2 固定 mathlib 定義各自保留；未定位完整 C，未執行 Lean，無真人／build／P5 證據。各原件保留其實際取得日期與歷史曝露，不以 root 打包刷新 open。

結論為 defer：卡片交付完整，但 open 尚未知、A1 未建立，完整方法與成本仍有缺口，不建議進 formal 或 candidate master。具名未知有來源核查、信心與停查理由；下一步若處理 uniform 證明或構造 exact 反例族屬研究，超出本輪選題授權。


# MB001-C 完整題面與成果

# MB001 中性共同成果與完整研究階段 v1

主來源：`inputs/research/external-target-evaluation/modular-bootstrap/planning-20260909/source/notes/conjectures/conjectures.tex`，SHA e28aa09387b7b81058d29b53812a77de1a4c5ed2579df09b9c35736b308e7412。下列為內容等義整理，不是解題或新評分。原始 TeX 與全部八份來源同包保存。

## 共同慣例與 spinless 類別

實數 c>1，c_L=c_R=c，c_tot=2c。Δ=h+h̄，J=h−h̄。gap 指所有 spin 的非真空 Virasoro primary 維度之 support 下確界；離散 torus 類別中為最小值，優化值依下述 G／G_torus 定義；唯一真空，排除非平凡 chiral primary（所有非真空 h,h̄>0）。spinless 僅指 angular potential=0，並非只留 J=0。


## Full torus class


H={τ∈C:Im τ>0}，q=e^(2πiτ)，η為Dedekind eta。χ0^(c)(τ)=q^(−(c−1)/24)(1−q)/η(τ)，χh^(c)(τ)=q^(h−(c−1)/24)/η(τ), h>0。T_c 為
Z(τ,τ̄)=|χ0^(c)(τ)|²+Σ_a d_a χ_{h_a}^(c)(τ) overline(χ_{h̄_a}^(c)(τ))，
其中各 pair (h_a,h̄_a) 相異，h_a,h̄_a>0，d_a為正整數；任意有限 D 下 h_a+h̄_a≤D 的 pair 只有有限個；每 y>0，Σ_a d_a e^(−2πy(h_a+h̄_a))<∞；**每τ∈H** 同時滿足 Z(−1/τ,−1/τ̄)=Z(τ,τ̄) 和 Z(τ+1,τ̄+1)=Z(τ,τ̄)。bosonic、無 gravitational anomaly，不假定 parity。T-invariance 在此等價 integer J，不量子化 Δ。integer spin 加 imaginary-axis crossing 不代替全平面 S。

此為完整離散 torus data，不附 OPE/higher genus，不要求 actual CFT realization，排除連續譜與非整數重數。Δ1(Z)=min_a(h_a+h̄_a)；真空單獨不滿足S，且離散性確保 min。G_torus(c)=sup({0}∪{Δ1(Z):Z∈T_c})，空類別=0。b_torus=limsup_{c→∞}G_torus(c)/c（c取實數）。不假定 T_c 對每 sufficiently large c 非空。忘掉 spin 並取虛軸給 G_torus(c)≤G(c)≤B_der(c)。BTZ係數依此 c 慣例為1/12，不混同 c_tot。


## 此卡完整肯定／否定成果

**完整肯定成果（C-positive-v1）**：b_torus≤1/12。等價：對每 ε>0，存在 Cε>1，對每實 c≥Cε及每 Z∈T_c，Δ1(Z)≤(1/12+ε)c。空類別按零慣例。

**完整否定成果**：存在 ε>0，使對每 C>1，存在 c≥C及 Z∈T_c，有 Δ1(Z)>(1/12+ε)c；即存在固定正裕量的無界反例序列。單一大 c 反例或偏差隨 c 消失的序列不足。

## 固定評估綁定

- card_id：`MB001-C`
- outcome_id：`MB001-C-positive-v1`
- claim_id：`MB001-C-claim-positive-v1`
- route_id：`MB001-C-analytic-family-v1`
- stage_id：`C-stage-v1`
- direction：`proves_statement`
- resource_profile：`HT-10P-2Studio-20260906-v1`

主來源為本包保存的 TeX 原件；同名PDF保存bytes但未宣称與TeX視覺一致。此卡完整來源版本與量詞不隨評估結果變動。

## 完整研究階段與成本責任

本卡使用下文具名 C-stage-v1；其他 stage 僅用於說明包含／替代關係，不能拼接低成本。

（HT-10P-2Studio-20260906-v1）

每卡從已保存的數學來源及現成公開方法的可取得狀態出發；沒有未計帳的現成漸近橋梁、solver、checker、訓練集、已驗證構造或收斂率。評估的是**首個完整的、可影響主肯定成果路線決策之漸近 family 驗證階段**。最小有用輸出是下述具名 family 的承重漸近義務經完整核對後獲保留／有根據修訂，或該具名 family 被完整拒收並指出不成立的義務；單純幾個有限截斷數值、泛泛 proof plan、給定calls/timeout耗盡均不達 stage 有用輸出。

- A-stage-v1：候選 uniform-in-c derivative upper family，加上可支持 exact B_der 漸近下界及同一極限的方案。必須處理 m=m(c,ε)、half-line exact positivity、V normalization、所有足够大實 c、誤差／limit-order 控制；下界不能只對固定 m。stage 至少完成對一個明確 parameterized family 的這些核心可行性責任判定，保留方案須有可審的充分方法依據。尚需創造的分析橋梁全部列為前期責任和成本，不能假定已完成。
- B-stage-v1：同一 b 的 upper family 與 positive-measure lower family 的相容性驗證。含 A 的承重責任；新增 μ≥0、局部有限、每s熱收斂、每y exact crossing、gap支持、每充分大實 c 的 uniform 控制。有限 moment solutions 只作診斷；需要何種緊性、tail/tightness、補全或解析構造才能接回完整 μ，連同失敗情境計帳。
- C-stage-v1：針對全部 T_c 的 universal asymptotic exclusion family 的完整可行性判定。處理 exact 全平面 S/T、spin、離散／integral條件在 bound 中的實際作用、uniform c 與誤差，定位機制如何把係數降到1/12+ε。僅增加有限spin/derivative constraints的數值改善不是此完整輸出；missing positivity/limit-control方法責任不能帶入作既成。
- C-sharp-stage-v1：C 上界方法與沿無界 c_n 的完整 discrete integer partition-function family 的相容性判定。除 C 責任外，含唯一真空、無chiral、全部係數正整數、熱收斂、exact全平面S/T、gap/c→1/12、uniform tails。連續Poincaré譜或holomorphic construction若違類別只可拒收／提供診斷，不作 witness。stage 不要求 actual CFT OPE。

完整拒收必須針對有文獻／方法根據、原本可能支撐主成果的具名完整 family，完成足以改變下輪研究決策的承重義務判定；僅重播現成連續譜或 holomorphic 玩具例子不在 T_c 的已知事實，屬合法性診斷，不能单獨充作完整有用 stage。

每個完整 stage 都有：方法／來源準備→具體 family 提案→合法性與表達檢查→上述承重回饋→留存／有義修訂／完整拒收→下一輪決策及停止收尾。若完整回饋所需方法未有可辯護方案，不能以有限數值 loop 代稱已可反覆有用；H/T 可 unknown，須記實際補查、missing依賴、信心與停查原因。可提出有據替代 stage，但須先回報root，兩評者初判前一起重新凍結，不偷偷换 route。

全帳包含 carry-in、setup、提案、精度／展開／tails、生成／核驗、保留候選、失敗與重試、服務等待／排隊／真人、整合與收尾。每題本 stage 40真人時、14曆日、2 Pro20x參照席位、USD500追加；十題共享兩固定Studio，每題初始6 workers、1000 core-hours、64GiB峰值、1TiB、可選50 GPU-device-hours，仍服從fleet/host全部限制；這是固定假想profile而非現成硬體bench或服務保證。共用A/C前置在包含卡完整成本顯示，但批次同一實際工作不可重複入帳。

A1單次R0完整核驗、研究stage資源、選題AI工作量、成功所需總時間四帳分離。未知不能以任意數字配額補成可行。此 task 只評估，不啟動上述研究階段。


## 完整評估資料與兩份原判

- [雙評結構資料](https://github.com/chimingchang/selective-open-problems-atlas/blob/ebfd7a6c56e187998f9bf6cad60afcc0a643c7b9/research/criteria-handoff-review/2026-09-09/mb001-intake/complete-v2/payload/cards/MB001-C/assessment.json)
- [M／N完整定級及D覆核](https://github.com/chimingchang/selective-open-problems-atlas/blob/ebfd7a6c56e187998f9bf6cad60afcc0a643c7b9/research/criteria-handoff-review/2026-09-09/mb001-intake/complete-v2/payload/cards/MB001-C/mnd.json)
- [兩評者完整H／T成本、條件與四帳](https://github.com/chimingchang/selective-open-problems-atlas/blob/ebfd7a6c56e187998f9bf6cad60afcc0a643c7b9/research/criteria-handoff-review/2026-09-09/mb001-intake/complete-v2/payload/cards/MB001-C/cost-and-conditions.json)
- [Statement形式化／AI與真人證據](https://github.com/chimingchang/selective-open-problems-atlas/blob/ebfd7a6c56e187998f9bf6cad60afcc0a643c7b9/research/criteria-handoff-review/2026-09-09/mb001-intake/complete-v2/payload/cards/MB001-C/statement.json)
- [原值與資料介面映射](https://github.com/chimingchang/selective-open-problems-atlas/blob/ebfd7a6c56e187998f9bf6cad60afcc0a643c7b9/research/criteria-handoff-review/2026-09-09/mb001-intake/complete-v2/payload/cards/MB001-C/normalization.json)

### R2 原判（封存原件）

完整文字如下；此處只轉換可攜相對連結；封存 [R2原件](https://github.com/chimingchang/selective-open-problems-atlas/blob/ebfd7a6c56e187998f9bf6cad60afcc0a643c7b9/research/criteria-handoff-review/2026-09-09/mb001-intake/complete-v2/payload/scratch/R2/MB001-C/initial.md) 保存原bytes，本段不改寫判斷。

# R2：MB001-C 獨立全項初判

具名：R2 `/root/r2`，UUID `01a085ed-c704-7fc0-a87a-4f2254d249d8`，gpt-6-astra / ultra。實際封存日：2026-09-09T11:56:15.163935+00:00。派工 assignment-000021。共同 stage SHA `1d19f6887a796622012398ef7622ad8386f48702e61bcb325b180a44beeee01c`；working snapshot SHA `8059d5b442b800809c240f438b8c67d22e4f94e2e4f2b5dd27e4d489d8e8562a`。未讀 V2 或其他角色 scratch，未執行解題、witness/checker、gain 或 Lean。

**原判為 defer／fit not_established。** 此路線不符合 A1；當前 open 資格因直接 resolution claims 的承重問題仍 unknown。完整共同 stage 的 G/C/H/S/T 尚缺需要研究才能取得的依據。這不等於已證超預算或 AI 沒作用。所有分項仍針對完整肯定成果評估。

## 固定完整成果與反方向


H={τ∈C:Im τ>0}，q=e^(2πiτ)，η為Dedekind eta。χ0^(c)(τ)=q^(−(c−1)/24)(1−q)/η(τ)，χh^(c)(τ)=q^(h−(c−1)/24)/η(τ), h>0。T_c 為
Z(τ,τ̄)=|χ0^(c)(τ)|²+Σ_a d_a χ_{h_a}^(c)(τ) overline(χ_{h̄_a}^(c)(τ))，
其中各 pair (h_a,h̄_a) 相異，h_a,h̄_a>0，d_a為正整數；任意有限 D 下 h_a+h̄_a≤D 的 pair 只有有限個；每 y>0，Σ_a d_a e^(−2πy(h_a+h̄_a))<∞；**每τ∈H** 同時滿足 Z(−1/τ,−1/τ̄)=Z(τ,τ̄) 和 Z(τ+1,τ̄+1)=Z(τ,τ̄)。bosonic、無 gravitational anomaly，不假定 parity。T-invariance 在此等價 integer J，不量子化 Δ。integer spin 加 imaginary-axis crossing 不代替全平面 S。

此為完整離散 torus data，不附 OPE/higher genus，不要求 actual CFT realization，排除連續譜與非整數重數。Δ1(Z)=min_a(h_a+h̄_a)；真空單獨不滿足S，且離散性確保 min。G_torus(c)=sup({0}∪{Δ1(Z):Z∈T_c})，空類別=0。b_torus=limsup_{c→∞}G_torus(c)/c（c取實數）。不假定 T_c 對每 sufficiently large c 非空。忘掉 spin 並取虛軸給 G_torus(c)≤G(c)≤B_der(c)。BTZ係數依此 c 慣例為1/12，不混同 c_tot。

### MB001-C

**完整肯定成果（C-positive-v1）**：b_torus≤1/12。等價：對每 ε>0，存在 Cε>1，對每實 c≥Cε及每 Z∈T_c，Δ1(Z)≤(1/12+ε)c。空類別按零慣例。

**完整否定成果**：存在 ε>0，使對每 C>1，存在 c≥C及 Z∈T_c，有 Δ1(Z)>(1/12+ε)c；即存在固定正裕量的無界反例序列。單一大 c 反例或偏差隨 c 消失的序列不足。



完整成果 `MB001-C-positive-v1`、claim `MB001-C-claim-positive-v1`、route `MB001-C-analytic-family-v1`、stage `C-stage-v1`。A1、M/N 使用同一肯定成果。A/B 的 spinless 斜率不證此1/12；不把 torus data 結論換成 actual CFT/pure gravity 解答。否定需要固定正裕量無界反例族，單例或消失偏差不夠。

## 當次 primary open 查核

完整bytes與實讀定位見 `source-check-log.json`；檢查日是本次取得日，不拿paper日期或包裝日冒充。HMR2019v2 §7.3的Virasoro解析斜率0.1176008離目標仍有差距。[來源](https://arxiv.org/html/1905.01319v2#S7.SS3)

Gliozzi2019v4的 stronger hypothesis 尚未核得對所有T_c成立； fetched HTML 是 Eq27，歷史資料的Eq20定位不可盲沿。2020v3的§2把固定有限n誤差與需m(c)+1條不等式接合，m增長的一致性和Cardy稀疏假設適用仍待處理，不能只讀摘要認定C已解。[2019](https://arxiv.org/html/1908.00029v4) [2020](https://arxiv.org/html/2007.00684v3#S2)

Tierz2025v1聲稱更強no-go。已讀PG1–3與Theorem3.6、Gauss/Mordell及§4.3–4.4：scalar proof從0=A_vac+非負積分、A_vac<0得矛盾的符號推論不成立；odd-spin主定理另有公式和tail依賴，不能僅以scalar問題宣布主定理已被反駁。本次也未取得足以補齊主聲稱及其全T_c適用域的primary更正。上游audit的數值問題是已披露歷史曝露，本次沒有重跑checker。[來源](https://arxiv.org/html/2512.00361v1#S4)

因此 open=`unknown_resolution_claims_not_certified`：既未承認已解，也不發無保留的still_open。搜尋未找到完整固定-margin無界反例族不證不存在。首輪到此保留具名缺口；修補證明屬研究責任。

## A1、M/N、D

A1=`fails_A1_for_fixed_positive_route`，分類B。有限functional/schema、SOS或有理證書確有可能，但尚缺固定exact充分criterion把局部證書接到全部c/spin/tail。不能把整篇定理證明或Lean proof包裝成局部certificate。若未來建立schema-to-global標準充分判準可另評A1；並非因為命題含無窮量詞就拒收。R0的一次核驗輸入、precision、展開及成本unknown，與40真人小時研究stage分帳。

M最佳3、門檻meets_3：是modular bootstrap核心結構上界；M4的主要數學領域里程碑與M5的跨領域基礎影響未有足夠同成果依據。N最佳2、N≥3 not_established：專業數理物理新聞合理，Quanta對廣義bootstrap的報導只提供可解釋背景，不能借其題材把本torus上界直接升為廣泛新聞。[Quanta](https://www.quantamagazine.org/using-the-bootstrap-physicists-uncover-geometry-of-theory-space-20170223/) 兩通道完整1–5相鄰級與工作記錄見 `mnd.json`；不是M過3後停止N。獨立OR覆核尚待root。

D_any粗區間 **[8.5,9.5]**，低至中信心。正向的全域排除橋與反向完整無界整數谱族均有新的結構負擔；既有resolution claims未釐清限制了判斷，不能給過度精確或推到9.8/10。D不由A1/fit/資源配額換算，也不是准入gate。

## 七問與六分

|項|責任|分數|有據內容與限制|
|---|---|---|---|
|R|met|3|解析family、參數和係數操作可明定；T_c不變量及暫違/回退清楚，完整正確性另由G承擔。|
|G|missing|2|局部符號、Hankel必要條件、整數區間排除可反饋；尚無complete uniform-family判定。|
|H|missing|unknown|全stage已拆帳，缺完整方法與尺度映射；配額不證可完成。|
|S|missing|2|解析functional/SDP/moment/區間整數部件可定位，主要adapter及無parity/全域轉移仍缺。|
|L_m|met|3|AI選擇參數化基底、窗口與待驗tail分域是具體研究動作；機制不等於已驗證transfer/gain。|
|C|missing|不入總分|受限lemma可存，但跨c/階數/自旋的充分合併橋未立；非NA。|
|T|missing|unknown|有用iteration含全部family義務與留存/修訂/拒收；一次call或SDP成本不夠。|

F=3R+4G+3H+3S+4L_m+3T，**F=null**。unknown不補0、不調權重、不平均他評。Fitzpatrick–Li §2.2–2.3清楚提供雙側整數區間接口，但原文加parity且低c/second-gap限制；Geometry有對finite truncation安全的必要條件，却明說外插未穩定。這些依據支持局部方法角色，沒有完整C橋。[Fitzpatrick–Li](https://arxiv.org/html/2308.08725v1#S2) [Geometry](https://arxiv.org/html/2308.11692v3#S4)

L拆欄：evidence是已定位的方法與可選表示；AI_role是family/kernel/窗口/義務選擇；transfer只有局部表示與必要feedback部分成立；comparative_gain=unknown。本選題不要求測gain，也沒有假設所有傳統方法不如AI。

## 完整stage成本、條件與停止線

`cost-and-conditions.json` 包含carry-in新分析、setup/adapter、完整有用迭代、invalid/censored失敗、服務/格式重試、precision/展開/tails、保留候選、独立終驗與收尾；互斥event避免把完整有用拒收在失敗帳再計一次。固定Λ的moment數與矩陣儲存可解析計界，但所需Λ(c,ε)、precision、family候選數和真人證明工時未立，故無完整numeric total。已查原文算法/尺度和保守工程分解，而非留空代替嘗試。

40真人小時、14日、2Pro20x參照席位及USD500只是政策情境；每題6workers/1000coreh/64GiB/1TiB/50GPU-deviceh初始槽仍共享十題兩hosts，fleet/host峰值不能略去。不存在已知必要超額，也不存在完整成本有據可負擔的結論。建議研究排程保留8真人時/末2日僅屬P型停止政策，不是收尾成本測量。

確認universal方法及全成本需要新的研究，不能列成廉價conditional_start。沒有要求找到witness、測gain、知道成功時間或本次跑solver。公開來源再讀不能取代这些責任，先defer。

## Statement

難度 **medium**，AI推估；可直接定義analytic T_c，不必形式化整個CFT/OPE或先證定理。mathlib固定commit有eta與SL2作用；VirasoroProject有Lie algebra但不是完整gap聲明。formal-conjectures固定zip的1,460份Lean/Markdown內容查詢無命中，只能說有界範圍未定位。另一repo的 `IsEdgeCFTModularInvariant := IsAnomalyPolynomialExtractable` 缺τ/Z/spectrum語義，拒收為完整匹配。

原始碼exact commit/file/declaration與實際404補查都保存在 `statement.json` 與sources logs。未執行Lean、未核CI/build；真人review=no_evidence、P5未代簽。仍需人核local finiteness、重數/真空、熱收斂、全平面S/T、實c量詞與空類別等語義。Statement不改任何open日期/分數。

## 曝露、封存與未決

歷史來源/audit/相鄰候選曝露完整列於 `exposure-log.json`；當前結論為R2獨立評估。C來源與worklog當時快照以seal固定，後續C-sharp採新日誌；沒有回改原判。未決為open resolution claims、full-family方法/成本、獨立比較及真人formalization語義覆核。依契約先交C，再做C-sharp完整首輪，之後才具名補查。


### V2 原判（封存原件）

完整文字如下；此處只轉換可攜相對連結；封存 [V2原件](https://github.com/chimingchang/selective-open-problems-atlas/blob/ebfd7a6c56e187998f9bf6cad60afcc0a643c7b9/research/criteria-handoff-review/2026-09-09/mb001-intake/complete-v2/payload/scratch/V2/MB001-C/initial.md) 保存原bytes，本段不改寫判斷。

# V2 具名獨立初判：MB001-C

評者：V2，canonical `/root/v2`，實際 UUID `01a085ee-2136-7bf2-93fb-58dee9595e61`；實際 model/effort 由 root startup receipt 核對為 gpt-6-astra / ultra。查閱日期 2026-09-09。assignment `assignment-000024`，working snapshot SHA `8059d5b442b800809c240f438b8c67d22e4f94e2e4f2b5dd27e4d489d8e8562a`。未讀 R2 或其他角色原判。

目前交付判斷為 **defer**：完整肯定成果的 M3 有據；A1 未支持；primary 直接已解聲稱的範圍衝突未消除；完整 C-stage 的 H/T 總成本未知。這些是不同責任，沒有用 M、D 或 fit 分數互相補償。

|項目|V2 原判|
|---|---|
|open|unknown，待處理具名 primary scope 衝突|
|A1|未支持；指定解析全稱 route 分類 B；R0 完整成本未知|
|M 最佳級／門檻|3／達3（假定同一完整成果首次可靠證成）|
|N 最佳級／門檻|2–3／達3尚未證立|
|D|有界完整嘗試後保留 numeric unknown；障礙已列|
|R,G,H,S,L_m,T|3,3,unknown,2,3,unknown|
|F|null；不補0、不平均已知項|
|C 累積責任|可保存有域限制的 family／拒收記錄，與主成果無單調完成額度|
|Statement|medium；related_only，未定位完整公開 statement；無真人／build／P5證據|

## 題面、來源身分與同一成果

主評 `MB001-C-positive-v1`／`MB001-C-claim-positive-v1`／`MB001-C-analytic-family-v1`／`C-stage-v1`，方向 `proves_statement`。[完整中性定義及 stage](https://github.com/chimingchang/selective-open-problems-atlas/blob/ebfd7a6c56e187998f9bf6cad60afcc0a643c7b9/research/criteria-handoff-review/2026-09-09/mb001-intake/complete-v2/payload/neutral/statements-and-stages.md) SHA `1d19f6887a796622012398ef7622ad8386f48702e61bcb325b180a44beeee01c` 是本文承重定義，與 TeX SHA `e28aa09387b7b81058d29b53812a77de1a4c5ed2579df09b9c35736b308e7412` 一起固定，沒有另改較弱版本。

C 是對每 ε>0，存在 Cε>1，使每個實 c≥Cε 及每個 Z∈T_c 都有 Δ1(Z)≤(1/12+ε)c。T_c 含唯一真空、所有非真空 h,h̄>0、互異 pair 與正整數重數、有限能階以下有限、每正溫度熱和收斂、每 τ∈H 的 exact S/T。cL=cR=c，gap 是 all-spin Virasoro primary；不加 parity、不把 spinless 當 scalar-only、不假定 integer Δ，不附 actual CFT 的 OPE/higher genus。

空 T_c、sup 不 attained 與 real-c limsup 依凍結零慣例。肯定 C 不需要建立任何 T_c 非空。否定方向需固定 ε>0 的無界 c、exact T_c 反例序列；有限大 c 的違例、偏差趨零或連續譜不夠。C-sharp 含 C，但不是 same outcome；本次沒有開始 C-sharp 深評。checkpoint-3 身分與11項近似候選比對見[中性原報告](https://github.com/chimingchang/selective-open-problems-atlas/blob/ebfd7a6c56e187998f9bf6cad60afcc0a643c7b9/research/criteria-handoff-review/2026-09-09/mb001-intake/complete-v2/payload/scratch/V2/neutral-review.md)；沒有既存相同 source/parent 成果被宣稱釋放。

## 當前 primary 查核

本輪實際取得全文 bytes，讀承重段落並記版本、查詢、失敗與日期，詳 [primary-source-check.json](https://github.com/chimingchang/selective-open-problems-atlas/blob/ebfd7a6c56e187998f9bf6cad60afcc0a643c7b9/research/criteria-handoff-review/2026-09-09/mb001-intake/complete-v2/payload/scratch/V2/MB001-C/primary-source-check.json)。以下是獨立範圍判斷，不是照抄上游 audit。

- [Gliozzi 2019 v4](https://arxiv.org/html/1908.00029v4) 在 leading large-c sum-rule 後明加截斷譜數的強假設 m<n0。該條件未列入 T_c，故不能直接用其結論結束 C。
- [Gliozzi 2020 v3](https://arxiv.org/html/2007.00684) 明確聲稱 BTZ 上界。承重推導由固定有限 n 的漸近截斷轉到需要前 m(c)+1 條式子的有限代數矛盾；本輪未定位隨 c 增長所需 n 的 uniform 控制。這是一項要解決的來源適用性缺口，並非本輪證明論文錯誤。
- [Tierz 2025 v1](https://arxiv.org/html/2512.00361v1) 亦有直接聲稱。其 Definition 3.3 附近以 0=A_vac+∫Φρ、A_vac<0、Φρ≥0 導出矛盾，但這組符號條件本身容許兩项抵消。該來源不能依摘要或此推導被採為已驗證的完整 C；本輪未修補證明。
- [HMR](https://arxiv.org/html/1905.01319) 的解析 Virasoro 上界係數約0.1176008，仍高於1/12；[幾何方法](https://arxiv.org/html/2308.11692v3) 與[整數性方法](https://arxiv.org/html/2308.08725) 提供真實的有限約束與整數排除工具，沒有給本題完整移轉。
- [2026 primal 方法](https://arxiv.org/html/2604.01275) 的近 c=1 有限截斷結果不能代替 C 的一致全域上界。[Stringy partition function](https://arxiv.org/html/2308.01787) 明有連續非真空譜，故本輪反方向檢視不把它當 exact T_c 序列。

後兩組資料可支持尚存方法距離，但不足以消除前兩個強聲稱，因此 open 留 `unknown_pending_source_scope_resolution`。查閱日不是原命題 open 日期；未向作者發送訊息，也未做數學 checker、求解或 witness 搜尋。

## A1、M、N、D

A1 對象是同一完整普遍上界。現有 route 的承重答案是新的全稱解析排除論證，不是一個已知固定 exact predicates 即足夠的有限直接物件。核函數的有限公式不會自動處理全 c/ε、全 spin、無限和交換與 tail；一份 problem-specific 全域證明樹也不因可機器檢查而變 A1。若後續出現有限參數物件與既存通用充分準則，仍可另評；本次沒有以「漸近」兩字自動否決。R0 24h/192coreh、8 workers/16GiB/10GiB input/100GiB work 的完整核驗成本未知，與本次研究資源分帳。

M1–M5 全級比較後採 M3：完整上界會固定重要專門領域的普遍 leading 譜邊界，超過固定 c 或有限階改良。不能把純引力存在性、CFT 實現、一般分類或尚未包含的新方法外溢算成 M4/M5。這是指定成果的假設價值，非聲稱它仍確定未解。

N1–N5 全級比較後保留2–3。[Quanta 原創報導](https://www.quantamagazine.org/using-the-bootstrap-physicists-uncover-geometry-of-theory-space-20170223/) 確有 bootstrap、量子重力與黑洞的非專門受眾，但報導涵蓋的成果比此 torus 上界寬廣。專業新聞價值有據，跨科學受眾的指定成果轉移仍有限；不得把「解決黑洞資訊問題」當 C 的結果。N3 門檻尚未證立，MN-OR 由 M 支持。

D 檢視任一完整解答：有限工程帶7–8沒有已定位的全解算法；8–9及9–9.5有技巧/結構障礙支持，但當前強聲稱範圍衝突妨礙首次解答難度校準；9.5以上亦不能借一般量子重力名氣。故 numeric unknown 有明確停查理由。負向也需 unbounded exact integer family，未發現可降低全題難度的單一有限反例路線。D 不作資格門檻。

## Fit、完整 stage 與成本

R3、G3、L_m3 的依據是已定位的具體接口：AI 可提出帶 c,ε 域的核 basis/係數、spin 或整數 count 區間候選，再由真空符號、positivity、swapping 前提、區間是否含整數及量詞適用性給出可反駁回饋。完整拒收可有研究價值；沒有把 pass/fail 一律壓低，也沒有要求已實測 AI gain。S2 表示已知部件真實存在，但通往全 T_c、1/12 的關鍵橋梁仍缺，未達關鍵部件已可實質適配的完整程度。

H 與 T 共用原 C-stage-v1，不縮成「跑幾個 SDP」或「重播連續譜不合法」。從方法準備、完整 family 形成到全量詞判定、失敗、獨立覆核與收尾都要入帳。來源有精度、固定階數與工具設定，但沒有足以估計完整方法開發及反覆全輪的規模，因此 H/T/F 留 null。[完整成本卡](https://github.com/chimingchang/selective-open-problems-atlas/blob/ebfd7a6c56e187998f9bf6cad60afcc0a643c7b9/research/criteria-handoff-review/2026-09-09/mb001-intake/complete-v2/payload/scratch/V2/MB001-C/cost-and-conditions.json) 逐項列出責任與未知；可估的準備/收尾7–18真人時只是局部規劃，不是全stage總額。

資源按每題40真人時、14日、兩席Pro20x規劃參照、$500追加；十題共20席規劃而非保證容量，十題共享兩台Studio。每題初始6 workers/1000coreh/64GiB/1TiB及可選50GPUh不是此卡已證需求，也不把四卡視為獨占兩host。核心方法與全帳未可辯護，所以不是 conditional-ready；無已證必要超額亦不代表可行。

C 另列保存 domain、公式、假設、來源 hash、拒收原因與回滾條件。局部診斷可以重用，不能算主成果進度或免掉下輪核驗成本。[L split 與全項資料](https://github.com/chimingchang/selective-open-problems-atlas/blob/ebfd7a6c56e187998f9bf6cad60afcc0a643c7b9/research/criteria-handoff-review/2026-09-09/mb001-intake/complete-v2/payload/scratch/V2/MB001-C/assessment.json) 分開機制、證據、目標移轉及未知 gain。

## Statement 與封存

公開有界查詢加上固定 commit 的 Mathlib、Formal Conjectures、Physlib 目錄查閱，未定位完整 C statement。Mathlib `eda2e61d0616efeb868bc0523055b548e5bd761b` 中 eta、上半平面與 S/T 作用已定位並讀實際定義。Virasoro/Sugawara 形式化僅找到原作者論文摘要相關線索，HTML404；未拿相關代數定理充當 C。

表述難度判 medium：可直接定義譜資料與分析等式，不必先建立全部 CFT 或 Virasoro 表示理論；仍須組裝離散/整數/收斂、複數 exponent branch、空集和全量詞。沒有完整公開 code 可對讀，因此 status `related_only`。AI 語義判斷、真人審查與 build 證據分欄；未執行 Lean、未代簽 P5，也不將 medium 換算固定人時。詳 [statement.json](https://github.com/chimingchang/selective-open-problems-atlas/blob/ebfd7a6c56e187998f9bf6cad60afcc0a643c7b9/research/criteria-handoff-review/2026-09-09/mb001-intake/complete-v2/payload/scratch/V2/MB001-C/statement.json)。

本輪原判及來源、查詢日志、當時 worklog 由 `seal.json` 固定。先交 C，待 root 釋放後才開始 C-sharp；兩卡首輪完成後，再接受至多一次具名聚焦比較。剩餘具名缺口為 C-OPEN-1/2、C-METHOD-1、C-COST-1、C-SERVICE-1；不以空泛unknown代替已做的檢查。


