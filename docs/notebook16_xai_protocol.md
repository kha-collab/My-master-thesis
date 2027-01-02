# Notebook 16 XAI protocol / 第 16 號筆記本可解釋性分析方案

**Draft for QC review · 30 December 2026**  
**品質審查草案 · 2026 年 12 月 30 日**

*Evaluating Waveform, Spatial and Color-Coded Representations for Multi-Label Electrocardiogram Classification Using Deep Learning*  
*以深度學習評估波形、空間與色彩編碼表徵於多標籤心電圖分類之表現*

## 1. Completed evidence / 已完成的證據

This review reconciles the documented results. It does not constitute an independent rerun or verification of the private files. N14 and N16 are distinct representation experiments.  
本次核對依據已記錄的結果，未獨立重跑或檢查私人檔案。N14 與 N16 為不同的表徵實驗。

| Evidence / 證據 | Documented finding / 已記錄發現 | Interpretation / 解讀 |
|---|---|---|
| N14 sample / 樣本 | Frozen N11 Candidate C, fold 9. Fifteen quantitative ECG–target pairs, three per label, and three separate illustration pairs. The 32-ECG preflight and 2,146-ECG parity run are reported passes. / 凍結 N11 Candidate C，第 9 折。量化分析 15 組 ECG－目標配對，每類三組，另三組為圖例。32 筆前測與 2,146 筆一致性檢查均據報通過。 | Paired exploratory sample. Illustrations do not contribute to effect estimates. / 配對探索性樣本。圖例不納入效果估計。 |
| N14 Grad-CAM and masking / 熱圖與遮罩 | Target presigmoid logit at `conv4.pointwise`. Top-minus-mean of 12 area, lead and time-distribution-matched random masks. CD had positive logit advantages in 3/3 cases per arm, with means +0.142904 color and +0.213487 grayscale. Color NORM was positive in 0/3 cases. / 使用 `conv4.pointwise` 與 sigmoid 前目標 logit；比較高歸因區遮罩與 12 個面積、導程及時間分布配對的隨機遮罩平均值。CD 兩組均為 3/3 正值，彩色平均 +0.142904、灰階 +0.213487；彩色 NORM 為 0/3。 | Mixed faithfulness under white-fill occlusion. Fill can remove trace and rendering elements and introduce contrast boundaries. / 白色填補遮蔽下的忠實度證據不一致。填補可能抹除波形與繪圖元素，並產生新的對比邊界。 |
| N14 chroma and identity / 色度與同一性 | Color CD mean edited-minus-original probability +26.47 percentage points across three cases. Integer PIL `L`, ink support and geometry were preserved as reported. Grayscale pixels were identical in 15/15. Maximum score residuals were 0.00390625 logit and 0.00016677 probability. / 彩色 CD 的介入後減介入前平均機率變化為 +26.47 個百分點，共三筆。據報保留 PIL `L` 整數值、波形墨跡像素及幾何。灰階 15/15 筆像素相同，最大分數殘差為 logit 0.00390625、機率 0.00016677。 | Sensitivity to the specific edit. Score residual source is unresolved. / 僅反映特定介入的敏感度；分數殘差來源未明。 |
| N14 randomization and morphology / 權重隨機化與形態 | Three defined native-map Spearman comparisons per arm. Medians 0.135418 color and 0.388479 grayscale. Archived CAMs were blended onto re-rendered ECGs. / 每組三項可計算的原生熱圖 Spearman 比較，中位數分別為彩色 0.135418、灰階 0.388479。封存熱圖疊於重新繪製的 ECG。 | Descriptive parameter-dependence check. Clinical morphology adjudication is pending. / 屬描述性權重依賴性檢查，臨床形態判讀仍待審閱。 |
| N16 V4 | Fold 9 was used for checkpoint selection and reporting (2,146 ECGs, 1,917 patients). D1−D0 macro AUROC +0.005921 [0.002925, 0.008930], D1−D5 +0.005319 [0.002238, 0.008582]. / 第 9 折用於選模及報告（2,146 筆 ECG、1,917 位受試者）；宏平均 AUROC 差如左。 | Nominal patient-bootstrap intervals conditional on the selected single-seed fits. These are performance contrasts, with the source of the differences still open. / 名目病人群集重抽樣區間以選定的單一種子模型為條件。此為效能比較，差異來源尚待釐清。 |
| N16S | Fresh CPU sample had 480/480 probabilities within 0.0001 across six arms and 16 ECGs. Fold-9 conflict flag 984/2,146 (45.85%), mean affected sample fraction 0.435707%, clipping >1% in 39 ECGs (1.82%). Every ECG had at least one ST/T uncolored event. / 全新 CPU 環境以六組、16 筆抽樣，480/480 個機率在 0.0001 內。第 9 折衝突 984/2,146（45.85%），平均受影響樣本比例 0.435707%；39 筆（1.82%）截斷比例超過 1%。每筆至少一次 ST/T 未著色。 | Sampled numerical recovery and descriptive engineering audit. The ST/T flag is constant at the ECG level and does not imply complete absence of ST/T coverage. / 屬抽樣數值復原與描述性工程稽核。ST/T 指標在 ECG 層級為常數，並不代表 ST/T 完全未覆蓋。 |

Sources / 來源：[N14](notebook14_xai.md) · [N16](notebook16_physiological_coloring.md) · [N16S](notebook16_supplementary_post_qc_audit.md)

**Computational faithfulness** is score response to a specified intervention with matched controls. **Morphology plausibility** is independent expert judgment about the waveform and approximate region. Grad-CAM summarizes coarse positive spatial attribution for a target and can depend on architecture, rendering or color. Visual agreement with algorithmic boundaries reuses the same representation rule. Neither maps nor input perturbations establish clinical reasoning or the causal mechanism behind an AUROC contrast.  
**計算忠實度**指指定介入下相對於配對對照的分數反應。**形態合理性**指專家對波形與大致區域的獨立判斷。Grad-CAM 提供目標類別的粗略正向空間歸因，可能受架構、繪圖或顏色影響。與演算法邊界吻合會重用同一表徵規則。熱圖與輸入擾動均無法證明臨床推理或 AUROC 差異的因果機制。

## 2. Proposed N16 design / 擬議 N16 設計

**Scope and freeze.** D0 is grayscale, D1 uses accepted ECGDeli-derived P, QRS, inferred ST (QRS offset to T onset) and T intervals, and D5 displaces chroma along each lead's ink sequence. D5 retains color abundance and displaced structure. Use the selected epoch-3 checkpoints, all-zero auxiliary inputs and fold-9 data only. Pin model, renderer, preprocessing, masks, split and archive hashes. Verify joins using ECG IDs, original array indices, target rows, patient groups and frozen reference probabilities. Track a distinct N16 manifest and do not inherit N14's layer, geometry, tolerance or evidence.  
**範圍與凍結。** D0 為灰階；D1 使用 ECGDeli 接受之 P、QRS、推定 ST（QRS 終點至 T 起點）與 T 區間；D5 沿各導程波形墨跡序列移動色度，保留色彩豐度及移位後結構。僅用已選定的第 3 輪檢查點、全零輔助輸入及第 9 折資料。固定模型、繪圖程式、前處理、區間遮罩、切分及封存雜湊，使用 ECG ID、原始陣列索引、目標列、病人群組及凍結參考機率核對對應關係。N16 獨立建檔，N14 的層、幾何、容許差與證據均各自追溯。

**Sampling proposal for QC.** Engineering check only on up to eight distinct patients from the N16S recovery sample, in deterministic order after deduplication (proposed seed 161409). Score a single prespecified STTC logit per ECG even when STTC is absent. A later, separately approved descriptive pilot could use up to 40 distinct fold-9 patients with balanced STTC label status and coverage diversity, ranked by frozen seeded order without scores or maps. Keep all five targets for later, if justified, and preserve co-label counts. Freeze cutoffs, quota shortfalls, sampling frame, exclusions and replacement rule before scoring. Keep the engineering, quantitative and figure-selection roles explicit.  
**供 QC 審閱的抽樣。** 工程檢查僅使用 N16S 復原樣本中至多八位不同病人的 ECG，去重後依固定順序（擬議種子 161409）選取。每筆固定計算一個 STTC logit，包含 STTC 標籤陰性樣本。日後若另獲核准，可在第 9 折選取至多 40 位不同病人進行描述性先導分析，平衡 STTC 標籤狀態並涵蓋不同覆蓋程度，不依分數或熱圖選樣。如果有充分研究理由，再考慮其他目標；保留共標籤筆數。先凍結切點、配額不足處理、抽樣母體、排除及替補規則，再進行評分。明確區分工程檢查、量化分析及圖例選取。

### Placement and abundance / 位置與色彩豐度

For the same underlying waveform create aligned A, four seeded displaced versions S, and neutral N, plus the exact archived D5 transform for provenance. In the strict counterfactual, permute existing RGB assignments among ink pixels within the same lead and integer PIL `L` stratum. Preserve support, coordinates, per-pixel `L`, per-lead RGB histogram and background. Restrict movements to prespecified slots along the ink ordering. Verify checks on saved rasters and the actual tensors entering the common preprocessing path (geometry, shape, normalization and identical auxiliary zeros). Log temporal displacement and fraction of ink actually recolored, including conflict and rejected intervals. A strict shift that is effectively unchanged or fails any invariant is logged as inconclusive. Report the original D5 transform separately if it cannot meet the stricter invariants. Neutralization preserves `L` and support while intentionally changing the RGB histogram.  
由同一波形產生對齊 A、四組固定種子移位 S、去色 N，並保留封存的 D5 轉換以核對來源。嚴格反事實在同導程、相同 PIL `L` 整數層內重新排列波形墨跡像素的現有 RGB 值，保留墨跡範圍、座標、逐像素 `L`、各導程 RGB 直方圖及背景。將移動限制於預先設定的墨跡序列位置。核對儲存影像與實際模型輸入的幾何、形狀、正規化及全零輔助向量。記錄時間位移與實際改色比例，並標記衝突及拒絕區間。若移位幾乎無變化或未通過任一不變性檢查，列為無法判定。若原 D5 轉換無法符合較嚴條件，另行分析。去色保留 `L` 與墨跡範圍，並刻意改變 RGB 直方圖。

Compare within the frozen D1 model using the signed target-logit difference `z(A) - mean(z(S))` as the proposed primary descriptive contrast. Report signed edited-minus-original probability changes in percentage points with the reference labeled, alongside `z(A)-z(N)` in D1 and `z(native displaced)-z(N)` in D5. Also score A and S in D5 as out-of-native-context comparisons. D0 receives the identical neutral image tensor for repeat checks and checks that A and S have exactly the same grayscale projection. Record same-batch duplicate score residuals before interpreting small effects. Plot sensitivity against per-lead chroma abundance, neutral fraction and segment coverage from unedited inputs, with case and label context. Preserved-histogram shifts constrain an abundance explanation for a within-case score change; a null shift result cannot exclude shortcut use.  
在凍結 D1 模型內以 `z(A) - mean(z(S))` 作為擬議的主描述性差值。另列明基準、報告介入後減介入前的機率變化（百分點）、D1 的 `z(A)-z(N)` 及 D5 的 `z(原始移位)-z(N)`。D5 亦評估 A 與 S，並註明偏離原生輸入情境。D0 重複接收完全相同的去色張量，並核對 A 與 S 轉灰階後完全一致。先記錄同批重複輸入的分數殘差，再解讀小差異。繪製敏感度相對於各導程未編輯影像的色彩豐度、中性像素比例及分段覆蓋，附個案與標籤脈絡。直方圖相同的移位可限制用色彩豐度解釋同一個案的分數變化，但移位結果近零不能排除捷徑。

### Attribution, lead and time / 歸因、導程與時間

Locate the shared last spatial convolution from the pinned N16 implementation and verify tensor shape, finite gradients, target indexing and hook cleanup. Record native Grad-CAM from the presigmoid logit on each arm's native representation. Verify the 2,500-to-1,024 sample mapping, 12 lead rows, median centering, clipping and raster collisions. Use known lead and time impulses for geometry tests. Project fixed reference regions and pixel support onto the native grid by area overlap. Retain separate buckets for P, QRS, inferred ST, T, neutral/uncovered ink, conflict ink and background. Report CAM mass over the image and over foreground, plus enrichment against area- and lead/time-matched nulls. Keep masks and denominators fixed across variants. Log empty regions, ambiguous pixel membership, flat maps and unavailable scores. Display interpolation serves illustration only.  
由凍結 N16 程式定位共用的最後空間卷積層，核對張量形狀、有限梯度、目標索引及掛鉤清理。於各組原生表徵記錄 sigmoid 前 logit 的原生 Grad-CAM。核對 2,500 個樣本至 1,024 像素映射、12 個導程列、中位數置中、截斷及像素重疊。以已知導程及時間位置的脈衝檢查幾何。依面積交集將固定參照區域與像素範圍映射至原生熱圖格點。分開統計 P、QRS、推定 ST、T、中性／未覆蓋墨跡、衝突墨跡及背景。報告全圖與前景內的熱圖權重，並以面積與導程／時間配對的虛無對照估計富集程度。各變體使用固定遮罩與分母，記錄空區間、像素歸屬模糊、平坦熱圖與無法計算的分數。插值只用於顯示。

Test score reliance separately using high-attribution masks versus 12 independent seeded masks matched by area, lead/time and foreground support where feasible, plus a low-attribution comparator when support permits. Fix an equal-area lead-panel budget and fixed-width time windows before scoring. Record fill color and effective erased foreground. Contrast white occlusion with a separate `L`-preserving chroma edit on colored ink where applicable. On disposable checkpoint copies, run a small head-to-backbone parameter-randomization check. Report native map rank agreement and undefined correlations without a post-hoc threshold.  
另以分數反應測試依賴性：將高歸因區遮罩與 12 組獨立固定種子之隨機遮罩比較，盡可能配對面積、導程／時間及前景範圍；空間容許時加入低歸因區對照。預先固定等面積導程區段遮罩及固定寬度時間窗。記錄填色與實際移除的前景。在適用的彩色墨跡上，另測保留 `L` 的去色介入，與白色遮蔽分開報告。僅在暫用模型副本進行小型由輸出層至骨幹的權重隨機化檢查，報告原生熱圖秩次一致性及無法計算的相關值，不事後設定通過門檻。

### Coverage, clipping and analysis / 覆蓋率、截斷與分析

Record accepted samples and beats per lead/segment, rejected or absent markers, neutral pixels and conflict severity. Use original pre-raster amplitude clipping per lead and ECG, including the existing >1% review flag, separately from final-render quantization or gamut issues. Compare paired effects across prespecified coverage tiers and clipping/conflict levels descriptively, showing denominators, missing pairs and patient counts. A targeted follow-up could neutralize clipped or conflict-adjacent bands against matched accepted bands, with original geometry held fixed. A re-rendered amplitude scale changes geometry and belongs in a separate stress test.  
記錄各導程／區間接受之樣本及心搏數、被拒絕或缺失的標記、中性像素及衝突程度。分開記錄繪圖前各導程及各 ECG 的振幅截斷（含既有 >1% 審閱旗標）與最終影像量化或色域問題。按預先設定的覆蓋層級、截斷與衝突程度描述配對效果，列出分母、缺失配對及病人數。後續可固定原始幾何，將截斷或鄰近衝突區去色，再與配對接受區比較。調整振幅刻度會改變幾何，須歸入獨立的壓力測試。

Summarize paired means, medians, ranges, directions and failures. Average random masks and shifts within ECG before aggregation. Treat patients as resampling units if intervals are appropriate and report targets and strata as exploratory. Later, freeze a multiplicity plan before any formal secondary testing. Interpret effects as conditional on the fitted checkpoint, intervention and selected development cases. D2/D3 are optional only for the separate question of whether the same quantitative feature/missingness codes behave differently as image tint or numerical fusion. Their pathways differ, so keep their perturbations and estimands separate. D4 is outside the proposal.  
摘要配對平均數、中位數、範圍、方向及失敗情形。先在每筆 ECG 內彙整隨機遮罩與移位結果，再跨樣本彙整。如適合估計區間，以病人為重抽樣單位，並將目標及分層結果視為探索性。任何正式次要檢定前，須先凍結多重比較方案。效果解讀以所選檢查點、介入和開發集個案為條件。D2／D3 僅用於另一研究問題：相同的定量特徵與缺失代碼在影像著色或數值融合時是否有不同反應。因訊息路徑不同，介入與估計量各自報告。D4 不在本方案內。

## 3. Priority and resources for QC / 供 QC 審閱的優先順序與資源

The pass counts below are upper-bound planning units per stage under the draft budgets. A forward pass scores all five logits, and one CAM requires a target-specific forward and backward pass. GPU wall time is unmeasured. An approved benchmark should time load, render, forward, CAM backward and export separately, report peak VRAM, and project total time at the same batch size and precision.  
下列次數為依草案預算計算的各階段規劃上限。一次前向可取得五個 logits；每張 CAM 需針對目標執行一次前向及反向。GPU 實際耗時未測量。若獲准進行效能測試，須分別計時載入、繪圖、前向、CAM 反向及匯出，記錄 VRAM 峰值並以相同批次及精度估算整體時間。

| Priority / 優先 | Work and scientific value / 工作與科學價值 | Draft budget / 草案資源 |
|---|---|---|
| 0 | Freeze provenance, raster invariants, repeat-score floor and hook geometry. / 凍結來源、影像不變性、重複評分底線與掛鉤幾何。 | ≤8 ECGs, up to 24 native CAMs, up to 24 extra repeat-score forwards, plus up to 128 placement forwards if checked in the same benchmark. CPU rendering and one GPU session. / 最多 8 筆、24 張原生 CAM、24 次額外重複評分前向；若同次查核移位，再至多 128 次前向。CPU 繪圖及一次 GPU 工作階段。 |
| 1 | Within-checkpoint placement, chroma and abundance controls. / 檢查點內的位置、色度及色彩豐度對照。 | Up to 40 ECGs × (7 inputs each for D1 and D5 + 2 identical D0 inputs) = 640 forwards, no backward passes. Inputs include A, four S, N and historical D5. / 至多 40 筆，640 次前向，無反向；含 A、四個 S、N 及歷史 D5。 |
| 2 | Native regional attribution, matched masking and limited randomization. / 原生區域歸因、配對遮罩及有限度權重隨機化。 | At 40 ECGs, 120 native CAMs and up to 1,920 masked forwards (16 per arm-case: top, 12 random, low, one lead, one time). Up to 18 extra CAMs for three cases × three arms × two randomization stages. Extra fill variants need a separate capped budget. / 40 筆時為 120 張原生 CAM、至多 1,920 次遮罩前向，每組個案 16 次；另三筆、三組、兩階段至多 18 張隨機化 CAM。額外填補介入另設上限。 |
| 3 | Coverage, clipping and conflict association audit. / 覆蓋率、截斷與衝突的關聯稽核。 | CPU only for frozen metadata and paired summaries. Additional raster edits require a separate QC-approved budget. / 凍結中繼資料與配對摘要僅需 CPU；額外影像編輯須另核准預算。 |
| 4 | Blinded clinical review of morphology and regional plausibility. / 盲化臨床審閱形態及區域合理性。 | Design using up to 12 approved cases × at least two reviewers × two reads, prospectively time per read. CPU packaging from approved outputs only. / 設計以至多 12 筆核准個案、至少兩位審閱者、兩階段閱讀為原則，事先測試每次耗時；僅以核准產物進行 CPU 封裝。 |
| Conditional / 有條件 | D2/D3 feature-code and missingness-pathway comparison. / D2／D3 特徵代碼與缺失路徑比較。 | Hold until an independent question, frozen contrast and resource cap are approved. / 待額外問題、凍結比較及資源上限獲准。 |

## 4. Clinical review design / 臨床審閱設計

Ask Survey GPT to reconcile this draft with the existing clinical review framework, and prepare materials for Dr. Tsai and eligible independent ECG experts. Stage A gives each reviewer identical grayscale traces with documented display scaling, no algorithmic markers, attribution, target, score or arm. Collect technical quality, visible morphology, lead and time intervals when assessable, confidence, and explicit absent, uncertain and unassessable responses. Lock Stage A before any reveal. Stage B uses masked, randomized overlay aliases on the same grayscale underlay with arm, scores and algorithmic marker labels withheld. Reviewers rate overlap with prespecified morphology regions and plausibility. If needed, disclose the target uniformly after locking Stage A. Original chroma is a separate unblinded review.  
請 Survey GPT 與現有臨床審閱框架對照，為蔡醫師及符合資格的獨立心電圖專家準備材料。A 階段使用統一灰階波形及已記錄的顯示刻度，隱藏演算法標記、歸因、目標、分數與模型組別。記錄技術品質、可見形態、可判讀時的導程和時間範圍、信心，並區分未見、不確定及無法判讀。鎖定 A 階段資料後才揭露後續資訊。B 階段於同一灰階底圖上以匿名代碼及隨機順序呈現熱圖，隱藏組別、分數及演算法標記。審閱者評估與事先界定形態區域的重疊及合理性。若需揭露目標，須於 A 階段鎖定後統一揭露；原彩色呈現另作非盲化審閱。

Keep independent reads before adjudication. Report assessable denominators, interrater agreement on regions and ordinal plausibility, and how disagreements are adjudicated. Keep independent clinical markings separate from ECGDeli masks and from model perturbation results. Predefine rhythm/quality exclusions, rater training with separate examples, adjudicator masking and the protected alias key. If voltage calibration is unconfirmed, use a separately verified clinical display and document geometry mapping, or limit the review to qualitative morphology. If PTB-XL+ features are consulted as ancillary evidence, inventory any independence limits. The institutional ethics, reviewer consent and data-use determination comes before recruitment, sharing traces or collecting responses.  
先保留獨立審閱，再進行裁決。回報可判讀分母、區域與序位合理性的審閱者間一致性，以及分歧裁決流程。臨床獨立標記、ECGDeli 遮罩及模型擾動結果各自保存。預定心律／品質排除條件、使用獨立範例訓練審閱者、裁決者盲化及代碼對照表保護方式。若電壓校正仍未確認，應採另經核對的臨床顯示並記錄幾何對應，或將審閱限於定性形態。若引用 PTB-XL+ 特徵為輔助證據，應清楚列出獨立性限制。招募、分享波形及收集回應前，須先取得機構對倫理、審閱者同意及資料使用的判定。

```mermaid
flowchart LR
    A["QC approval and frozen inputs<br/>QC 核准與凍結輸入"] --> B["Verify raster edits<br/>核對影像介入"]
    B --> C["Score paired interventions<br/>評估配對介入"]
    B --> D["Map attribution on native grid<br/>原生格點歸因"]
    C --> E["Report paired effects and QC<br/>報告配對效果與品管"]
    D --> E
```

```mermaid
flowchart LR
    A["Ethics and data-use clearance<br/>倫理與資料使用許可"] --> B["Independent grayscale reads<br/>獨立灰階審閱"]
    B --> C["Lock morphology annotations<br/>鎖定形態標記"]
    C --> D["Randomized masked overlays<br/>隨機盲化疊圖審閱"]
    D --> E["Agreement then adjudication<br/>先估一致性再裁決"]
```

## 5. Planned figures and reporting / 規劃圖表與報告

| Figure / 圖 | Display and interpretation / 呈現與解讀 |
|---|---|
| Placement audit / 位置稽核 | A, strict S, historical D5 and N, with observed displacement, change/support maps and invariant checks. Show rule on synthetic ink before any approved individual example. / 顯示 A、嚴格 S、歷史 D5 及 N，附位移、改色／墨跡位置及不變性檢查；先以合成墨跡示範規則。 |
| Paired scores / 配對分數 | Per-case logit contrasts and summary, with exact sign convention and per-arm repeat floor. / 顯示各個案 logit 差值及摘要，附差值方向與各組重複評分底線。 |
| Attribution and audits / 歸因與稽核 | Native lead×time mass and region enrichment vs matched null, coverage/conflict/clipping distributions and missing denominators. / 顯示原生導程×時間權重、相對配對虛無的區域富集、覆蓋／衝突／截斷分布及缺失分母。 |
| Clinical plausibility / 臨床合理性 | After clearance, separate anonymized expert annotations from blinded overlay ratings and summarize agreement before consensus. / 獲准後分別呈現匿名專家標記及盲化疊圖評分，先摘要共識前的一致性。 |

Keep individual ECGs, maps and alias keys in the authorized research archive. Public reporting can use aggregate displays and synthetic geometry schematics. All N16 XAI analysis and clinical review in this document are proposed. Send the protocol to QC GPT for review of the strict shift, identity check, endpoint and sample, then obtain authorization for any execution or expansion.  
個別 ECG、熱圖及代碼對照表留於有權限控管的研究封存。公開報告可採彙總圖表與合成幾何示意。本文 N16 可解釋性分析與臨床審閱均為提案。應先交 QC GPT 審查嚴格移位、同一性檢查、終點及樣本，再取得執行或擴充授權。

## Methods references / 方法文獻

- Selvaraju et al. Class-specific Grad-CAM at a spatial layer. / 空間層上的類別特異性 Grad-CAM。[ICCV 2017](https://doi.org/10.1109/ICCV.2017.74)
- Adebayo et al. Parameter randomization for saliency-map sanity checks. / 以權重隨機化檢驗顯著圖對模型的依賴。[NeurIPS 2018](https://proceedings.neurips.cc/paper/2018/hash/294a8ed24b1ad22ec2e7efea049b8737-Abstract.html)
- Wagner et al. PTB-XL diagnostic dataset and fold provenance. / PTB-XL 診斷資料集與切分來源。[PhysioNet](https://physionet.org/content/ptb-xl/1.0.3/)
- Strodthoff et al. PTB-XL+ features and fiducials as algorithmic references. / PTB-XL+ 特徵及定位點作為演算法參照。[PhysioNet](https://physionet.org/content/ptb-xl-plus/1.0.1/)
