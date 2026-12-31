# PTB-XL preprocessing record / PTB-XL 前處理紀錄

> **Micro-QC 01–02 follow-up:** 16 sampled training records matched official header and waveform bytes; reconstructed N03 rows matched 480,000/480,000 float32 values. The ten N05 metadata files are recovered, including the digital/1,000 conversion config and freeze state (21,799 processed, 21,798 ready, 247 extreme flags retained). All 44 chunk names/sizes match, not necessarily historical bytes. [Closeout](micro_qc_20261231.md).  
> **Micro-QC 01–02 追加結果：** 16 筆抽樣訓練紀錄與官方標頭及波形位元組相符；N03 重建列 480,000/480,000 float32 值相同。已復原十份 N05 中繼資料，含數位值除以 1,000 設定及凍結狀態（21,799 筆前處理、21,798 筆可用、247 筆極值標記保留）。44 個分塊名稱與大小相符，非歷史位元組證明。[結案](micro_qc_20261231.md)。

> **31 December 2026 — calibration QC:** The frozen filter/resampling specification remains unchanged. N03 and N05 decoding conventions and the historical input bytes are distinct provenance questions; mV and amplitude flags below describe the intended or historical convention, not independently established full-cohort physical calibration. [Scope and dependency matrix](calibration_provenance_qc.md).  
> **2026 年 12 月 31 日 — 校準品管：** 凍結濾波／重取樣規格維持不變。N03 與 N05 解碼慣例及歷史輸入位元組身分為不同來源問題；下列 mV 與振幅標記描述預定或歷史慣例，非獨立建立之全族群實體校準。 [範圍與相依性矩陣](calibration_provenance_qc.md)。

**Status: frozen preprocessing protocol; documentation updated 10 December 2026.**  
**狀態：前處理流程已凍結；文件更新日期為 2026 年 12 月 10 日。**

This document records the preprocessing layer that precedes the later modelling experiments in this repository.  
本文件記錄本儲存庫後續模型實驗之前所使用的前處理層。

The three environments below implemented the same intended filtering/resampling protocol; implementation and input calibration equivalence are not established by that intent alone.  
以下三個環境實作相同的預定濾波／重取樣流程；此意圖不等同於實作及輸入校準一致性已獲證實。

## 1. Source data / 原始資料

| Item / 項目 | Frozen definition / 凍結定義 |
|---|---|
| Dataset / 資料集 | PTB-XL v1.0.3 |
| Source ECGs / 原始 ECG 數 | 21,799 |
| Source patients / 原始病人數 | 18,869 |
| Recording length / 記錄長度 | 10 s |
| Source sampling rate / 原始取樣率 | 500 Hz |
| Raw shape per ECG / 每筆 ECG 原始形狀 | 5,000 × 12 |
| Physical unit / 物理單位 | mV |
| Canonical lead order / 標準導程順序 | I, II, III, aVR, aVL, aVF, V1–V6 |

The public source is PTB-XL on PhysioNet.  
公開資料來源為 PhysioNet 上的 PTB-XL。

Dataset page: https://physionet.org/content/ptb-xl/1.0.3/  
資料集頁面：https://physionet.org/content/ptb-xl/1.0.3/

Version 1.0.3 DOI: https://doi.org/10.13026/kfzx-aw45  
1.0.3 版本 DOI：https://doi.org/10.13026/kfzx-aw45

PTB-XL v1.0.3 is distributed under CC BY 4.0; this repository does not duplicate the full source dataset.  
PTB-XL v1.0.3 採 CC BY 4.0 授權；本儲存庫不重複散布完整原始資料集。

## 2. Frozen signal-processing pipeline / 凍結訊號處理流程

The frozen sequence is:  
凍結後的處理順序如下：

```text
raw 500 Hz ECG (intended physical mV; historical calibration qualified)
→ zero-phase high-pass Butterworth, 0.50 Hz, order 2
→ zero-phase low-pass Butterworth, 100 Hz, order 4
→ 50 Hz notch filter, Q = 30
→ resample 500 Hz → 250 Hz
→ float32/single, historical nominal mV
→ 2,500 × 12 samples per ECG
```

No amplitude normalization is applied during preprocessing.  
前處理階段不進行振幅正規化。

This decision preserves physical voltage and inter-lead amplitude/spatial relationships for later waveform and Coloring ECG experiments.  
此決策用來保留實際電壓，以及導程間的振幅與空間關係，供後續波形與 Coloring ECG 實驗使用。

Any model-specific scaling or normalization must be documented separately and fitted using training data only.  
任何模型專用的縮放或正規化都必須另外記錄，而且只能使用訓練資料進行擬合。

## 3. Reference Python implementation / Python 參考實作

Jupyter/SciPy is the canonical method-development and reference pathway.  
Jupyter/SciPy 是主要的方法開發與參考實作路徑。

The recorded SciPy implementation uses second-order-section Butterworth filters with zero-phase `sosfiltfilt`, `iirnotch` with zero-phase `filtfilt`, and polyphase resampling with `resample_poly`.  
已記錄的 SciPy 實作使用二階節形式的 Butterworth 濾波器與零相位 `sosfiltfilt`、`iirnotch` 搭配零相位 `filtfilt`，以及 `resample_poly` 多相重取樣。

The Jupyter production run processed all 21,799 source ECGs successfully.  
Jupyter 生產流程成功處理全部 21,799 筆原始 ECG。

It identified one low-variance record and 247 extreme-amplitude review flags.  
它辨識出 1 筆低變異記錄，以及 247 筆極端振幅人工複核標記。

## 4. Independent MATLAB validation / MATLAB 獨立驗證

MATLAB is retained as an independent signal-processing validation pathway rather than the primary modelling environment.  
MATLAB 被保留為獨立訊號處理驗證路徑，而不是主要模型環境。

The authoritative MATLAB rebuild processed all 21,799 ECGs in 44 chunks with no processing errors and no NaN/Inf outputs.  
具權威性的 MATLAB 重建流程以 44 個區塊處理全部 21,799 筆 ECG，沒有處理錯誤，也沒有 NaN/Inf 輸出。

It identified the same single low-variance exclusion and 248 extreme-amplitude review flags.  
它辨識出相同的單一低變異排除記錄，以及 248 筆極端振幅人工複核標記。

The paired review identifies five ECGs for which the >5 mV flags differed. The evidence below gives the full cross-tabulation. An implementation-sensitive threshold effect is a possible explanation; the historical decoding/calibration dependency also limits interpretation.  
逐筆複核發現有五筆心電圖的 >5 mV 標記不同，完整交叉表如下。差異可能與門檻對實作細節的敏感性有關；歷史解碼／校準相依性亦限制解讀。

## 5. Kaggle/SciPy reproduction and production / Kaggle/SciPy 重現與生產

Kaggle/SciPy is the independent Python reproduction and GPU-oriented production pathway.  
Kaggle/SciPy 是獨立的 Python 重現與 GPU 導向生產路徑。

The Kaggle representation was reconciled to the official PTB-XL v1.0.3 cohort before production.  
Kaggle 中的資料表示在生產處理前，已與官方 PTB-XL v1.0.3 cohort 完成對齊。

The frozen production output contains 44 chunked NPZ files and processes all 21,799 source ECGs.  
凍結後的生產輸出包含 44 個分塊 NPZ 檔案，並處理全部 21,799 筆原始 ECG。

It records one low-variance record, 247 extreme-amplitude review flags, zero processing errors and zero NaN/Inf outputs.  
它記錄 1 筆低變異資料、247 筆極端振幅人工複核標記、0 筆處理錯誤，以及 0 筆 NaN/Inf 輸出。

The signal payload is approximately 2.44 GiB.  
訊號資料本體約為 2.44 GiB。

## 6. QC rule and sole preprocessing exclusion / QC 規則與唯一前處理排除

The sole preprocessing exclusion is ECG 12722 from patient 2818 because of a low-variance/flat V5 finding.  
前處理階段唯一排除的是病人 2818 的 ECG 12722，原因是 V5 出現低變異／近乎平坦的 QC 結果。

Therefore the preprocessing model-ready cohort is:  
因此，前處理後可供模型使用的 cohort 為：

- 21,798 ECGs.  
  21,798 筆 ECG。
- 18,868 patients.  
  18,868 位病人。

An absolute amplitude above the historical nominal 5 mV threshold is a review flag only, not a confirmed physical-voltage abnormality.  
絕對振幅超過歷史名目 5 mV 門檻僅作為人工複核標記，非確認之實體電壓異常。

Extreme-amplitude records are retained unless another explicit exclusion rule applies.  
除非另有明確排除規則，極端振幅記錄仍予以保留。

## 7. Why 21,798 preprocessing-ready ECGs become 21,387 modelling ECGs / 為何 21,798 筆前處理後 ECG 會變成 21,387 筆模型分析 ECG

The preprocessing cohort and the later supervised modelling cohort answer different questions and must not be conflated.  
前處理 cohort 與後續監督式模型 cohort 回答的是不同問題，不能混為一談。

Preprocessing produces 21,798 model-ready waveform records after the single signal-QC exclusion.  
前處理在排除唯一一筆訊號 QC 記錄後，得到 21,798 筆可供模型使用的波形。

The later five-superclass modelling task additionally excludes 411 records without at least one mapped target class.  
後續五大診斷 superclass 模型任務另排除 411 筆沒有至少一個可映射目標類別的記錄。

The counts below trace records through signal QC, target mapping and the patient-separated split.  
下圖呈現記錄如何依序通過訊號品管、標籤映射及以病人為單位的資料切分。

```mermaid
flowchart TD
    A["PTB-XL / 原始資料 21,799"] --> B["Signal QC / 訊號品管"]
    B --> Q["Flat V5 / V5 低變異排除 1"]
    B --> C["Preprocessing-ready / 完成前處理 21,798"]
    C --> D["Five target groups / 五大診斷類別映射"]
    D --> X["Outside label scope / 無適用標籤 411"]
    D --> E["Analytic cohort / 分析群體 21,387"]
    E --> TR["Training / 訓練 17,083"]
    E --> VA["Validation / 驗證 2,146"]
    E --> TE["Test / 測試 2,158"]
```

## 8. Cross-environment summary / 跨環境摘要

| Environment / 環境 | Role / 角色 | Processed / 已處理 | Low variance / 低變異 | Extreme >5 mV review flags / >5 mV 複核標記 | NaN/Inf |
|---|---|---:|---:|---:|---:|
| Jupyter/SciPy | Canonical reference / 主要參考 | 21,799 | 1 | 247 | 0 |
| MATLAB | Independent validation / 獨立驗證 | 21,799 | 1 | 248 | 0 |
| Kaggle/SciPy | Independent reproduction + production / 獨立重現＋生產 | 21,799 | 1 | 247 | 0 |

| Jupyter/SciPy flag / 標記 | MATLAB flagged / MATLAB 有標記 | MATLAB unflagged / MATLAB 無標記 |
|---|---:|---:|
| Flagged / 有標記 | 245 | 2 |
| Unflagged / 無標記 | 3 | 21,549 |

The archived MATLAB compact report (cells 19C-4B) gives 21,794/21,799 matching amplitude decisions and the two marginal totals. The cells above follow from those counts. Low-variance decisions agreed on all 21,799 ECGs, including the one exclusion.  
封存的 MATLAB 精簡報告（19C-4B）記載 21,799 筆中有 21,794 筆振幅判定一致，並列出兩套實作各自的標記總數。上表由這些數字推得。低變異判定於全部 21,799 筆均一致，包含唯一一筆排除記錄。

### Archive reconciliation / 封存紀錄核對

![Frozen supervised cohort by split / 凍結監督式研究族群的各切分筆數](figures/thesis-cohort-split.png)

The chart from the thesis progress materials shows the frozen supervised split. The source release and preprocessing-ready index have different denominators.  
此論文進度圖表顯示凍結後的監督式資料切分。原始發行版本及前處理後可用索引的總筆數不同。

| Cohort stage / 族群階段 | ECGs / 心電圖筆數 | Raw age=300 / 原始年齡編碼為 300 |
|---|---:|---:|
| PTB-XL v1.0.3 source / 原始資料 | 21,799 | 293 |
| N03 preprocessing-ready / 前處理後可用 | 21,798 | 293 |
| Frozen five-superclass analysis / 凍結五大診斷類別分析 | 21,387 | 285 |

On 22 December 2026, the recovered N03 QC-decision CSV and metadata index were reconciled with the official release and the frozen split. The QC row for ECG 12722 records minimum lead standard deviation of 0, reason `LOW_VARIANCE_OR_FLAT_LEAD`, and exclusion from the model-ready set. V5 localization is documented in the preprocessing review.  
2026 年 12 月 22 日，將尋回的 N03 品管決策 CSV 與後設資料索引，和官方資料與凍結切分完成核對。ECG 12722 的品管列記載最小導程標準差為 0、原因為 `LOW_VARIANCE_OR_FLAT_LEAD`，並從模型可用集合排除。V5 的定位另見前處理複核紀錄。

Reapplying the N06 SCP code-presence rule to the official label dictionary reproduced the 411 ECGs outside the supervised task and all five labels for every included ECG. Patient ID, fold, and waveform-array index also matched. Eight of the 411 out-of-scope records carried raw age=300, accounting for the two reported counts.  
以官方標籤字典重跑 N06 的診斷碼出現規則後，重現了監督式任務以外的 411 筆心電圖，且所有納入紀錄的五項標籤皆相符。病人 ID、分折及波形陣列索引亦相符。任務以外的 411 筆中有八筆的原始年齡編碼為 300，解釋了兩種計數的差異。

The [local audit script](../scripts/audit_ptbxl_cohort.py) uses the two source CSVs from the [official release](https://physionet.org/content/ptb-xl/1.0.3/), the archived N03 CSVs and the frozen split. It emits aggregate counts and input digests.  
[本機稽核程式](../scripts/audit_ptbxl_cohort.py) 使用[官方發行版本](https://physionet.org/content/ptb-xl/1.0.3/)的兩個來源 CSV、封存的 N03 CSV 及凍結切分。程式輸出彙總筆數與輸入檔雜湊值。

| Verified input / 已核對的輸入檔 | SHA-256 |
|---|---|
| `ptbxl_database.csv` (v1.0.3) | `7600de9c1b27d181d850b3c6038a35d7c3ddb6bb33b702e3a20252a6859d216b` |
| `scp_statements.csv` (v1.0.3) | `ad05b0b1fcae83bb1230755ad9cfc7c96f303feddc08a4a9ad5bdc9ca63bac8f` |
| `ptbxl_final_qc_decisions.csv` (N03) | `28725a2e8937674c83d1f1dcd7c0b920094f43dc00596e73c25c09c6361a2147` |
| `ptbxl_model_ready_index_metadata_qc.csv` (N03) | `f27341090e40bba3cf2e96db05c8647055af44a4241a6809dd9fd07547a37714` |
| `supervised_split_manifest.csv` (N06) | `935cbe9c3f51fcc664e816e4703062839a0bc46fc16882dc6a5049c0c43738ae` |

```bash
python scripts/audit_ptbxl_cohort.py \
  --source /path/to/ptbxl_database.csv \
  --scp /path/to/scp_statements.csv \
  --qc /path/to/ptbxl_final_qc_decisions.csv \
  --ready /path/to/ptbxl_model_ready_index_metadata_qc.csv \
  --split /path/to/supervised_split_manifest.csv
```

## 9. Reproducibility requirements / 可重現性要求

A reproducible release should preserve the following alongside any executable preprocessing source.  
可重現版本應在任何可執行前處理程式碼旁，同時保留以下內容。

- Dataset version and acquisition instructions.  
  資料集版本與取得方式。
- Canonical lead order and physical units.  
  標準導程順序與物理單位。
- Filter design, order, zero-phase implementation and notch Q.  
  濾波器設計、階數、零相位實作與 notch Q 值。
- Resampling method and target rate.  
  重取樣方法與目標取樣率。
- QC definitions and review-only versus exclusion rules.  
  QC 定義，以及「僅複核」與「排除」規則的區別。
- Record/patient identifiers for exclusions.  
  被排除記錄的 ECG／病人識別資訊。
- Chunk manifests, file sizes and SHA-256 hashes where shareable.  
  在可公開情況下保留分塊 manifest、檔案大小與 SHA-256 雜湊。
- Environment and package versions.  
  環境與套件版本。
- A documented relationship between preprocessing-ready records and task-specific analytic cohorts.  
  前處理後可用記錄與各任務特定分析 cohort 之間的明確關係。

## 10. Scientific boundary / 科學界線

Passing preprocessing QC does not establish diagnostic validity, posterior-lead reconstruction accuracy, potassium-estimation validity or external generalization.  
通過前處理 QC 並不代表已證實診斷有效性、後壁導程重建準確度、血鉀估測有效性或外部泛化能力。

Those claims require task-specific modelling and validation evidence.  
這些主張都需要各任務專屬的模型與驗證證據。
