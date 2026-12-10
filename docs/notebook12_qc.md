# Notebook 12 | Posterior-lead QC and classifier evaluation / 後壁導程品管與分類器評估

Notebook 12 performed two experiments. Their shared analytic cohort contains 21,387 ECGs. The signal used for each experiment is shown below.  
第 12 號筆記本執行了兩項實驗，兩者的分析群體皆包含 21,387 筆心電圖。下圖列出各實驗使用的訊號。

```mermaid
flowchart TD
    A["PTB-XL analytic cohort / 分析群體"] --> B["Native 500 Hz signals / 原生 500 Hz 訊號"]
    A --> C["Frozen 250 Hz signals / 已凍結的 250 Hz 訊號"]
    B --> D["Header gain and baseline / 依檔頭增益及基線換算 mV"]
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

## Amplitude review / 振幅複核

Each screen used the largest absolute sample across the three derived leads over the full ten seconds. The 168 cache chunks contained 21,387 unique ECG IDs. All 38 flagged records matched the frozen split and were retained in the cache. Annotations were recorded in a separate ledger.  
每筆取三個衍生導程於完整十秒內的最大絕對振幅。快取共 168 個區塊，包含 21,387 個不重複的心電圖識別碼。38 筆標記記錄均成功對應至已凍結的資料切分，並全數保留於快取中。註記另存於複核表。

| Strict threshold / 嚴格大於門檻 | ECGs / 筆數 | Relation / 涵蓋關係 |
|---|---:|---|
| >20 mV | 38 | Descriptive review set / 描述性複核全集 |
| >50 mV | 7 | Included in the 38 / 包含於上述 38 筆 |
| >100 mV | 4 | Included in the 7 / 包含於上述 7 筆 |

Reviewers inspected source-lead plots. Tags can overlap within an ECG. At least one selected PTB-XL QC metadata field was populated for 29 of the 38 records. Those fields and the visual tags were recorded separately.  
複核使用原始導程圖，同一筆心電圖可有多個視覺標記。38 筆中有 29 筆在所選的 PTB-XL 品質欄位中至少有一欄有值。原始品質欄位與視覺標記各自記錄。

| Source-lead visual tag / 原始導程視覺標記 | Records out of 38 / 筆數（共 38 筆） |
|---|---:|
| Step or shift / 階躍或位移 | 20 |
| Baseline drift or offset / 基線漂移或偏移 | 17 |
| Brief transient / 短暫瞬變 | 17 |
| Repeated change / 重複變化 | 9 |
| No clear visual pattern / 未見明確型態 | 3 |

The checked source headers indicated a gain of 200 digital units/mV and a baseline of 0. The audit counted zero exact digital-rail hits. One record had 16 isolated samples within 0.5% of the positive rail, with a longest run of one. The cause of the excursions remains undetermined.  
所查來源檔頭的增益皆為每 mV 200 個數位單位，基線為 0。恰好等於數位量程極值的取樣點共 0 個。一筆記錄有 16 個孤立取樣點落在正量程上限的 0.5% 範圍內，最長連續長度為 1。這些振幅異常的成因仍待釐清。

Each source plot showed the measured leads alone, so correspondence to individual derived excursions remains unknown. The six limb-lead identity examples assessed algebraic consistency. Assessing synthetic V7–V9 waveform fidelity requires simultaneous measured posterior leads as a reference. PTB-XL provides the standard 12 leads.  
每張來源圖僅顯示實測的標準導程，因此個別異常與衍生波形的對應情形仍不明。六筆肢體導程恆等式檢查所評估的是代數一致性。要評估合成 V7–V9 的波形忠實度，須以同步實測的後壁導程作為參考。PTB-XL 提供標準 12 導程。[Dataset description / 資料說明](https://physionet.org/content/ptb-xl/1.0.3/)

Source records for this summary are the archived N12 projection, cache-generation and evaluation cells, and the 21 November 2026 bilingual N11–N12 progress report.  
本摘要依據封存的 N12 投影、快取產生與分類評估程式，以及 2026 年 11 月 21 日的 N11–N12 雙語進度報告編寫。
