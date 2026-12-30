# Public data and provenance policy / 公開資料與來源追溯政策

> **31 December 2026 — calibration QC:** Physical calibration, exact historical file identity and prediction reproducibility are separate. The N13H sampled discrepancy does not prove the original training arrays or all downstream experiments share that gain error. [Scope and dependency matrix](calibration_provenance_qc.md).  
> **2026 年 12 月 31 日 — 校準品管：** 實體校準、歷史檔案確切身分與預測重現為不同議題。N13H 抽樣差異非原始訓練陣列及全部下游實驗皆有該增益錯誤之證明。 [範圍與相依性矩陣](calibration_provenance_qc.md)。

**Updated: 10 December 2026**  
**更新：2026 年 12 月 10 日**

This repository is intended to make the thesis workflow understandable and auditable without redistributing data that should remain at its authoritative source or inside an approved secure environment.  
本儲存庫的目的，是讓論文工作流程可理解、可稽核，同時避免重新散布應保留於權威來源或核准安全環境內的資料。

## What may be published here / 可在此公開的內容

- Reviewed source code and notebooks whose inputs can be obtained lawfully by readers.  
  已審閱且讀者可合法取得輸入資料的程式碼與 notebooks。
- Configuration files and environment specifications that have been tested.  
  已測試的設定檔與環境規格。
- Compact cohort/split manifests when they contain no prohibited information.  
  不含禁止資訊的精簡 cohort／split manifests。
- File inventories, sizes and SHA-256 checksums.  
  檔案清單、大小與 SHA-256 雜湊。
- Evaluation scripts and permitted aggregate outputs.  
  評估程式與允許公開的彙總輸出。
- Documentation describing how to obtain public datasets from their authoritative source.  
  說明如何由權威來源取得公開資料集的文件。

## What should not be uploaded / 不應上傳的內容

- Credentialed or restricted datasets whose agreements prohibit redistribution.  
  存取協議禁止重新散布的 credentialed 或 restricted datasets。
- Institutional clinical data unless the governing IRB/DUA explicitly permits public release.  
  除非主管 IRB／DUA 明確允許，否則不得公開機構臨床資料。
- Direct patient identifiers or potentially identifying free text.  
  直接病人識別資訊或可能可識別個人的自由文字。
- Secrets, API keys, passwords, access tokens or account credentials.  
  密鑰、API keys、密碼、access tokens 或帳號憑證。
- Unreviewed caches whose relationship to the historical experiment is uncertain.  
  與歷史實驗關係尚未確認的未審閱快取。
- Large public source datasets when a stable authoritative download already exists, unless redistribution is both permitted and scientifically justified.  
  若已有穩定權威下載來源，原則上不重新上傳大型公開原始資料；除非授權允許且有明確科學理由。

## Derived artifacts / 衍生產物

A derived artifact should have a stable identity rather than silently replacing historical files.  
衍生產物應具有穩定身分，不應無聲地取代歷史檔案。

Whenever practical, record:  
在可行範圍內，應記錄：

```text
artifact_id
source_dataset
source_version
record_count
patient_count
code/notebook version
configuration
creation time
file size
SHA-256
relationship to historical run
```

A rebuilt cache is a new artifact unless byte-level identity with the historical cache has been verified.  
除非已驗證與歷史快取在 byte level 完全相同，否則重建快取應視為新的 artifact。

## Cohort terminology / Cohort 用語

Use distinct terms for distinct processing stages.  
不同處理階段應使用不同名稱。

- **Source cohort / 原始 cohort:** records distributed by the source dataset.  
  **原始 cohort：** 來源資料集提供的記錄。
- **Preprocessing-ready cohort / 前處理後可用 cohort:** records remaining after signal-level exclusion rules.  
  **前處理後可用 cohort：** 套用訊號層級排除規則後剩餘的記錄。
- **Analytic modelling cohort / 模型分析 cohort:** records eligible for a specific supervised task after task-specific label/eligibility rules.  
  **模型分析 cohort：** 經任務專屬標籤／資格規則後，可進入特定監督式任務的記錄。
- **Evaluation cohort / 評估 cohort:** the frozen subset used for a particular internal or external evaluation.  
  **評估 cohort：** 特定內部或外部評估所使用的凍結子集。

For the current PTB-XL five-superclass task: 21,799 source ECGs → 21,798 preprocessing-ready ECGs → 21,387 analytic modelling ECGs.  
目前 PTB-XL 五大 superclass 任務為：21,799 筆原始 ECG → 21,798 筆前處理後可用 ECG → 21,387 筆模型分析 ECG。

## External and clinical datasets / 外部與臨床資料集

External validation data should remain separate from model-development data.  
外部驗證資料應與模型開發資料分開。

If a dataset can only be used inside an approved secure environment, move code to the data rather than moving restricted data into an unapproved public or third-party environment.  
如果資料集只能在核准安全環境內使用，應把程式碼帶到資料所在環境，而不是把受限制資料搬到未核准的公開或第三方環境。

Posterior-lead reconstruction requires paired measured posterior leads for true waveform validation.  
後壁導程重建若要進行真正的波形驗證，需要成對的實測後壁導程。

Potassium modelling requires a documented ECG–laboratory pairing rule, specimen definition, timing window and patient-separated evaluation.  
血鉀模型需要明確記錄 ECG–實驗室配對規則、檢體定義、時間窗與病人層級分離評估。

## Scientific boundary / 科學界線

Artifact integrity, preprocessing validity, internal model performance, external generalization, waveform-reconstruction fidelity, calibration and clinical validity are different claims.  
Artifact 完整性、前處理有效性、內部模型效能、外部泛化、波形重建忠實度、校準與臨床有效性是不同層級的主張。

Evidence for one does not automatically establish the others.  
其中一項成立，不能自動證明其他項目也成立。
