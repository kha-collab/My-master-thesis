# Notebook 16S — Post-QC supplementary audit / 第 16S 號筆記本：追加品質稽核

> **31 December 2026 — calibration QC:** The clipping audit and bounded fresh-runtime recovery remain descriptive engineering evidence under historical inputs; neither establishes physical calibration nor identifies its causal effect on performance. [Scope and dependency matrix](calibration_provenance_qc.md).  
> **2026 年 12 月 31 日 — 校準品管：** 截幅稽核與範圍受限全新環境復原仍為歷史輸入下工程描述性證據，非實體校準證明，亦未建立其對效能之因果影響。 [範圍與相依性矩陣](calibration_provenance_qc.md)。

**30 December 2026 / 2026 年 12 月 30 日**

[Main six-arm experiment / 六組主要實驗](notebook16_physiological_coloring.md) · [Figure gallery / 圖集](notebook_figures.md)

This supplementary analysis follows the project QC review of Notebook 16 Version 4. It is a **post-hoc descriptive engineering audit and bounded fresh-runtime reproducibility check**, not an independent diagnostic evaluation. No original masks, representations, checkpoints or training protocol were changed. No new training, new segmentation, bootstrap or fold-10 modeling/evaluation was performed.  
本補充分析接續第 16 號筆記本第 4 版之專案品管審閱，為**事後描述性工程稽核及範圍受限的全新環境重現檢查**，非獨立診斷評估。原始遮罩、表示方式、檢查點及訓練流程皆未變更；未新增訓練、分段、重抽樣或第 10 折建模／評估。

## 1. Cohort and artifact recovery / 族群及產物復原

| Split / 切分 | ECGs | Patients / 病人 |
|---|---:|---:|
| Training / 訓練 (folds 1–8) | 17,083 | 14,822 |
| Development-validation / 開發驗證 (fold 9) | 2,146 | 1,917 |
| Total / 合計 | 19,229 | 16,739 |

Fresh-runtime Cell 31A verified the two original archive fingerprints, 31 final-package payloads, 16 portable recovery members, 76 compact checkpoints and 76 physiological-mask checkpoints. Historical mask/annotation fingerprints, coverage and 64,380 saved probabilities were recovered; patient separation passed. This does not establish the clinical correctness of the algorithmic delineation or byte identity with an unavailable pre-recovery full-cohort mask hash.  
全新環境第 31A 格核對兩個原始壓縮檔指紋、最終包 31 個內容檔、16 個可攜復原成員、76 個精簡快取及 76 個生理遮罩檢查點。歷史遮罩／標註指紋、覆蓋率及 64,380 個已保存機率皆復原，病人分離通過。這不能證明演算法分段具臨床正確性，也不能證明與未能取得之更早全族群遮罩雜湊完全一致。

## 2. Diagnosis-associated coverage / 診斷相關覆蓋率

![Training and validation label-positive minus label-negative physiological color coverage differences](figures/n16s-diagnosis-stratified-coverage.png)

**Figure S01 / 圖 S01.** Each cell is a target-positive minus target-negative mean coverage difference in percentage points, separately by split. These are descriptive ECG-level comparisons, not independent patient-level effects. The targets overlap; NORM is a mapped dataset label, not an independently adjudicated healthy control.  
每格表示各切分內目標陽性減陰性之平均覆蓋率差異（百分點），為 ECG 層級描述性比較，非獨立病人層級效應。各標籤可重疊；NORM 為資料集映射標籤，非獨立判定的健康對照。

| Target / 目標 | All colored sample difference, train / validation (pp) | D1 colored ink difference, train / validation (pp) |
|---|---:|---:|
| NORM | −4.49 / −5.13 | −3.69 / −4.04 |
| MI | +2.64 / +3.77 | +1.56 / +2.32 |
| STTC | +4.84 / +4.85 | +4.43 / +4.22 |
| CD | +1.53 / +2.25 | +1.12 / +1.69 |
| HYP | +2.29 / +1.51 | +3.66 / +3.00 |

Mean total physiological sample coverage was 60.9417% in training and 61.2103% in validation. The directions for total coverage and D1 ink coverage agree across splits for all five targets. This is descriptive consistency, not independent confirmation or proof of a causal pathway for classification improvement.  
訓練及驗證之生理樣本平均總覆蓋率為 60.9417% 與 61.2103%。五項標籤之總覆蓋率及 D1 墨跡覆蓋率差異方向於兩切分一致。此為描述性一致性，非獨立驗證，也非分類改善的因果機制證明。

## 3. Structured feature missingness and waveform clipping / 結構性特徵缺失與波形截斷

![Label-stratified all-lead ST feature missingness and clipping above one percent](figures/n16s-missingness-and-clipping.png)

**Figure S02 / 圖 S02.** Proportion of ECGs with all 12 ST_Elev features missing or waveform clipping above 1%, by target status and split. A missing ST feature is not evidence of absence of clinical ST elevation.  
各目標狀態及切分中，12 導程 ST_Elev 特徵皆缺失或波形截斷超過 1% 的 ECG 比例。ST 特徵缺失不代表臨床上沒有 ST 段抬高。

| Indicator / 指標 | Training / 訓練 | Validation / 驗證 |
|---|---:|---:|
| All ST features missing / 全部 ST 特徵缺失 | 2,668 (15.62%) | 322 (15.00%) |
| Partially missing ST features / 部分 ST 特徵缺失 | 0 | 0 |
| Clipping >1% / 截斷 >1% | 389 (2.28%) | 39 (1.82%) |
| Clipping >5% / 截斷 >5% | 4 | 0 |

The frozen missing-value code can carry information in D2 and D3. Clipping >1% is more frequent among CD- and HYP-positive ECGs in both splits. The shared rendering limitation is not an established explanation for the D1−D0 difference. No records were removed on these grounds.  
凍結缺失值代碼可能在 D2 與 D3 中攜帶資訊。兩切分中 CD、HYP 陽性 ECG 的截斷超過 1% 比例較高。共用繪圖限制並非已建立之 D1−D0 差異解釋；未因此排除記錄。

## 4. Interval conflict and rejection / 區間衝突與拒絕

![Target-positive minus target-negative differences in conflict prevalence and sample-level severity](figures/n16s-conflict-prevalence-and-severity.png)

**Figure S03 / 圖 S03.** Differences are target-positive minus target-negative (percentage points). Left: prevalence of ECGs containing any interval conflict. Right: mean proportion of samples affected, including unaffected ECGs. A frequent ECG-level flag can coexist with small average sample-level severity.  
差異為目標陽性減陰性（百分點）。左：含任一區間衝突的 ECG 比例；右：受影響樣本平均比例，包含無衝突 ECG。常見之 ECG 層級旗標可與較小的平均樣本層級影響並存。

| Conflict measure / 衝突指標 | Training / 訓練 | Validation / 驗證 |
|---|---:|---:|
| ECGs with conflicts / 有衝突 ECG | 7,703 (45.09%) | 984 (45.85%) |
| Mean affected samples, all ECGs / 全 ECG 受影響樣本平均比例 | 0.433722% | 0.435707% |
| Median / 中位數 | 0% | 0% |
| P95 / 第 95 百分位 | 2.446667% | 2.605000% |
| P99 / 第 99 百分位 | 7.503333% | 7.253500% |
| Maximum / 最大值 | 22.850000% | 24.016667% |
| Mean among affected ECGs / 有衝突 ECG 的平均比例 | 0.961868% | 0.950230% |

![Absolute prevalence of engineering rejection indicators](figures/n16s-absolute-rejection-prevalence.png)

**Figure S04 / 圖 S04.** These are ECG-level indicators of at least one recorded event, **not** fractions of beats or intervals rejected. Any recorded rejection and explicit ST/T uncolored events occur in 100% of both splits; P uncolored events occur in 98.85%/99.02%, QRS uncolored events in 9.68%/8.15%. No fully neutral leads, marker-count mismatches or global-lead beat-count mismatches were recorded by these indicators. R-anchor disagreement occurs in 31 training and 5 validation ECGs.  
這些為每筆 ECG 至少一次紀錄事件的指標，**並非**被拒絕的心搏或區間比例。兩切分任一拒絕及明確 ST／T 未著色事件皆為 100%；P 未著色為 98.85%／99.02%，QRS 未著色為 9.68%／8.15%。依此指標，未記錄完全中性導程、標記計數不符或全域／導程心搏計數不符。R 波錨點不一致出現於訓練 31 筆、驗證 5 筆 ECG。

A constant flag cannot discriminate target groups on its own. Coverage, rejection and conflict patterns may nevertheless vary with morphology, rhythm, feature availability, signal quality or algorithm behavior. This raises a possible information-channel/shortcut concern; it does not prove label leakage, a confounding mechanism, or that the D1 gain is caused by the audited indicators.  
常數旗標本身不能區分目標群組，但覆蓋率、拒絕及衝突模式可能隨形態、心律、特徵可用性、訊號品質或演算法行為變動。這提出可能的資訊通道／捷徑疑慮，但不能證明標籤洩漏、混雜機制或 D1 改善由這些指標造成。

## 5. Fresh-runtime sampled CPU inference / 全新環境抽樣 CPU 推論

![Six selected models reproduced on CPU with absolute probability errors far below the declared tolerance](figures/n16s-fresh-runtime-cpu-reproduction.png)

**Figure S05 / 圖 S05.** All six selected epoch-3 models recovered from original checkpoints. A deterministic label- and prediction-independent sample of 16 validation ECGs was decoded from 10 compact checkpoints; 6 × 16 × 5 = 480 probability comparisons against the recorded GPU predictions. The absolute tolerance was declared before inference (0.0001). Axes are logarithmic; the plotted errors are not performance intervals.  
六組第 3 輪選定模型皆由原始檢查點復原。依不使用標籤或預測值之確定性方法抽取 16 筆驗證 ECG，從 10 個精簡快取解碼；與原始 GPU 預測進行 6 × 16 × 5 = 480 項機率比較。絕對容許誤差於推論前宣告（0.0001）。橫軸為對數尺度，誤差非效能信賴區間。

| Arm / 組別 | Maximum absolute probability difference / 最大絕對機率差 |
|---|---:|
| D0 | 2.086 × 10⁻⁷ |
| D1 | 1.490 × 10⁻⁷ |
| D2 | 1.192 × 10⁻⁷ |
| D3 | 5.960 × 10⁻⁸ |
| D4 | 1.490 × 10⁻⁷ |
| D5 | 1.490 × 10⁻⁷ |

480/480 comparisons passed; 163 were exactly equal, mean absolute difference approximately 1.84 × 10⁻⁸, maximum 2.0861625671 × 10⁻⁷. Model state fingerprints were unchanged. Historical CPU recovery used the corrected original-array-index mapping (rather than the development row position) without changing the sample selection or tolerance. No optimizer was initialized and no new performance metrics were computed.  
480／480 項比較通過；163 項完全相等，平均絕對差約 1.84 × 10⁻⁸，最大 2.0861625671 × 10⁻⁷。模型狀態指紋未變。歷史 CPU 復原以修正後原始陣列索引對應取代開發集列位置，未變更抽樣方式與容許誤差。未初始化優化器，亦未計算新效能指標。

This is **sampled numerical inference reproducibility**, not full validation inference, independent retraining, or clinical validation. The standalone recovery notebook embeds the corrected source and removes the interactive history dependency. On 30 December 2026, all eight code cells completed in a fresh CPU runtime with no saved errors.  
此為**抽樣數值推論重現性**，非完整驗證集推論、獨立重新訓練或臨床驗證。獨立復原筆記本嵌入修正程式，移除互動執行歷史依賴。2026 年 12 月 30 日，八個程式格於全新 CPU 環境完成執行，無已保存錯誤。

### Standalone fresh-run confirmation / 獨立全新環境執行確認

| Measure / 指標 | Historical N16S audit / 歷史稽核 | Standalone fresh run / 獨立全新執行 |
|---|---:|---:|
| Python / PyTorch | 3.13.16 / 2.11.0+cu130 (CPU) | 3.13.18 / 2.11.0+cpu |
| Recovered models / 復原模型 | 6/6 | 6/6 |
| Validation ECGs / 驗證 ECG | 16 | 16 |
| Probability comparisons passed / 通過機率比較 | 480/480 | 480/480 |
| Exactly equal / 完全相等 | 163 | 152 |
| Maximum absolute difference / 最大絕對差 | 2.0861625671 × 10⁻⁷ | 2.086162567138672 × 10⁻⁷ |
| Mean absolute difference / 平均絕對差 | approximately 1.84 × 10⁻⁸ | approximately 1.91 × 10⁻⁸ |
| Predeclared absolute tolerance / 預先宣告絕對容許誤差 | 0.0001 | 0.0001 |
| Values exceeding tolerance / 超過容許誤差數 | 0 | 0 |

The deterministic sample, model fingerprints, protocol and tolerance were preserved. Floating-point exact-equality counts need not agree across runtime builds; the observed maximum error was about 479 times smaller than the frozen acceptance tolerance. Thirteen saved descriptive table outputs and the first four supplementary embedded figure previews matched the historical notebook exactly; the fifth preview (Figure S05) was regenerated for the fresh numerical results. The five displayed figures here remain the historical Version 5 previews, not a replacement with the new run's S05.  
確定性抽樣、模型指紋、流程及容許誤差均保持不變。不同執行環境的浮點完全相等數不必一致；觀察到的最大誤差約為凍結容許誤差的 1/479。13 個保存的描述性表格輸出及前四張補充內嵌預覽圖與歷史筆記本完全相符；第五張預覽圖（圖 S05）依全新數值結果重新產生。此頁五張圖仍為歷史第 5 版預覽圖，未以新執行的 S05 替換。

The saved fresh-run archive was recovered through Kaggle CLI after its interactive download link became unavailable; no notebook cell was rerun to retrieve it. The author's Mac verification matched the exact recorded archive SHA-256, all 36 internal payload hashes (37 members including the manifest), and all 33 separately downloaded publication files. The executed notebook, archive, Kaggle log and checksum inventories were verified in separate local and OneDrive backup folders; cloud synchronization was confirmed by the author. These are recorded artifact-verification results, not an external independent clinical or training replication.  
互動下載連結失效後，透過 Kaggle CLI 復原已保存的全新執行壓縮檔；復原過程未重新執行程式格。作者於 Mac 核對壓縮檔 SHA-256、36 個內部內容檔雜湊（含清單共 37 個成員）及 33 個另外下載之出版檔案，皆一致。已執行筆記本、壓縮檔、Kaggle 日誌與雜湊清單於本機及 OneDrive 分別備份核對，作者確認雲端同步完成。此為產物核對紀錄，並非外部獨立臨床驗證或重新訓練。

## 6. Interpretation and limitations / 解讀與限制

- The original fold-9 AUROC contrasts remain unchanged: D1−D0 +0.005921 [0.002925, 0.008930]; D1−D5 +0.005319 [0.002238, 0.008582]. Nominal paired patient-bootstrap intervals are conditional on fitted single-seed models selected on validation data. / 原第 9 折 AUROC 比較結果不變；名目成對病人群集重抽樣區間以經驗證集選定的單一種子模型為條件。
- This supplementary audit comprises 210 continuous/count and 140 binary descriptive comparisons, without new significance tests or confidence intervals. Repeated ECGs and overlapping targets limit interpretation; directional agreement is not independent replication. / 補充稽核含 210 項連續／計數與 140 項二元描述性比較，未新增顯著性檢定或信賴區間。重複 ECG 與標籤重疊限制解讀；方向一致不等於獨立重現。
- Algorithm-derived physiological segmentation has not been clinically adjudicated. A separate expert-review protocol under appropriate ethics and governance is needed before claiming clinical segmentation validity. / 演算法生理分段尚未經臨床判讀驗證；宣稱臨床分段有效性前，需依適當倫理及治理規範進行獨立專家審閱。
- No new fold-10 modeling values were selected; no independent test or external generalizability claim is made. / 未新增選取第 10 折建模數值；不宣稱獨立測試或外部泛化。

## 7. Evidence and public release boundary / 證據及公開界線

The five public PNGs are exact embedded display images from Version 5 Cell 31D, not the original 300-DPI PNG/PDF files. The private supplementary package contains 36 verified payloads plus its manifest, 16 aggregate tables, five figures in two formats and bilingual documentation. The five original main publication figures remain unchanged. No patient/ECG identifiers, raw signals, individual predictions, checkpoints, private packages or full notebooks are released here.  
五張公開 PNG 為第 5 版第 31D 格內嵌顯示圖的原始位元組，並非原始 300 DPI PNG／PDF。私人補充包含 36 個已核對內容檔及清單、16 張彙總表、五張雙格式圖與雙語文件。五張主研究出版圖保持不變；此處不公開病人／ECG 識別碼、原始訊號、個別預測、模型檢查點、私人資料包或完整筆記本。

| Private evidence identity / 私人證據身分 | SHA-256 |
|---|---|
| N16 Version 5 executed notebook / 第 5 版 | `cde23f6f46a1db2bce1b9710eac88f167d8d0e33bb3553b508ed3ff514d87fed` |
| N16S supplementary archive / 補充證據包 | `43945fb018fd27bfb3b864188a689db867d9dcfb723156797d99c4ee8558ddea` |
| Corrected Cell 31C source / 修正程式 | `989c6c4b4f92373bd375f6081c9d05377c8716f4a37dbdb8ac526e9505178865` |
| Standalone input notebook / 獨立復原原始筆記本（未執行版本） | `836c46715ccf141c96bcd3114f0b2b02c5ca2ec3b6a5f8fdfc58d1203af98f2c` |
| Executed standalone notebook / 已執行獨立復原筆記本 | `6edbe57a05678f7f27cdfdc5871397d17de5c9823685063088394f935feddd5d` |
| Standalone fresh-run supplementary archive / 獨立全新執行補充證據包 | `3e595277a743a1c5f75c45781c26fa351b8dca18c0e691b50bbcf449bd23b32e` |

**Source / 來源:** Author-provided N16 Version 5 saved outputs, Cells 31A–31E, the executed standalone recovery notebook, and the recorded local verification logs for the private evidence and both standalone artifacts. Hashes establish artifact identity, not clinical correctness. / 作者提供之 N16 第 5 版第 31A–31E 格已保存輸出、已執行獨立復原筆記本，以及私人證據與獨立復原產物的本機核對紀錄。雜湊證明產物身分，非臨床正確性。
