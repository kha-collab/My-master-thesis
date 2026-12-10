# PTB-XL preprocessing record / PTB-XL 前處理紀錄

**Status: frozen preprocessing protocol; documentation updated 10 December 2026.**  
**狀態：前處理流程已凍結；文件更新日期為 2026 年 12 月 10 日。**

This document records the preprocessing layer that precedes the later modelling experiments in this repository.  
本文件記錄本儲存庫後續模型實驗之前所使用的前處理層。

The three environments below are independent implementations of one protocol; they are not three competing preprocessing algorithms.  
以下三個環境是同一套流程的獨立實作，並不是三種互相競爭的前處理演算法。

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
raw 500 Hz ECG in physical mV
→ zero-phase high-pass Butterworth, 0.50 Hz, order 2
→ zero-phase low-pass Butterworth, 100 Hz, order 4
→ 50 Hz notch filter, Q = 30
→ resample 500 Hz → 250 Hz
→ float32/single, physical mV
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

The paired review identifies five ECGs for which the >5 mV flags differed. The evidence below gives the full cross-tabulation. An implementation-sensitive threshold effect is a possible explanation.  
逐筆複核發現有五筆心電圖的 >5 mV 標記不同，完整交叉表如下。差異可能與門檻對實作細節的敏感性有關。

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

An absolute amplitude above 5 mV is a review flag only.  
絕對振幅超過 5 mV 僅作為人工複核標記。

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
