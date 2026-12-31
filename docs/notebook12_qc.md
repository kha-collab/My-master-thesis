# Notebook 12 | Posterior-lead QC and classifier evaluation / 後壁導程品管與分類器評估

> **Micro-QC 04:** Historical numerical evidence reconciled all 21,387 records and the 514 initial fingerprint discrepancies. A conditional division of archived peaks by five yields four rather than 38 record peaks above the strict 20 threshold, only if uniform scale and linearity assumptions hold. This is not an empirically corrected cache; all original flags and records remain. [Conditional threshold table](micro_qc_20261231.md).  
> **Micro-QC 04：** 歷史數值證據核對 21,387 筆及初始 514 筆指紋差異。僅在一致尺度及線性假設成立下，封存峰值除以五後大於紀錄層級 20 門檻者為四筆而非 38 筆。此非實證校正快取；原有標記及紀錄均保留。[條件式門檻表](micro_qc_20261231.md)。

> **31 December 2026 — calibration QC:** All amplitude flags below are historical values under the original header decoding; 38/7/4 counts and all retained records are unchanged. N13H established a sampled fivefold conversion discrepancy, not corrected full-cohort amplitudes. Candidate C classification is a separate analysis. [Scope and dependency matrix](calibration_provenance_qc.md).  
> **2026 年 12 月 31 日 — 校準品管：** 下列振幅標記皆為原始標頭解碼下之歷史值；38/7/4 筆計數及保留紀錄維持不變。N13H 建立抽樣五倍換算差異，非校正後全族群振幅。Candidate C 分類為不同分析。 [範圍與相依性矩陣](calibration_provenance_qc.md)。

Notebook 12 performed two experiments. Their shared analytic cohort contains 21,387 ECGs. The signal used for each experiment is shown below.  
第 12 號筆記本執行了兩項實驗，兩者的分析群體皆包含 21,387 筆心電圖。下圖列出各實驗使用的訊號。

```mermaid
flowchart TD
    A["PTB-XL analytic cohort / 分析群體"] --> B["Native 500 Hz signals / 原生 500 Hz 訊號"]
    A --> C["Frozen 250 Hz signals / 已凍結的 250 Hz 訊號"]
    B --> D["Historical header decode / 歷史標頭換算（名目 mV）"]
    D --> E["8 measured leads / 8 個實測導程"]
    E --> F["Fixed projection to synthetic V7–V9 / 固定投影合成 V7–V9"]
    F --> G["Full-cache amplitude screen / 全快取振幅篩檢"]
    G --> H["38 reviewed and retained / 38 筆完成複核並保留"]
    C --> I["Fold 10 Candidate C images / 第 10 折 Candidate C 影像"]
    I --> J["Paired predictions and metrics / 成對預測與指標"]
```

| Task / 任務 | Input / 輸入 | Output and use / 輸出與用途 |
|---|---|---|
| Synthetic V7–V9 / 合成後壁導程 | 5,000 samples in 10 s. The WFDB header supplies gain and baseline for the native samples. / 每筆 10 秒、5,000 個取樣點，依 WFDB 檔頭的增益與基線換算。 | A fixed linear projection of I, II and V1–V6 generates three synthetic waveforms. / 將 I、II 及 V1–V6 共八個導程線性投影為三條合成波形。 |
| N11 held-out classification, N12 v9 / N11 保留集分類，由 N12 v9 執行 | 2,500 × 12 processed samples per ECG. The test fold comprised 2,158 ECGs from 1,877 patients. / 每筆前處理後為 2,500 × 12 個取樣值，測試折含 1,877 位病人的 2,158 筆心電圖。 | Two frozen checkpoints score matched color and grayscale images for the five diagnostic superclasses. / 以兩個已凍結的模型檢查點對相對應的彩色及灰階影像預測五大診斷類別。 |

## Projection illustration / 投影圖解

![Weights used by the historical N12 fixed projection / N12 歷史固定投影的係數](figures/n12-projection-coefficients.png)

The heatmap from the progress materials shows the 8 × 3 coefficient matrix used in the archived N12 export. Each synthetic lead is a weighted linear combination of the eight measured leads. Coefficient magnitudes describe the implemented projection. They do not establish clinical lead importance or measured waveform fidelity.  
此進度資料熱圖呈現 N12 封存匯出檔所使用的 8 × 3 係數矩陣。各合成導程為八個實測導程的加權線性組合。係數大小描述程式採用的投影，無法建立臨床導程重要性或與實測波形的一致性。

## Amplitude review / 振幅複核

![Final threshold counts and source-trace tags for the 38-record review / 最終 38 筆複核的門檻計數及來源波形標記](figures/n12-final-qc.png)

The final plot uses the frozen threshold counts and all 38 ledger entries. It supersedes the preliminary 32-annotation chart. The [aggregate data](../results/supervisor-review/n12_qc_aggregate.csv) and [CPU plotting script](../scripts/plot_n12_qc_aggregate.py) regenerate the plot. Use `N12_CJK_FONT` to specify a standalone Noto Sans CJK TC font when the installed Traditional Chinese font is not detected by Matplotlib.  
最終圖表採用凍結的門檻計數及全部 38 筆註記，取代先前 32 筆註記的初稿。[彙總資料](../results/supervisor-review/n12_qc_aggregate.csv)及 [CPU 繪圖程式](../scripts/plot_n12_qc_aggregate.py)可用於重製圖表。若 Matplotlib 未辨識已安裝的繁體中文字型，可用 `N12_CJK_FONT` 指定獨立的 Noto Sans CJK TC 字型檔。


Each screen used the largest absolute sample across the three derived leads over the full ten seconds. The 168 cache chunks contained 21,387 unique ECG IDs. All 38 flagged records matched the frozen split and were retained in the cache. Annotations were recorded in a separate ledger.  
每筆取三個衍生導程於完整十秒內的最大絕對振幅。快取共 168 個區塊，包含 21,387 個不重複的心電圖識別碼。38 筆標記記錄均成功對應至已凍結的資料切分，並全數保留於快取中。註記另存於複核表。

| Historical strict threshold (nominal mV) / 歷史嚴格大於門檻（名目 mV） | ECGs / 筆數 | Relation / 涵蓋關係 |
|---|---:|---|
| >20 mV | 38 | Descriptive review set / 描述性複核全集 |
| >50 mV | 7 | Included in the 38 / 包含於上述 38 筆 |
| >100 mV | 4 | Included in the 7 / 包含於上述 7 筆 |

The ledger records a source-only ChatGPT visual pass for 32 entries. Six earlier entries have no separate reviewer attribution. Tags can overlap within an ECG. At least one selected PTB-XL QC metadata field was populated for 29 of the 38 records. Those fields and the visual tags were recorded separately.  
複核表中有 32 筆記載為 ChatGPT 僅檢視來源導程圖的視覺複核，較早六筆未另列複核者。同一筆心電圖可有多個視覺標記。38 筆中有 29 筆在所選的 PTB-XL 品質欄位中至少有一欄有值。原始品質欄位與視覺標記各自記錄。

| Source-lead visual tag / 原始導程視覺標記 | Records out of 38 / 筆數（共 38 筆） |
|---|---:|
| Step or shift / 階躍或位移 | 20 |
| Baseline drift or offset / 基線漂移或偏移 | 17 |
| Brief transient / 短暫瞬變 | 17 |
| Repeated change / 重複變化 | 9 |
| No clear visual pattern / 未見明確型態 | 3 |

The checked source headers indicated a gain of 200 digital units/mV and a baseline of 0. The audit counted zero exact digital-rail hits. One record had 16 isolated samples within 0.5% of the positive rail, with a longest run of one. The cause of the excursions remains undetermined.  
所查來源檔頭的增益皆為每 mV 200 個數位單位，基線為 0。恰好等於數位量程極值的取樣點共 0 個。一筆記錄有 16 個孤立取樣點落在正量程上限的 0.5% 範圍內，最長連續長度為 1。這些振幅異常的成因仍待釐清。

The original N12 source plots showed the measured leads alone. Subsequent N13 synchronized plots examined weighted numerical contributions to the derived peaks; physiological causation remains unestablished. The six limb-lead identity examples assessed algebraic consistency. Assessing synthetic V7–V9 waveform fidelity requires simultaneous measured posterior leads as a reference. PTB-XL provides the standard 12 leads.  
原始 N12 來源圖只顯示實測的標準導程；後續 N13 同步圖檢查了衍生峰值的加權數值貢獻，但尚未建立生理因果關係。六筆肢體導程恆等式檢查所評估的是代數一致性。要評估合成 V7–V9 的波形忠實度，須以同步實測的後壁導程作為參考。PTB-XL 提供標準 12 導程。[Dataset description / 資料說明](https://physionet.org/content/ptb-xl/1.0.3/)

Source records for this summary are the archived N12 projection, cache-generation and evaluation cells, and the 21 November 2026 bilingual N11–N12 progress report.  
本摘要依據封存的 N12 投影、快取產生與分類評估程式，以及 2026 年 11 月 21 日的 N11–N12 雙語進度報告編寫。


## N13 follow-up (28 December 2026) / N13 後續稽核

[Full posterior reproducibility evidence / 完整後壁重現性證據](notebook13_validation.md#2-posterior-lead-numerical-reproducibility--後壁導程數值可重現性): 20,873/21,387 original exact waveform fingerprints; all 514 discrepancies passed the targeted numerical tolerance audit and reproduced the historical matrix-product hashes. Original bitwise differences remain documented. The 38 flagged records also passed archive parity. This does not validate physical amplitude, measured posterior waveform fidelity or posterior-MI diagnosis. N13H subsequently documented the sampled gain discrepancy; no corrected cache or full-cohort physical amplitude analysis has been performed.  
原始波形指紋完全一致 20,873/21,387；514 筆差異全數通過補充數值容許誤差稽核，並重現歷史矩陣乘法雜湊。保留原始位元差異紀錄；38 筆振幅標記紀錄亦通過快取一致性核對。此結果不驗證物理振幅、實測後壁波形準確性或後壁心肌梗塞診斷。N13H 後續記錄抽樣增益差異；未製作校正快取或進行全族群實體振幅分析。
