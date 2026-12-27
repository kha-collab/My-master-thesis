# 4. PTB-XL data, labels and file contracts / PTB-XL 資料、標籤與檔案規格

[Chapter 3 / 第三章](03-digital-signal-processing.md) · [Technical contents / 技術目錄](README.md) · [Chapter 5 / 第五章](05-models-and-representations.md)

## Dataset release and metadata / 資料集版本與中繼資料

PTB-XL collects short, standard 12-lead clinical ECGs with diagnostic statements and metadata. The original publication reported 21,837 ECGs from 18,885 patients. The v1.0.3 PhysioNet release has 21,799 ECGs from 18,869 patients. Version the data, label dictionary and file manifests together. The metadata describe data recorded from 1989 to 1996. The historical setting, devices, population and annotation workflow belong in any discussion of transportability. [1–2]  
PTB-XL 收錄短時間的臨床標準 12 導程心電圖，以及診斷敘述與中繼資料。初版論文報告 18,885 位病人的 21,837 筆心電圖。PhysioNet 第 1.0.3 版包含 18,869 位病人的 21,799 筆心電圖。資料、標籤字典及檔案清單須一起納入版本控管。中繼資料反映 1989 至 1996 年的紀錄；討論可移轉性時，應考量歷史場域、儀器、病人群體及標註流程。[1–2]

| Field or file / 欄位或檔案 | Meaning and check / 意義與檢核 |
|---|---|
| `ecg_id`, `patient_id` | Recording key and patient grouping key. A patient may contribute multiple records. / 分別為記錄鍵與病人群組鍵；一位病人可能有多筆資料。 |
| `filename_hr`, `filename_lr` | WFDB paths for the 500 Hz and 100 Hz representations. The thesis's 250 Hz representation was rebuilt from the 500 Hz files. / 分別指向 500 Hz 與 100 Hz 的 WFDB 表示；論文使用的 250 Hz 訊號從 500 Hz 檔案重建。 |
| `scp_codes`, `scp_statements.csv` | Statement-to-likelihood dictionary in each record, and the vocabulary used to map diagnostic statements to classes. / 每筆記錄內的「代碼對可能性」字典，以及用於映射診斷類別的術語表。 |
| `strat_fold` | Patient-respecting fold assignment supplied by PTB-XL. The project freezes the eligible rows for its task. / PTB-XL 提供依病人保持分組的折次；專案凍結符合自身任務的資料列。 |
| `age`, `sex`, quality annotations, recording time | Metadata support stratified analysis and QC. Age code 300 denotes a deidentified age of at least 90 years. Capture rule, missingness, and meaning matter. / 可用於分層與品管；年齡代碼 300 代表經去識別化且至少 90 歲，須留意取得規則、缺失與編碼含義。 |

Table sources / 表格來源 [1–3].

## Decode in the correct units / 以正確單位解碼

A WFDB record combines a text header with a digital signal file. A signal line can specify storage format, ADC gain, baseline, units and name. From a digital sample $d$, baseline $b$ and gain $g$ in digital units per mV, the physical output is $(d-b)/g$ mV. A physical-output read through a WFDB API already applies its conversion. For a digital read, check the actual format, missing value codes, per-channel gain and unit before applying the calculation. [2,4]  
WFDB 記錄由文字檔頭與數位訊號檔組成。訊號列可指定儲存格式、ADC 增益、基線、單位及名稱。若樣本值為 $d$、基線為 $b$、增益為每毫伏 $g$ 個數位單位，則物理值為 $(d-b)/g$ mV。若 WFDB API 已回傳物理值，其換算已執行。若讀取數位值，計算前須核對實際格式、缺值代碼、各通道增益與單位。[2,4]

**Worked example / 算例.** A value of 230 digital units, baseline 30 and gain 200 digital units/mV yields 1.00 mV. Applying the same gain to that physical 1.00 mV a second time would yield a scale error. Validate one sample against the header and one lead-to-lead time alignment before bulk processing. [4]  
若數位值為 230、基線為 30、增益為每毫伏 200 個數位單位，換算結果為 1.00 mV。再次對這個已換算的 1.00 mV 除以增益會使尺度錯誤。批次處理前，可抽一點對照檔頭，並檢查至少一組導程間時間對齊。[4]

## From diagnostic statements to a five-element vector / 從診斷敘述到五維標籤向量

The thesis maps diagnostic SCP statements into NORM, MI, STTC, CD and HYP. It uses presence of an eligible code and includes mapped codes whose source likelihood is zero, meaning unknown likelihood. Historical overlaps with NORM are preserved. Eligibility requires at least one mapped target. A record with MI and CD annotations alone has target vector `[0, 1, 0, 1, 0]` in the frozen order. HYP refers to hypertrophy or enlargement statements. Potassium estimation uses a separate laboratory target. [1–3,5]  
論文將 SCP 診斷敘述映射到 NORM、MI、STTC、CD、HYP。只要符合條件的代碼出現即納入，來源可能性為 0（未知）的映射代碼亦包括在內。歷史資料中與 NORM 重疊的標籤會保留。至少存在一個可映射目標才能納入分析。如果僅有 MI 及 CD 標註，依凍結的順序其向量為 `[0, 1, 0, 1, 0]`。HYP 代表肥厚或擴大相關敘述；血鉀估測另有以實驗室檢驗定義的目標值。[1–3,5]

```mermaid
flowchart TD
    S["Released ECGs 21,799 / 公開 ECG 21,799 筆"] --> P["Preprocessing-ready 21,798 / 前處理可用 21,798 筆"]
    P --> M["Five-target cohort 21,387 / 五標籤分析共 21,387 筆"]
    M --> T["Train folds 1–8: 17,083 / 訓練 17,083 筆"]
    M --> V["Validation fold 9: 2,146 / 驗證 2,146 筆"]
    M --> H["Test fold 10: 2,158 / 測試 2,158 筆"]
```

*Figure 1. Documented cohort stages and the frozen supervised split. The archive reconciliation verified one signal-QC exclusion, 411 records without a mapped diagnostic superclass, and the resulting analytic cohort and target labels against the frozen split. [3,5]*  
*圖 1。已記錄的分析群體階段及凍結的監督式切分。封存核對確認一筆訊號品管排除、411 筆無可映射診斷大類，並驗證所得分析群體與目標標籤皆符合凍結切分。[3,5]*

The earlier dataset exploration shows the frequency of all five diagnostic groups and the number of repeat recordings per patient. [Notebook dataset figures / 筆記本資料集圖表](../../notebook_figures.md#dataset-and-splits--資料集與切分)  
早期資料探索圖顯示五個診斷大類的頻數，以及每位病人的重複記錄數。[筆記本資料集圖表](../../notebook_figures.md#dataset-and-splits--資料集與切分)

A zero in the frozen label vector reflects the annotation mapping. In external datasets, an absent code may mean an unassessed finding. Agree on explicit positive, negative and unknown states for each task before scoring. This distinction especially matters when external ECGs are selected from a registry with different annotation practices. [1,5–6]  
凍結標籤向量中的 0 代表依既定規則映射後未標為陽性。外部資料缺少某個代碼，有可能是未評估該項發現。計分前應先訂定各任務的陽性、陰性與未知狀態。外部心電圖來自採不同標註方式的登記資料庫時，這項區分尤其重要。[1,5–6]

## Information engineering for repeatable analysis / 支援可重複分析的資訊工程

Keep a stable join key and an explicit waveform pointer such as chunk file plus row offset. Write arrays and manifests with shape, units, timestamp convention, lead order and label order. Check row uniqueness, waveform-to-label alignment, forbidden overlap across splits and source or derived duplicates. Fit data-dependent preprocessing, class weights and feature selection on development data assigned for that step. Validation can select checkpoints or thresholds, and the frozen test split can then estimate the selected pipeline's performance. [2–3,5–6]  
應保留穩定的連接鍵，並明記波形位置，例如分塊檔名與列偏移量。陣列及清單需標示形狀、單位、時間規則、導程順序及標籤順序。檢查資料列唯一性、波形與標籤對齊、切分間不得重疊的項目，以及來源或衍生的重複資料。資料驅動的前處理、類別權重及特徵選擇應以各步驟指定的開發資料擬合；可用驗證集選擇模型檢查點或閾值，再用凍結測試集估計已選流程的表現。[2–3,5–6]

A single float32 array of shape 2,500 × 12 contains 120,000 bytes of sample payload. Across 21,799 processed inputs that is approximately 2.44 GiB before file headers, compression and metadata. Chunked NPZ files allow blockwise reads. Compressed members can require decompression into memory, so measure worker count and I/O throughput using the actual archive and loader. An independent 100 Hz source file or rerendered cache needs its own identity and morphology or inference parity checks before substitution. [2–3,5]  
單筆 2,500 × 12 的 float32 陣列有 120,000 位元組樣本資料。21,799 筆處理輸入於計入檔頭、壓縮與中繼資料前約為 2.44 GiB。分塊 NPZ 可逐區塊讀取。壓縮成員可能需解壓縮至記憶體，因此應以實際封存檔與讀取器量測工作程序數及 I/O 吞吐量。使用另一套獨立提供的 100 Hz 來源檔或重新渲染的快取替換現有成品前，需另建識別紀錄並檢查波形或推論一致性。[2–3,5]

## References / 參考資料

1. Wagner et al. PTB-XL original data descriptor. / PTB-XL 原始資料說明論文。[DOI 10.1038/s41597-020-0495-6](https://doi.org/10.1038/s41597-020-0495-6)
2. Wagner et al. PhysioNet PTB-XL v1.0.3 and release metadata. / PhysioNet PTB-XL 1.0.3 及版本中繼資料。[DOI 10.13026/kfzx-aw45](https://doi.org/10.13026/kfzx-aw45)
3. Thesis task and its frozen preprocessing record. / 論文任務與凍結前處理紀錄。[Target definition / 標籤定義](../../../README.md#prediction-task--預測任務) · [Preprocessing / 前處理](../../preprocessing.md)
4. PhysioNet. WFDB format and units. / WFDB 格式及物理單位。[Header specification / 檔頭規格](https://physionet.org/physiotools/wag/header-5.htm) · [Physical conversion / 物理量換算](https://physionet.org/physiotools/wpg/strtim.htm)
5. Project evidence and data provenance. / 專案證據與資料來源追溯。[Notebook 15 / 第 15 號筆記本](../../notebook15_evidence.md) · [Data policy / 資料政策](../../data_provenance.md)
6. Collins et al. TRIPOD+AI prediction-model reporting. / TRIPOD+AI 預測模型研究報告指引。[DOI 10.1136/bmj-2023-078378](https://doi.org/10.1136/bmj-2023-078378)
