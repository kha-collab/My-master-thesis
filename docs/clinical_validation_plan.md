# Clinical validation plan / 臨床驗證規劃

> **31 December 2026 — calibration QC:** Georgia inference remains HOLD until the frozen technical/scaling contract, clinical endpoint/comparator and statistical plan, and institutional authorization are satisfied. Measured-reference V7–V9 fidelity is still unestablished; no reviewer recruitment or label generation is authorized here. [Scope and dependency matrix](calibration_provenance_qc.md).  
> **2026 年 12 月 31 日 — 校準品管：** Georgia 推論仍暫緩，直至凍結技術／尺度規格、臨床終點／比較組、統計計畫及機構授權滿足。實測 V7–V9 忠實度尚未建立；本文件不授權招募或建立標籤。 [範圍與相依性矩陣](calibration_provenance_qc.md)。

[Project overview / 專案總覽](../README.md) · [Evidence synthesis / 證據整合](notebook15_evidence.md) · [Literature comparisons / 文獻比較](thesis_comparisons.md)

The current evidence covers internal ECG classification, an exploratory XAI pilot, and descriptive QC of synthetic posterior leads. The clinical research questions below require their own reference standards.  
目前證據涵蓋內部心電圖分類、探索性可解釋 AI 先導分析，以及合成後壁導程的描述性品管。下列臨床研究問題各須採用對應的參考標準。

## Match the reference to the task / 依研究任務選擇參考標準

```mermaid
flowchart TD
    Q["Define the research target / 確定研究目標"]
    Q --> G["ECG superclass transfer / 診斷大類的跨資料集評估"]
    Q --> P["Posterior ECG research / 後壁心電圖研究"]
    Q --> K["Serum potassium estimation / 血清鉀估測"]
    G --> GL["Reviewed target crosswalk and negative definition / 複核標籤對應與陰性定義"]
    P --> PW["Waveform agreement: simultaneous measured V7–V9 / 波形一致性：同步實測 V7–V9"]
    P --> PD["Posterior MI detection: adjudicated diagnosis / 後壁梗塞偵測：經審定的診斷"]
    K --> KL["Timed ECG–serum potassium pair / 具時間配對的心電圖與血清鉀檢驗"]
```

| Research question / 研究問題 | Reference or criterion / 參考標準或條件 | Current status / 目前狀態 |
|---|---|---|
| Georgia external ECG classification / Georgia 心電圖外部分類 | Target-compatible diagnosis coding, an explicit reference endpoint and comparator definition, and a reviewable crosswalk. Keep ambiguous codes uncertain. Confirm label rules before accessing predictions. / 採用符合目標定義的診斷代碼、明確參考終點與比較組定義，以及可供複核的對應表。模糊代碼保留為不確定，並在檢視預測前確定標籤規則。 | N13 assessed feasibility. The crosswalk remains provisional and external performance is unreported. A missing code can be called annotation-negative only if the dataset's labeling policy supports that interpretation. A clinical negative requires separate evidence. / N13 進行可行性評估，對應表仍為暫定，尚無外部效能結果。只有在資料集標註政策支持時，缺少代碼才可定義為註記陰性。臨床陰性須有獨立證據。 |
| Synthetic posterior waveform fidelity / 合成後壁波形忠實度 | Compare each synthetic V7–V9 trace with simultaneously measured V7–V9. Define waveform or ST-segment agreement and relevant units before evaluation. / 逐一比較合成 V7–V9 與同步實測 V7–V9，並於評估前定義波形或 ST 節段的一致性指標及單位。 | N12 completed descriptive screening and QC. The PTB-XL archive contains standard 12-lead recordings. Measured posterior-waveform fidelity remains unestablished. / N12 已完成描述性篩檢及品管。PTB-XL 封存資料為標準十二導程紀錄，尚未建立與實測後壁波形的一致性。 |
| Posterior MI recognition from standard leads / 以標準導程辨識後壁心肌梗塞 | A cohort with a prespecified clinical reference for posterior MI. If available, compare the same cases using standard 12 leads alone versus access to measured posterior leads. / 採用具預先定義之後壁心肌梗塞臨床參考標準的族群。若有合適資料，可在同一批個案比較僅用標準十二導程與可使用實測後壁導程的判讀。 | Research question only. Georgia evaluation of CD, STTC or HYP would address superclass classification. / 目前為研究問題。Georgia 的 CD、STTC 或 HYP 評估所回答的是診斷大類分類。 |
| ECG-based serum potassium estimation / 以心電圖估測血清鉀 | Laboratory serum potassium and a verified specimen collection time linked to the same patient's ECG. / 將同一病人的心電圖與血清鉀檢驗值及經核實的採檢時間連結。 | Separate feasibility module. Data access, usable pair counts and model performance are pending. / 為獨立可行性模組，待確認資料存取、可用配對數及模型效能。 |
| Clinical review of XAI images / 可解釋 AI 圖例的臨床複核 | Show the original ECG and overlay side by side. Record lead, time region, waveform feature, artifacts and uncertainty. Use a second review for disputed interpretations where feasible. / 將原始心電圖與疊圖並列，記錄導程、時間區域、波形特徵、偽影及不確定性。可行時由第二位審閱者複核有爭議的判讀。 | N14 completed the initial display review. The carried-forward region notes still need confirmation against the regenerated v4 image, and clinical morphology adjudication is pending. / N14 已完成初步顯示複核。沿用的區域註記仍須與第 4 版重繪圖核對，臨床波形形態也待審閱。 |

## Proposed potassium pairing rule / 擬議血清鉀配對規則

The clinical discussion suggested a maximum absolute ECG–blood draw gap of **60 minutes** and exclusion of **documented hemolysis**. This is a proposed study rule. Before freezing it, verify specimen type, timestamp semantics, treatment records and retained sample counts in the intended dataset.  
臨床討論建議心電圖與採血的絕對時間差最多 **60 分鐘**，並排除**有溶血紀錄**的檢體。此為擬議研究規則。定案前須於預定資料集中核實檢體類別、時間欄位意義、治療紀錄及可保留的配對筆數。

| Pairing element / 配對項目 | Proposed handling / 擬議處理方式 |
|---|---|
| Patient and time / 病人與時間 | Link by patient and use ECG acquisition and specimen collection times. Record which event came first. Check available timestamps against dataset documentation. / 依病人連結，使用心電圖記錄時間與檢體採集時間，記錄先後順序，並依資料集文件查核可用時間欄位。 |
| Specimen and hemolysis / 檢體與溶血 | Confirm which measurements represent serum. Exclude documented hemolysis and keep missing hemolysis information as unknown. / 確認哪些檢驗值來自血清。排除有溶血紀錄的檢體，將無溶血資訊者標為未知。 |
| Treatment during the pairing interval / 配對時間窗內的治療 | For the proposed primary feasibility count, flag and exclude pairs with documented intervening potassium-altering treatment. A separate treatment analysis would require a qualifying ECG–serum potassium pair on each side of the treatment and explicit treatment documentation. / 擬議主要可行性統計應標記並排除兩次量測間有影響血鉀治療紀錄的配對。若另進行治療分析，治療前後各須有一組符合條件的心電圖與血清鉀配對，並明確記錄治療。 |
| Data governance / 資料治理 | Confirm data access and any applicable institutional determination before restricted-data work or prospective recruitment. The written governance decision and the dataset's access agreement determine the applicable conditions. / 開始處理受限制資料或前瞻性招募前，須確認資料存取及適用的校院審查決定。適用條件以正式書面決定與資料集存取協議為準。 |

### Related sources / 相關來源

- [PTB-XL v1.0.3 dataset documentation / 資料集文件](https://physionet.org/content/ptb-xl/1.0.3/) · [N12 posterior-lead QC / 後壁導程品管](notebook12_qc.md) · [N14 XAI pilot / 可解釋 AI 先導分析](notebook14_xai.md)
- [Setoguchi et al. paired measured and synthesized posterior leads / 成對實測與合成後壁導程](https://doi.org/10.1016/j.jelectrocard.2026.154419)
- [von Bachmann et al. ECG–electrolyte pairing and evaluation / 心電圖與電解質配對及評估](https://doi.org/10.1038/s41598-024-65223-w) · [MIMIC-IV-ECG data and access information / 資料與存取說明](https://physionet.org/content/mimic-iv-ecg/1.0/)


## 2026-12-28 N13 update / N13 進度更新

[Notebook 13 validation evidence and figures / 驗證證據與圖表](notebook13_validation.md) documents complete Georgia official-header reconciliation and technical QC, but no Georgia model performance. The clinical crosswalk and comparator endpoint remain pending review. Posterior numerical reproducibility is supported by exact fingerprints and supplemental tolerance checks, not measured V7–V9 accuracy or posterior-MI detection. Physical calibration provenance is a separate open question.  
該報告記錄 Georgia 官方標頭核對及技術品質稽核完成，但尚無外部模型效能。臨床對應表及比較組終點仍待審查。後壁數值可重現性獲精確雜湊與補充容許誤差核對支持，但不代表實測 V7–V9 準確性或後壁心肌梗塞診斷能力；物理校正來源仍須獨立確認。
