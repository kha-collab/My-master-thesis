# Notebook 13 — Validation evidence | 驗證證據

> **Micro-QC 01–07:** The bounded downstream evidence recovery has closed, with all six local and mounted OneDrive packages checksum-verified in the reported runs. Physical calibration remains conditional; measured posterior reference and Georgia release gates remain unresolved. [Detailed closeout](micro_qc_20261231.md).  
> **Micro-QC 01–07：** 限定範圍下游證據復原結案；回報執行中六組本機及掛載 OneDrive 工作包皆通過校驗。實體校準仍有條件；實測後壁參考及 Georgia 放行條件仍未解。[詳細結案](micro_qc_20261231.md)。

> **31 December 2026 — calibration QC:** The later N13H Cells 09–11B checks and separate transcript preservation are documented in the release-gate register. Evidence recovery is closed with limitations, not proof of full-cohort physical calibration; Georgia remains HOLD. [Scope and dependency matrix](calibration_provenance_qc.md).  
> **2026 年 12 月 31 日 — 校準品管：** 後續 N13H 第 09–11B 格核對及獨立紀錄保存已載於放行登錄。證據復原帶限制結案，非全族群實體校準證明；Georgia 仍暫緩。 [範圍與相依性矩陣](calibration_provenance_qc.md)。

**Milestone: 28 December 2026 — Notebook 13 Version 7 (author-reported version).**  
**里程碑：2026 年 12 月 28 日 — Notebook 13 第 7 版（研究者回報的版本）。**

This report distinguishes computational reproducibility, internal evaluation, external-data readiness, waveform accuracy, clinical validity and explanation validity. None is a substitute for another.  
本報告區分運算可重現性、內部評估、外部資料準備、波形準確性、臨床效度與解釋效度；各項證據不可互相取代。

## 1. Validation register | 驗證登錄表

| Task / 任務 | Status / 狀態 | Interpretation / 解讀 |
|---|---|---|
| PTB-XL classification / 分類 | Historical internal evaluation; sampled preprocessing and prediction parity passed / 歷史內部評估；抽樣前處理與預測重現通過 | No new fold-10 performance or tuning / 未重新計算測試效能或調整模型 |
| Georgia classification / 外部分類 | Technical feasibility and QC completed; reference endpoint pending / 技術可行性與品質稽核完成；參考終點待定 | No Georgia inference or external performance / 尚無 Georgia 推論與外部效能 |
| Synthetic V7–V9 / 合成後壁導程 | Full-cohort numerical audit: exact hashes plus targeted tolerance reconciliation / 全族群數值稽核：精確雜湊與差異容許誤差補充核對 | Not measured waveform fidelity; absolute calibration requires separate review / 非真實波形準確性；絕對振幅校正需獨立檢查 |
| Posterior MI / 後壁心肌梗塞 | Not clinically validated / 尚未臨床驗證 | Requires independent diagnostic reference / 需獨立臨床參考標準 |
| Potassium / 血鉀 | No validated model or ECG–lab cohort established in N13 / N13 尚無驗證模型或心電圖－檢驗配對族群 | Future separately numbered potassium feasibility study; access and governance prerequisites (N16 is now physiological ECG coloring) / 未來另行編號的血鉀可行性研究；資料權限及治理為前提（N16 現為生理心電圖著色） |
| XAI / 可解釋人工智慧 | Separate N14 workstream / 由 N14 獨立進行 | N13 parity does not establish explanation faithfulness or plausibility / N13 重現性不證明解釋忠實度或臨床合理性 |

## 2. Posterior lead numerical reproducibility | 後壁導程數值可重現性

![Bilingual posterior cache reproducibility diagram](figures/n13-posterior-reproducibility.svg)

The derived V7–V9 signals are a fixed linear transformation of eight standard ECG leads (I, II, V1–V6); they are not direct measurements of V7–V9. The frozen analytic cohort contains 21,387 recordings.  
衍生 V7–V9 為八個標準導程（I、II、V1–V6）的固定線性轉換，不是直接量測的 V7–V9；凍結分析族群共有 21,387 筆心電圖。

### Flagged-record audit | 標記紀錄稽核

| Measure / 指標 | Result / 結果 |
|---|---:|
| Flagged recordings / 標記紀錄 | 38 |
| Source files hashed / 原始檔案雜湊 | 76 |
| Signed source contributions / 帶正負號的來源貢獻 | 304 |
| Mathematical bound / 數學上界 | 38/38 |
| Exact Float32 sample matches / Float32 取樣值一致 | 570,000/570,000 |
| Tolerance failures / 超出容許誤差 | 0 |
| Max Float64-to-archived residual / 雙精度與快取最大差值 (mV, as decoded) | 3.8061523355 × 10⁻⁶ |
| MAE / 平均絕對誤差 (mV, as decoded) | 8.8981908559 × 10⁻⁸ |
| RMSE / 均方根誤差 (mV, as decoded) | 2.0329955112 × 10⁻⁷ |

The dominant absolute weighted source contribution at the derived peak was V6 in 32 recordings, I in 4, and V5 in 2; 15 of 38 peaks occurred within 0.5 seconds of a recording edge. These observations identify numerical contributors and locations, not underlying biological causes or diagnostic features.  
衍生峰值位置的最大絕對加權來源貢獻：V6 為 32 筆、I 為 4 筆、V5 為 2 筆；38 筆中有 15 筆峰值位於距紀錄邊界 0.5 秒內。此結果辨識數值貢獻與位置，不代表生理原因或診斷特徵。

### Full cohort and discrepancy investigation | 全族群及差異追查

| Measure / 指標 | Result / 結果 |
|---|---:|
| ECGs / 心電圖 | 21,387 |
| Derived samples / 衍生取樣值 | 320,805,000 |
| Exact archived waveform SHA-256 matches / 原始波形雜湊一致 | 20,873 (97.5966709%) |
| Original independent-summation hash mismatches / 原始獨立加總雜湊不一致 | 514 |
| Mathematical bounds passed / 數學上界通過 | 21,387/21,387 |
| Maximum difference in record peak / 紀錄峰值最大差異 | 0 |
| Historical and reconstructed peaks above 20 / 50 / 100 mV / 峰值超過門檻（依當時解碼） | 38 / 7 / 4 |
| Post-audit diagnostic sample / 稽核後診斷抽樣 | 16 mismatches + 4 controls / 16 差異＋4 對照 |
| All mismatch records re-examined / 全數差異紀錄補充稽核 | 514/514 |
| Historical matrix-product hashes reproduced / 歷史矩陣乘法雜湊重現 | 514/514 |
| Mismatch-subset samples / 差異子集取樣 | 7,710,000 |
| Differing Float32 sample values / Float32 差異取樣 | 572 |
| Supplemental numerical tolerance failures / 補充數值容許誤差未通過 | 0 |
| Max absolute Float32 residual / Float32 最大絕對差值 (mV, as decoded) | 2.0023361241 × 10⁻¹⁶ |
| Max Float64-to-archive residual / 雙精度與快取最大差值 (mV, as decoded) | 4.7515869284 × 10⁻⁷ |

The 20-record diagnostic sample first reproduced all original matrix-product hashes; each of the 16 discrepant recordings differed at one sample. The subsequent complete 514-record audit found 476 recordings with one differing value, 27 with two, 7 with three, 1 with four, 1 with five and 2 with six. The tolerance uses half the local Float32 spacing plus a conservative Float64 roundoff term (64 × machine epsilon × sum of absolute products). No signed-zero discrepancies were reported.  
20 筆診斷性抽樣首先重現全部歷史矩陣乘法雜湊；16 筆差異紀錄各僅有一個取樣差異。其後完整稽核 514 筆：476 筆有一個差異、27 筆有兩個、7 筆有三個、1 筆有四個、1 筆有五個、2 筆有六個。容許誤差包含局部 Float32 間距的一半，以及保守的 Float64 捨入項（64 × 機器精度 × 乘積絕對值總和）。未回報正負零差異。

This supports an arithmetic-order/rounding explanation, consistent with near-cancellation; it does not identify a particular BLAS instruction. Combined exact-hash or supplemental tolerance coverage is 21,387/21,387; 320,804,428 of 320,805,000 Float32 sample values (99.9998217%) were equal across the compared representations. This is an aggregate derived from the saved counts, not an additional full-cohort run. The original 514 hash discrepancies and original INVESTIGATE result remain preserved; the supplemental numerical audit passes.  
此結果支持運算順序與捨入誤差的解釋，與近相消情況一致，但不指認特定 BLAS 指令。合併精確雜湊或補充容許誤差核對涵蓋 21,387/21,387 筆；兩種表示法中 320,805,000 個 Float32 取樣值有 320,804,428 個相同（99.9998217%）。此比例由既有結果計算，非重新執行全族群。原始 514 筆雜湊差異及 INVESTIGATE 結果保留；補充數值稽核通過。

**Important limitation:** numerical parity does not demonstrate measured posterior waveform fidelity, clinical posterior-MI detection, or absolute physical signal calibration. N12/N13 posterior decoding and N06 preprocessing use differing gain conventions; a separate official PTB-XL calibration provenance audit is needed before treating extreme amplitudes as physical voltages. Do not retrospectively change the cache or interpret its flags as clinical abnormalities.  
**重要限制：**數值一致性不能證明真實後壁波形準確性、後壁心肌梗塞診斷能力或絕對物理電位校正。N12/N13 後壁導程解碼與 N06 前處理採用不同增益慣例；在把極端振幅解讀為真實電位之前，須另行稽核官方 PTB-XL 校正來源。不得回溯修改快取，也不可將振幅標記視為臨床異常。

## 3. Frozen N06 model recovery | 凍結 N06 模型重現

The original checkpoint, run configuration, split and saved predictions were hash-checked in the notebook. Strict model loading passed (1,025,733 parameters; best epoch 13). Target order: NORM, MI, STTC, CD, HYP (hypertrophy/enlargement, not hyperkalemia).  
筆記本內對原始權重、執行設定、資料分割及保存的預測執行雜湊核對；嚴格載入模型通過（1,025,733 個參數；最佳 epoch 13）。目標順序為 NORM、MI、STTC、CD、HYP（肥厚／擴大，非高血鉀）。

| Check / 檢查 | Result / 結果 |
|---|---|
| Fixed 16 training ECG preprocessing parity / 固定 16 筆訓練集前處理 | 16/16 passed; 479,974/480,000 exact Float32 values |
| Maximum preprocessing residual / 前處理最大差值 | 7.4505806 × 10⁻⁹ mV; tolerance 10⁻⁵ mV |
| Fixed 16 fold-10 prediction parity / 固定 16 筆測試集預測一致性 | 80/80 probabilities within 10⁻⁴ |
| Max / mean probability difference / 最大／平均機率差值 | 4.7216125 × 10⁻⁷ / 1.0250203 × 10⁻⁷ |

The recovered input path uses calibrated samples as specified in the historical N06 pipeline, 0.5 Hz high-pass, 100 Hz low-pass, 50 Hz notch, 500→250 Hz resampling, Float32 array of 2,500 × 12 and training-derived RMS scaling. These checks recover the historical implementation, not independent proof of physical calibration. No new fold-10 metrics, model selection, threshold tuning, or adaptation occurred.  
復原的輸入流程依歷史 N06 規格進行解碼、0.5 Hz 高通、100 Hz 低通、50 Hz 陷波、500→250 Hz 重取樣、2,500 × 12 Float32 陣列及訓練資料衍生 RMS 縮放。這些檢查重現歷史實作，並非獨立物理校正證明。未新增 fold-10 效能指標、模型選擇、閾值調整或適應訓練。

## 4. Georgia external-data technical audit | Georgia 外部資料技術稽核

![Georgia release calibration and candidate cohort, bilingual](figures/n13-georgia-readiness.svg)

The Kaggle copy contained all 10,344 MAT files byte-identical to the official PhysioNet Challenge 2021 v1.0.3 checksum entries. All 10,344 corresponding legacy headers differed; the official headers were recovered and individually checksum-verified.  
Kaggle 副本的 10,344 個 MAT 檔案均與 PhysioNet Challenge 2021 v1.0.3 官方雜湊完全相同，但 10,344 個舊標頭皆不同；官方標頭已逐一復原及核對雜湊。

| Metadata / 中繼資料 | Findings / 發現 |
|---|---|
| Sampling / 取樣 | 500 Hz, 12 leads / 12 導程 |
| Duration / 長度 | 10,292 × 10 s; 52 × 5 s |
| ADC gain / 數位增益 | 4,880/mV (legacy / 舊版) → 1,000/mV (official / 官方), all 124,128 lead specifications |
| Baseline / 基線 | Zero in both / 皆為零 |
| Lead order, dimensions, units / 導程順序、維度、單位 | 10,344/10,344 match / 一致 |
| Diagnosis annotations / 診斷標註 | All unchanged; 67 distinct codes / 全數未變；67 種代碼 |
| Age-field text / 年齡欄位文字 | 92 changes / 92 筆不同 |
| Sex field / 性別欄位 | No changes / 無變更 |

For identical digital counts and zero baseline, the corrected official-header conversion gives a voltage 4.88 times the legacy-header conversion. This is a release-calibration issue, not model performance. The initial 16-record waveform pilot using legacy gain is superseded for calibration purposes by the official-header QC.  
若數位計數相同且基線為零，使用官方標頭換算的電壓為舊標頭換算的 4.88 倍。這是版本校正問題，而非模型效能。原先使用舊增益的 16 筆波形試驗，在校正方面由官方標頭的品質稽核取代。

### Duplicate and waveform QC | 重複資料與波形品質

| Scope / 範圍 | Count / 數量 |
|---|---:|
| Entire release unique MAT hashes / 全部不重複 MAT 雜湊 | 10,250 |
| Duplicate groups / 重複群組 | 92 (90 pairs, 2 triples / 90 組雙筆、2 組三筆) |
| Members of duplicate groups / 重複群組成員 | 186 |
| Redundant recordings / 多餘副本 | 94 |
| Ten-second records / 十秒心電圖 | 10,292 |
| Unique ten-second MAT hashes / 十秒不重複雜湊 | 10,201 |
| Redundant ten-second files / 十秒多餘副本 | 91 |
| Low variance, processed min lead SD below 0.005 mV / 低變異 | 10 raw / 原始；9 unique / 去重 |
| Extreme amplitude, processed max above 5 mV / 極端振幅 | 81 raw and unique / 原始與去重皆 81 |
| Any QC flag / 任一品質標記 | 91 raw / 原始；90 unique / 去重 |
| Hypothetical remaining after deduplication and low-variance exclusion / 假設去重與排除低變異 | 10,192 |

All duplicate groups agreed on diagnosis sets and duration; no QC conflicts were found among identical ten-second hashes. One representative per hash and transfer of the historical low-variance rule are **proposals**, not applied exclusions. The 81 amplitude flags require documented review rather than automatic deletion. Patient overlap, repeated visits and transformed near-duplicates are not ruled out. Exact Georgia MAT hashes had zero matches against official Challenge PTB-XL MAT hashes, but this is not proof of patient independence or direct comparison with every historical thesis training waveform.  
所有重複群組的診斷集合及紀錄長度相同；相同十秒雜湊間無品質衝突。每組保留一筆及沿用歷史低變異規則皆為**建議**，尚未正式排除；81 筆振幅標記需有文件化審查，不可逕自刪除。尚不能排除病人重疊、重複就診或變換後的近似重複。Georgia MAT 雜湊與官方 Challenge PTB-XL MAT 雜湊無完全相同者，但不證明病人層級獨立性，也非與論文每筆歷史訓練波形直接比對。

## 5. Clinical mapping gate | 臨床對應審查關卡

![Bilingual 67-code mapping review inventory](figures/n13-crosswalk-review.svg)

The 67-code proposal was integrity-checked against the original historical mapping and frozen SCP dictionary. Sixteen specific terminology correspondences were verified technically (9 CD, 4 STTC, 3 HYP). No clinical mapping has been approved or frozen. Clinical review has been requested (author report); response pending.  
67 種代碼的提案已與原始歷史對應及凍結 SCP 字典進行完整性核對。16 種特定術語對應在技術上核對完成（CD 9、STTC 4、HYP 3），尚無臨床核准或凍結對應。研究者回報已提出臨床審查請求，目前等待回覆。

| Preliminary historical positive-code counts (before deduplication, ten-second records) / 歷史初步陽性代碼數（十秒紀錄，未去重） | Count / 數量 |
|---|---:|
| CD — conduction disturbance / 傳導障礙 | 1,608 |
| STTC — ST-T change / ST-T 改變 | 2,663 |
| HYP — hypertrophy/enlargement / 肥厚或擴大 | 2,071 |

Counts may overlap. These are historical feasibility counts, not final positive labels and not denominators for final performance. No confirmed disease-negative labels were created. Sinus rhythm alone is not proof of a normal ECG. Records without a mapped code must not become clinical negatives by default.  
計數可能重疊。這些是歷史可行性計數，並非最終陽性標籤或效能分母。未建立確定疾病陰性標籤；僅有竇性心律不能證明心電圖正常，缺少對應代碼也不能直接當作臨床陰性。

### Before external inference | 外部推論前

1. Define the intended use and clinically reviewed primary target (CD is a proposed candidate; STTC/HYP remain exploratory until reviewed). / 定義預期用途與經臨床審查的主要目標（CD 為候選；STTC/HYP 待審查前屬探索性）。
2. Freeze the annotation endpoint, treatment of uncertainty, and comparator definition. A code-present versus code-not-recorded endpoint, if justified, is annotation agreement rather than disease detection. / 凍結標註終點、不確定分類與比較組定義；若合理使用有代碼／無紀錄代碼終點，僅屬標註一致性，非疾病診斷。
3. Freeze official-header calibration, preprocessing, duplicate handling, QC/exclusions, missingness, overlap limitations and the analysis plan before viewing performance. / 在檢視效能前凍結官方標頭校正、前處理、去重、品質排除、缺失、重疊限制及統計計畫。
4. Apply the frozen N06 model without retraining or threshold optimization; report target-specific discrimination, calibration and appropriate uncertainty only when reference labels support them. When patient IDs are unavailable, identify record-level uncertainty as such; do not call it patient-clustered. / 不重新訓練或最佳化閾值，使用凍結 N06 模型；僅在參考標籤允許時報告各目標鑑別力、校準及適當不確定性。無病人識別碼時，必須明示紀錄層級不確定性，不得稱為病人群集分析。
5. Keep posterior waveform validation, posterior-MI detection and ECG–potassium validation separate. / 後壁波形驗證、後壁心肌梗塞診斷及心電圖－血鉀驗證均獨立處理。

## 6. Evidence register and reproducibility limitations | 證據登錄及重現性限制

Reviewed artifact: uploaded N13 notebook (43 cells, 31 executed code cells, no saved error outputs, 599,158 bytes). Its saved outputs and source were inspected, but not rerun. The user's terminal transcript reports hash-verified OneDrive and independent offline Mac backups; those copies were not directly accessed in this review.  
審查物件：上傳的 N13 筆記本（43 個儲存格、31 個已執行程式儲存格、無保存的錯誤輸出、599,158 位元組）。本次檢查程式與保存輸出，但未重跑。使用者終端紀錄回報 OneDrive 與獨立 Mac 離線備份雜湊驗證通過；本次未直接存取該副本。

| Evidence artifact / 證據物件 | SHA-256 (from notebook outputs or direct file review / 筆記本輸出或直接檔案檢查) |
|---|---|
| Uploaded N13 notebook / 上傳筆記本 | `9bb591b10d26b521c13bb5b4c0248951cede2962dcee6263df4d605c1f902ace` |
| Frozen split / 凍結分割 | `935cbe9c3f51fcc664e816e4703062839a0bc46fc16882dc6a5049c0c43738ae` |
| Posterior coefficient matrix / 後壁轉換係數矩陣 | `63a2b29bf8fefa8260e5732de43c459c310fe2103bca96bb2d06f78e5414e2b6` |
| N06 checkpoint / 模型權重 | `fa5b12d3ac914eb00812ef7884cc8ef914b93a40744029c0879ef9f4f9e097fd` |
| Frozen SCP dictionary / 凍結字典 | `ad05b0b1fcae83bb1230755ad9cfc7c96f303feddc08a4a9ad5bdc9ca63bac8f` |
| Flagged 38 audit ZIP / 38 筆稽核 | `855ed9fb07a2594c8e217c3540673d52d69fa0e7f3ffb944084812a12c586fd4` |
| Full cohort fingerprint audit ZIP / 全族群指紋稽核 | `891cccb4c925a774608449497251b1d34306c00a55e310b2f4bbbf2cbe93d829` |
| Diagnostic 20 audit ZIP / 20 筆診斷稽核 | `bf7aa4e13985827fd7410693589b15ee4d25c570168596acbf7e7ca2bcf86097` |
| All 514 numerical audit ZIP / 514 筆數值稽核 | `3e097e3cbf8bddc2b014deca02ddc10076398626cb4db79e201d8c49a8413b35` |
| Official Challenge checksum manifest / 官方雜湊清單 | `f29c2609343c38734f3a3d62be4a9052ca56a9e560e7ad2efc2118563fca2473` |
| Georgia technical evidence ZIP / Georgia 技術證據 | `19388de0e2922687344651a357068e9d3511038cd522305f8f44f3e5a46eb328` |
| Georgia waveform QC ZIP / Georgia 波形品質證據 | `9ace0c7dafc7b96b7a0c4559b9ad79d37a6cbe6df5a99a4187df2c5ced556b3d` |
| Mapping proposal manifest / 對應提案清單 | `95291f73f742b214ab8a20beefc5a0b2d146676374a58045e03ceb7e97a29087` |

In the saved notebook, historical numerical audit code is retained alongside supplemental checks. The saved source does not yet establish clean-kernel sequential reproducibility: the sample comparison depends on an interactive `read_native` helper and restored dependencies, and execution counts are not strictly in cell order. Future work should factor self-contained helpers into an isolated runner and verify a clean execution with explicit inputs; do not rerun the entire cohort merely to regenerate already verified results.  
保存筆記本保留歷史數值稽核及補充檢查。但尚未證明乾淨核心依序執行的可重現性：抽樣比較依賴互動式 `read_native` 輔助函式及恢復的相依項，執行順序也非嚴格依儲存格排列。後續應將獨立輔助函式整理為可單獨執行程式，明示輸入並確認乾淨執行；不需為重製已確認結果而重跑全族群。

The public repository contains aggregate results and newly designed figures, not record identifiers, waveform arrays, clinical correspondence, raw data, or private evidence archives. Hashes identify evidence but do not independently verify inaccessible archives. Historical section names N13B (posterior) and N13C (Georgia) are retained to match the existing artifact names, not to redefine the overarching thesis notebook plan.  
公開儲存庫僅包含彙總結果及新製圖表，不公開紀錄識別碼、波形陣列、臨床通信、原始資料或私人證據壓縮檔。雜湊用於識別證據，不等同於獨立核對未存取的壓縮檔。保留歷史 N13B（後壁）與 N13C（Georgia）名稱以配合既有證據檔案，不重新定義論文整體筆記本規劃。

## 7. Primary dataset references | 主要資料集參考

- [PTB-XL, PhysioNet v1.0.3](https://physionet.org/content/ptb-xl/1.0.3/).
- Wagner P et al. PTB-XL, a large publicly available electrocardiography dataset. *Scientific Data* (2020). [DOI](https://doi.org/10.1038/s41597-020-0495-6).
- [PhysioNet/Computing in Cardiology Challenge 2021, v1.0.3](https://physionet.org/content/challenge-2021/1.0.3/) — official release and calibration headers / 官方資料版本及校正標頭.
- Perez Alday EA et al. Classification of 12-lead ECGs: the PhysioNet/Computing in Cardiology Challenge 2020. *Physiological Measurement* (2020). [DOI](https://doi.org/10.1088/1361-6579/abc960).

**Current conclusion:** substantial technical preparation and numerical reproducibility evidence have been obtained. External clinical classification, measured V7–V9 fidelity, posterior-MI detection and potassium prediction remain separate, unestablished claims.  
**目前結論：**已取得重要技術準備及數值可重現性證據；外部分類的臨床效度、真實 V7–V9 波形準確性、後壁心肌梗塞診斷及血鉀預測皆是獨立、尚未確立的主張。


---

## 8. N13H — Calibration provenance and cohort reconciliation | 電壓校準來源與族群核對

**30 December 2026 — author-reported N13H Cells 01–08; supplemental evidence (see the 31 December QC update above).**  
**2026 年 12 月 30 日 — 研究者回報 N13H 第 01–08 個儲存格；補充證據（參見上方 12 月 31 日品管更新）。**

This dated addendum supplements, rather than replaces, the December 28 historical evidence. The results below are transcribed from the author's saved outputs and Mac/Kaggle terminal logs; the new source notebook files, archives and checkpoint were not independently reopened for this addendum.  
本日期增補不取代 12 月 28 日歷史證據。下列結果來自研究者保存的輸出及 Mac／Kaggle 終端紀錄；本次增補並未獨立重新開啟新稽核的原始筆記本、壓縮檔或模型權重。

### Calibration evidence | 校準證據

| Evidence / 證據 | Result / 結果 |
|---|---|
| Historical N05 full-directory header audit (recovered saved output) / N05 歷史完整目錄標頭稽核（復原保存輸出） | 21,837 headers, zero read errors; all 12 gains per record 200 counts/mV, zero baselines and ADC zeros reported; 500 Hz, 5,000 samples, 12 leads / 21,837 個標頭、無讀取錯誤；每筆 12 導程增益皆為 200 counts/mV，基線及 ADC 零點回報為零；500 Hz、5,000 點、12 導程 |
| Official PTB-XL v1.0.3 comparison / 官方版本比較 | 40 distinct training ECGs, five per fold 1–8; eight direct digital comparisons and 32 canonical digital-hash comparisons / 40 筆不重複訓練心電圖，fold 1–8 各五筆；8 筆直接數位比較、32 筆標準化數位雜湊比較 |
| Digital values represented / 所涵蓋數位值 | 2,400,000 (480,000 directly compared; 1,920,000 represented by hashes) / 2,400,000（480,000 直接比較；1,920,000 由雜湊表示） |
| Digital identity / 數位一致性 | 40/40; zero missing sentinel values reported / 40/40；回報無缺失哨兵值 |
| Sampled gain difference / 抽樣增益差異 | Local 200 vs official 1,000 counts/mV, zero baseline; same digital values, fivefold decoded amplitude discrepancy / 本地 200 與官方 1,000 counts/mV，基線為零；相同數位值，解碼振幅相差五倍 |
| Eight-record direct comparison / 8 筆直接比較 | N06 raw-conversion maximum residual 0; N12 header-conversion max residual 16.584 mV / N06 原始轉換最大差值 0；N12 標頭轉換最大差值 16.584 mV |

N05 source explicitly used digital/1,000 in its calibration investigation and batch preprocessing, including a comparison of MAT/1,000 with WFDB/5. N03 used WFDB physical signals; its input release and exact role in generating the archived N06 array must not be inferred from the filename alone. N06 consumes a frozen preprocessed array and applies training-only shared RMS scaling. The inspected N12 source uses header gain/baseline conversion and a fixed linear projection; the source snapshot has null execution counts, so historical execution is supported separately by the N13B numerical audit, not by those counts.  
N05 原始程式明確使用數位值除以 1,000 進行校準調查與批次前處理，並比較 MAT/1,000 與 WFDB/5。N03 採用 WFDB 實體訊號；不可僅憑檔名推定其輸入版本或其在產生 N06 歷史陣列中的確切角色。N06 讀取凍結前處理陣列，再進行僅由訓練集估計的共同 RMS 尺度轉換。所檢查 N12 原始程式使用標頭增益與基線換算及固定線性投影；該程式快照的執行次數為空，歷史執行須由 N13B 數值稽核獨立支持。

```mermaid
flowchart TD
    A["Same sampled digital values / 相同抽樣數位值"] --> B["N05: D / 1000"]
    A --> C["N12: (D - baseline) / gain"]
    B --> D["N06 historical array: producer lineage pending / 陣列來源待確認"]
    D --> E["Frozen shared training RMS / 凍結訓練 RMS"]
    C --> F["Local gain 200 vs official 1000 / 本地與官方增益"]
    F --> G["5× sampled decoded voltage / 抽樣解碼電壓五倍"]
    G --> H["Linear synthetic V7–V9 / 線性合成後壁導程"]
```

If a uniform fivefold input scaling applies to all eight inputs and coefficients are fixed, linearity implies a corresponding fivefold output scaling. This is a conditional implication, not a corrected full-cohort result. Historical gain uniformity is distinct from physical accuracy; the 40-record official comparison cannot establish official digital/physical identity for every record. No blanket cache correction, new training or full-cohort reconstruction is authorized by these results.  
若八個輸入導程皆具有一致五倍尺度差異，且係數固定，依線性性質輸出亦相差五倍。這是條件式推論，並非已校正的全族群結果。歷史增益一致性不等同物理準確性；40 筆官方比較無法證明全部紀錄的官方數位／物理一致性。本結果不授權全面校正快取、重新訓練或重跑全族群重建。

### Record membership reconciliation | 紀錄歸屬核對

Cell 08 reports 21,837 headers and MAT files with identical recognized ID sets, no header-only or MAT-only IDs, and no missing files for the frozen analytic cohort. The recovered historical metadata CSV contains 21,799 unique IDs, all present in the waveform directory. Its official-release byte identity was not verified in Cell 08. Filename membership does not prove waveform content identity.  
第 08 個儲存格回報 21,837 個標頭與 MAT 檔案，識別碼集合完全一致，無單獨標頭或 MAT 識別碼，凍結分析族群亦無缺檔。復原的歷史中繼資料 CSV 包含 21,799 個唯一識別碼，均存在於波形目錄；第 08 個儲存格未驗證其與官方發布版本的位元組一致性。檔名歸屬不證明波形內容一致。

```mermaid
flowchart TD
    A["Historical directory / 歷史目錄: 21,837"] --> B["Recovered source metadata / 復原來源中繼資料: 21,799"]
    A --> C["Outside source metadata / 來源中繼資料之外: 38"]
    B --> D["Frozen analytic cohort / 凍結分析族群: 21,387"]
    B --> E["Source IDs outside analytic cohort / 未納入分析之來源識別碼: 412"]
```

450 directory IDs lie outside the frozen analytic cohort (412 + 38). The 38 additional directory IDs are outside the analytic cohort; they are disjoint from the 38 N13B historical amplitude flags, which were inside it. The extra records' origin and the earlier exclusion-reason evidence are separate questions. No identifiers are published here.  
目錄中共有 450 個識別碼未納入凍結分析族群（412＋38）。額外的 38 筆目錄紀錄位於分析族群之外，與分析族群內 N13B 的 38 筆歷史振幅標記互不重疊。額外紀錄來源及先前排除理由證據仍為不同問題。本報告不公開識別碼。

### Frozen N06 input contract | 凍結 N06 輸入規格

The saved run configuration reports shared training RMS `0.2066801650809059` mV, fit on folds 1–8 only (17,083 ECGs, 512,490,000 values, exactly 17,083 × 2,500 × 12). Accumulation Float64; model scaling Float32; no mean subtraction, clipping, per-lead scaling or per-record scaling. The historical printed RMS `0.2066801651` agrees at the displayed precision. Cell 08 did not reload the checkpoint; reconcile its embedded scaling configuration with the previously verified checkpoint before deployment, and use the saved parameter with the historical Float32 transformation rather than refitting on Georgia.  
保存執行設定回報共同訓練 RMS 為 `0.2066801650809059` mV，僅使用 fold 1–8（17,083 筆心電圖、512,490,000 個值，即 17,083 × 2,500 × 12）。累加採 Float64，模型尺度轉換採 Float32；不減平均值、不截幅、不逐導程或逐紀錄縮放。歷史列印 RMS `0.2066801651` 在顯示精度下一致。第 08 個儲存格未重新載入模型權重；部署前須與先前驗證的模型內嵌尺度設定核對，依歷史 Float32 轉換使用保存參數，而非使用 Georgia 重新估計。

### Evidence register | 證據登錄

All SHA-256 values in this addendum are author-reported from logs; no claim of independent archive inspection.  
本增補之 SHA-256 均來自研究者紀錄，非獨立壓縮檔稽核。

| Artifact / 物件 | SHA-256 |
|---|---|
| N13H original combined 40 evidence ZIP / 原始合併證據 | `0c8dac33606f5681bd58498c6e5502a6b290151c56ccae80b3f41067ebd153f3` |
| Nested 8-record audit ZIP / 內嵌 8 筆稽核 | `1ebb20e9d9c81d56daad4b65ce9f7b0841360979e188ec0335c79c4bb170ae17` |
| Official PTB-XL checksum manifest / 官方清單 | `b7224b92b341511ec3ceb13dc6652079b2c36a06504bcb49506f157f51dc695d` |
| Historical N03 source notebook / 原始筆記本 | `ad0413758db1d40ff80900f46429219699266e0265bea4e9bf4906ada4657685` |
| Historical N05 source notebook / 原始筆記本 | `746d4cddf6a1f0088b791a5844d3c8a6455fe7fa2e8989368088bffff81c154f` |
| Historical N06 source notebook / 原始筆記本 | `d1c0170c20081e3e0714a7111c1a58164307f1fed9bf7486e4e9f1107fe2c968` |
| N12 source snapshot / 原始程式快照 | `405631f81b7e49f88f6b8dc4d6b3496e806b7591ef6ea49e782e3454d39b087c` |
| Recovered historical metadata / 復原歷史中繼資料 | `7600de9c1b27d181d850b3c6038a35d7c3ddb6bb33b702e3a20252a6859d216b` |
| N06 run configuration / 執行設定 | `e4fbb829f819d8736025cf9b082463e5077bac61b2986e06da3d3606fc20db26` |

The original combined ZIP (3,687,618 bytes; Cells 01–04) reportedly passed 4/4 consolidated and 3/3 nested payload checks, with matching SHA-256 on OneDrive and a Mac offline copy. Cells 05–08 are later log/source-inspection results; they are not asserted to be inside that ZIP. Preserve their executed source/output and logs separately.  
原始合併 ZIP（3,687,618 位元組；第 01–04 個儲存格）回報通過 4/4 合併及 3/3 內嵌文件核對，OneDrive 與 Mac 離線副本雜湊相符。第 05–08 個儲存格為後續紀錄與程式碼檢查結果，不宣稱已納入此 ZIP。應另行保存其執行程式、輸出及紀錄。

### Go/no-go | 執行決策

- **GO:** document N13H as sampled physical-calibration provenance and historical source/metadata evidence, preserve N13B numerical results, and investigate downstream representation dependencies selectively. / **可行：**將 N13H 記錄為抽樣實體校準來源及歷史程式／中繼資料證據，保留 N13B 數值結果，選擇性追溯後續表示法相依性。
- **HOLD:** Georgia inference until official calibration, frozen preprocessing/checkpoint contract, reviewed endpoint/comparator, cohort/QC and technical release gates are approved. Broad CD scores are not subtype-specific classifiers. / **暫緩：**Georgia 推論須待官方校準、凍結前處理與模型規格、經審查的終點及比較組、族群與品管及技術放行條件核准。廣義 CD 分數不是亞型專屬分類器。
- **NO-GO:** whole-cohort physical calibration claims, measured posterior fidelity, posterior-MI diagnostic validity, or automatic historical cache correction. No new fold-10 waveform access in N13H; no model inference or retraining. / **不可行：**宣稱全族群實體校準、實測後壁波形準確性、後壁心肌梗塞診斷效度，或自動校正歷史快取。N13H 無新增 fold-10 波形存取、模型推論或重新訓練。


### Post-QC follow-up | 品質審查後追蹤

[30 December N13H post-QC release-gate register / 12 月 30 日 N13H 品質審查後放行登錄](notebook13h_post_qc_release_gates.md): the 38 additional directory IDs exactly match the official v1.0.3 cumulative removal list (zero differences in either direction); the prior QC/eligibility audit is retained, and downstream dependency statuses and the frozen Georgia/N06 contract are documented. Subsequent Cell 09 reports the historical hash and embedded-scaling checks passed; original training-array identity and remaining inference release gates are unresolved. / 38 筆額外目錄識別碼與官方 v1.0.3 累計移除清單完全一致（雙向差集均為零）；保留先前品管及資格稽核，記錄下游相依狀態與 Georgia／N06 擬凍結規格。後續第 09 格回報歷史雜湊及內嵌尺度核對通過；原始訓練陣列身分與剩餘推論放行條件仍待確認。
