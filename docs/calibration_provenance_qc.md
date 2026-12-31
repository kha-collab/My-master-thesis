# ECG voltage calibration provenance — QC decision / 心電圖電壓校準來源 — 品管判定

> **Micro-QC closeout, 31 December:** The six bounded evidence investigations and local preservation checks are complete. The surviving N03 array matched all 480,000 values for 16 official training records; N05 metadata recovered 10/10, with 44/44 chunk names and sizes. The original N11 protocol was also hash-verified directly from the repository. These strengthen provenance but do not establish full historical waveform/cache identity or release Georgia inference. [Detailed bilingual closeout](micro_qc_20261231.md).  
> **12 月 31 日微型品管結案：** 六項限定證據調查及本機保存核對已完成。現存 N03 陣列之 16 筆官方訓練紀錄共 480,000 值完全相符；N05 復原 10/10 中繼資料及 44/44 分塊名稱與大小。另直接核對儲存庫內 N11 原始流程雜湊。此加強來源追溯，但不證明完整歷史波形／快取身分，亦不放行 Georgia 推論。[雙語詳細結案](micro_qc_20261231.md)。

**31 December 2026 (Taipei) · Conditional PASS for historical thesis consolidation; Georgia inference HOLD.**  
**2026 年 12 月 31 日（台北時間）· 歷史論文證據整合有條件通過；Georgia 推論暫緩。**

[Project overview / 專案總覽](../README.md) · [N13H audit and release gates / 校準稽核與放行條件](notebook13h_post_qc_release_gates.md) · [N15 evidence / 證據整合](notebook15_evidence.md)

This decision preserves the frozen experiments and their reported results. It limits physical-amplitude and causal interpretations; it is not a new evaluation, a calibration correction, or clinical approval.  
本判定保留凍結實驗與既有結果，限定實體振幅與因果解讀；並非新增評估、校正資料或臨床核准。

## 1. Evidence and its limits / 證據與界線

| Evidence / 證據 | Supported finding / 支持之發現 | Remaining limitation / 剩餘限制 |
|---|---|---|
| N13H Cells 01–04 | 40 sampled training ECGs (5 per fold, folds 1–8); 8 direct digital comparisons and 32 canonical digital fingerprint comparisons agreed with the official reference. Local header gain 200 vs official 1,000 ADC counts/mV, baseline zero. / 40 筆訓練集抽樣（第 1–8 折各 5 筆）；8 筆直接數位比較與 32 筆標準化數位指紋比較相符。本地標頭增益 200、官方 1,000 ADC 計數/mV，基線為零。 | Full-cohort waveform identity and calibration not established. / 未建立全族群波形身分與校準。 |
| N05 historical header audit (Cell 07) / 歷史標頭稽核 | 21,837 headers: reported gain 200, zero baselines/ADC offsets, zero read errors. / 21,837 份標頭回報增益 200、基線及 ADC 偏移為零、無讀取錯誤。 | Header consistency is not physical calibration. / 標頭一致非實體校準。 |
| N13H Cells 08–09 | 7/7 historical artifact hashes, 2/2 official metadata identities, 13/13 checkpoint scaling fields reported matched. / 回報 7/7 歷史產物雜湊、2/2 官方中繼資料身分及 13/13 權重尺度欄位相符。 | Configuration identity is not original training-waveform identity. / 設定身分非歷史訓練波形身分。 |
| Cohort / 族群 | 21,837 directory records = 21,799 official source records + 38 additional directory records matching the official removal list; 21,799 − 1 preprocessing exclusion − 411 outside the mapped task = 21,387 analytic ECGs. / 目錄 21,837 筆＝官方來源 21,799 筆＋與官方移除清單相符的額外 38 筆；21,799 − 1 筆前處理排除 − 411 筆未納入對應任務＝21,387 筆分析 ECG。 | Filename membership is not byte identity; the 38 directory extras are distinct from the 38 posterior amplitude flags. / 檔名對應非位元組一致；額外 38 筆與後壁振幅標記 38 筆不同。 |
| Cells 05–07, 10A–11B / 來源追溯 | Recovered source excerpts and historical output transcripts support the producer–consumer pathways below. / 復原程式片段與歷史輸出紀錄支持下列生產與使用途徑。 | Original N06 array hash was not recorded; exact historical N08 chunk bytes remain unresolved. / N06 原始陣列未記錄雜湊；N08 歷史分塊位元組身分未明。 |

Evidence level: QC inspected an uploaded 48-cell notebook with six saved N13H outputs, recovered transcript content, repository sources and summary documents. The previously verified 49-cell V8 is a different file; its hash/backup checks were reported by the researcher. Cells 01–04, 08–09 are accounted for in saved outputs, and 05–07, 10A/B and 11A/B in separate transcripts. Local backup matching and cloud sync were researcher-reported; original raw-log completeness and remote restoration were not independently established. No private payloads were re-executed or uploaded here.  
證據層級：品管檢閱上傳之 48 格筆記本（六格 N13H 保存輸出）、復原紀錄內容、儲存庫程式及摘要文件。先前核對的 49 格 V8 為不同檔案，其雜湊／備份檢查由研究者回報。第 01–04、08–09 格有保存輸出，第 05–07、10A/B、11A/B 格有獨立紀錄。本機備份相符與雲端同步由研究者回報；原始紀錄完整性及遠端還原未獨立建立。此處未重跑或上傳私人產物。

## 2. Why the discrepancy matters / 尺度差異的意義

For identical digital counts `d` and zero baseline, the local convention gives `d/200`, whereas the official convention gives `d/1000`. The ratio is five for nonzero counts. This is demonstrated in the audited sample, not asserted for every historical model input.  
相同數位計數 `d` 且基線為零時，本地慣例為 `d/200`，官方慣例為 `d/1000`；非零計數換算比為五。此差異於抽樣範圍獲證實，並非宣稱全部歷史模型輸入皆如此。

```mermaid
flowchart TD
    A["PTB-XL source / 來源"] --> B["N03 WFDB physical decoding / WFDB 電位解碼"]
    A --> C["N05 digital / 1000 / 數位值除以 1000"]
    A --> P["N12 historical header decoding / 歷史標頭換算"]
    B --> D["NPY path; exact historical bytes unresolved / 陣列路徑已定位、位元組未明"]
    C --> E["NPZ path; exact historical bytes unresolved / 分塊路徑已定位、位元組未明"]
    D --> F["N06 waveform / 波形模型"]
    E --> G["N08 spatial / 空間模型"]
    F -. "Shared historical RMS / 共用歷史 RMS" .-> G
    F --> H["N09 / N15 saved-prediction comparison / 保存預測比較"]
    G --> H
    P --> I["Linear V7–V9 synthesis / 線性合成"]
    I --> J["N13B numerical QC; measured fidelity unresolved / 數值品管、實測忠實度未明"]
```

The frozen N06 RMS parameter is 0.2066801650809059 (historically recorded as mV), fitted on 17,083 training ECGs / 512,490,000 values. For a uniform positive factor on both input and the data used to fit RMS, `(k*x)/(k*RMS) = x/RMS` in ideal arithmetic. This is not proof of identical historical inputs, especially when N08 uses a different storage path and reuses the N06 RMS.  
凍結 N06 RMS 參數為 0.2066801650809059（歷史記錄單位為 mV），由 17,083 筆訓練 ECG／512,490,000 個值估計。若輸入及 RMS 擬合資料同乘正比例常數，理想算術下可抵銷；但非證明歷史輸入相同，尤其 N08 採不同儲存途徑並沿用 N06 RMS。

The Candidate C renderer uses per-lead 1st/99th percentiles and proportional padding, so ideal positive rescaling can cancel. Exact historical pixels, floating-point effects, validity checks and probabilities are not thereby verified invariant. Fixed-range rendering and absolute thresholds do not share this cancellation guarantee.  
Candidate C 繪圖採逐導程第 1/99 百分位與比例邊距，理想正比例縮放可抵銷；但歷史像素、浮點效應、有效性檢查及機率尚未證實不變。固定顯示範圍及絕對振幅門檻無此抵銷保證。

## 3. Final dependency and thesis disposition / 最終相依性與論文定位

Status refers to the calibration question, not overall model validity. No complete experiment has been verified unaffected.  
狀態針對校準問題，並非整體模型效度；尚無完整實驗獲證實不受影響。

| Experiment / 實驗 | Exposure / 相依性 | Permitted conclusion / 可支持論述 |
|---|---|---|
| N03 | WFDB physical decoding, historical source gain unresolved / WFDB 電位解碼、歷史來源增益未明 | Source pathway identified; not proof of original N06 array bytes or physical scale. / 已定位途徑，非原陣列位元組或電位證明。 |
| N05 | Digital/1,000 agrees with sampled official convention; historical chunks unresolved / 除以 1,000 與抽樣官方慣例相符；原分塊未明 | Retain historical preprocessing QC; no whole-cohort physical identity claim. / 保留歷史前處理品管，不主張全族群電位一致。 |
| N06 | Historical NPY, training-only RMS; exact training array unavailable as a verified identity / 歷史 NPY、僅訓練集 RMS；原陣列身分未驗證 | Retain historical waveform baseline; qualify physical scale. / 保留歷史波形基準，限定電位解讀。 |
| N07 | Image cache, percentile/axis logic and shared RMS references; exact lineage unresolved / 影像快取、百分位／座標範圍及 RMS 參照；來源未明 | Secondary historical color comparison; matched analysis exploratory, original ordered pairs unavailable. / 次要歷史色彩比較；配對分析屬探索性，原始順序配對表未取得。 |
| N08 | NPZ path and N06 RMS; potential cross-path scale difference / NPZ 與 N06 RMS，潛在跨途徑尺度差異 | Retain as historical complete-pipeline comparison, not architecture-only effect. / 保留歷史完整流程比較，非單一架構效果。 |
| N09 / N15 | Saved prediction statistics, upstream qualifications inherited / 保存預測統計，承接上游限制 | Reproduced full-cohort scoring; not new validation or physical calibration. / 完整族群計分重現，非新增驗證或電位校準。 |
| N10 | Historical age-color/gray cache, renderer provenance unresolved / 歷史年齡著色／灰階快取及繪圖來源未明 | Supplementary historical experiments only. / 僅歷史補充實驗。 |
| N11 / N12 v9 | Per-lead adaptive rendering; exact historical N11 image-cache manifest missing / 逐導程自適應繪圖；N11 原始影像快取清單未取得 | Retain frozen paired test comparison; no clear macro advantage detected, not equivalence. / 保留凍結配對測試比較；未見明確宏平均優勢，非等效證明。 |
| N12 posterior / N13B | Sampled header-conversion discrepancy; linear synthesis / 抽樣標頭換算差異；線性合成 | Numerical QC under original decoding; 38/7/4 historical threshold counts retained, not corrected physiological amplitudes or clinical abnormalities. / 原解碼慣例下數值品管；保留歷史門檻計數 38/7/4，非校正後生理振幅或臨床異常。 |
| N13C Georgia | Legacy gain issue; official-header reconciliation documented / 舊版增益問題；已記錄官方標頭核對 | Technical feasibility only; no external performance, inference HOLD. / 僅技術可行性；無外部效能，推論暫緩。 |
| N13H | Bounded source and calibration audit / 範圍受限的來源及校準稽核 | Close evidence-recovery task with limitations; no automatic correction. / 帶限制結束證據復原，不自動校正。 |
| N14 | Inherits Candidate C input and rendering provenance / 承接 Candidate C 輸入及繪圖來源 | Fold-9 parity and exploratory 15-pair XAI; no clinical morphology validation. / 第 9 折一致性與 15 組探索性 XAI；無臨床形態驗證。 |
| N16 | Fixed nominal ±2 mV display, clipping, extracted features and masks; fivefold error not demonstrated here / 名目固定 ±2 mV 顯示、截幅、特徵及遮罩；未證實本實驗有五倍偏差 | Supplementary fold-9 development-validation, checkpoint selection on same fold, single seed, nominal intervals; not independent test or clinical benefit. / 補充性第 9 折開發驗證、同折選擇權重、單一種子、名目信賴區間；非獨立測試或臨床效益。 |
| N16S | Inherits N16; bounded fresh-runtime probability parity / 承接 N16；範圍受限新環境機率一致性 | Descriptive engineering evidence, not independent calibration or retraining. / 工程描述性證據，非獨立校準或重新訓練。 |

## 4. Mandatory reporting boundaries / 必要論述界線

- Preserve N06 minus N08 and Candidate C gray minus color directions, numbers, cohorts and definitions. Their respective saved-prediction scoring results are retained; differences between complete systems cannot be assigned uniquely to architecture, color, or calibration. / 保留 N06 減 N08 與 Candidate C 灰階減彩色的方向、數值、族群及定義；保留保存預測計分結果；完整系統差異不能單獨歸因於架構、色彩或校準。
- Retain N12's 38 records and all historical threshold/visual annotations. If all eight inputs were uniformly fivefold scaled and coefficients fixed, the linear outputs would scale fivefold. This conditional mathematical result does not identify corrected outlier counts, validate measured V7–V9 or diagnose posterior MI. / 保留 N12 的 38 筆及既有門檻與視覺註記。若八導程均同乘五倍且係數固定，線性輸出亦同乘五倍；此條件式數學結論非校正後異常計數、實測 V7–V9 驗證或後壁梗塞診斷。
- Distinguish voltage calibration from calibration of predicted probabilities; neither is established by numerical parity alone. / 區分實體電壓校準與預測機率校準；僅數值一致性不能證明任一者。
- Georgia requires official input calibration, a frozen and justified N06 input/scale contract (including compatibility with historical training inputs), a clinically reviewed endpoint and confirmed comparator, frozen exclusions and statistical analysis, and institutional authorization before inference. Broad CD is not a subtype-specific score; absent codes are not confirmed negatives. / Georgia 推論前須具備官方輸入校準、凍結且有依據的 N06 輸入與尺度規格（含歷史訓練輸入相容性）、臨床覆核終點與確認比較組、凍結排除規則及統計分析、機構授權。廣義 CD 非亞型專屬分數；缺乏代碼非確認陰性。
- No rerun, fold-10 access, training, relabeling, cache correction or recruitment is authorized by this QC decision. Optional future sensitivity work requires a separately identified protocol and approval. / 本品管判定不授權重跑、存取第 10 折、訓練、重新標註、快取校正或招募；未來選擇性敏感度研究須獨立標識流程並獲核准。

## 5. Sources / 證據來源

- [N13H pinned evidence, including recovered transcript assessment / 含復原紀錄評估之固定版本](https://github.com/kha-collab/My-master-thesis/blob/775db62ded8863af35648c8de19f4dc4a768f3a1/docs/notebook13h_post_qc_release_gates.md)
- [PTB-XL v1.0.3 official release / 官方版本](https://physionet.org/content/ptb-xl/1.0.3/)
- [N13 validation / 驗證](notebook13_validation.md) · [Preprocessing / 前處理](preprocessing.md)
- [N12 posterior QC / 後壁品管](notebook12_qc.md) · [Candidate C renderer / 繪圖程式](../src/candidate_c/renderer.py) · [Candidate C QC / 品管](candidate_c_qc.md)
- [N14 XAI](notebook14_xai.md) · [N15 evidence / 證據](notebook15_evidence.md) · [N16](notebook16_physiological_coloring.md) · [N16S](notebook16_supplementary_post_qc_audit.md)
