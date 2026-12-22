# Technicians and research staff / 技術與研究人員

The chapters follow a standard 12-lead measurement from cardiac sources to the acquisition device, file representation, frozen processing, model inputs, evaluation and clinical validation. Signal examples are illustrative unless a figure caption identifies project results. Each chapter gives definitions, worked examples or checks, and page-level references. [1–4]  
各章沿著標準 12 導程量測的流程，從心臟電源、擷取設備、資料檔案表示、凍結處理一路談到模型輸入、效能評估及臨床驗證。除非圖說指明專案結果，波形範例均為教學示意。每章提供定義、算例或檢核，以及該頁參考資料。[1–4]

| Chapter / 章節 | Main topics / 重點 |
|---|---|
| [1. Electrophysiology and lead geometry / 電生理與導程幾何](01-electrophysiology-and-leads.md) | Activation, repolarization, volume conductor, limb-lead equations and placement. / 活化、復極、容積導體、肢體導程公式及電極位置。 |
| [2. Electrodes and acquisition / 電極與訊號擷取](02-electrodes-and-acquisition.md) | Contact impedance, common mode, amplification, ADC, electrical safety and QC. / 接觸阻抗、共模、放大、類比數位轉換、電氣安全與品管。 |
| [3. Digital signal processing / 數位訊號處理](03-digital-signal-processing.md) | Sampling, filtering, aliasing, morphology and the frozen pipeline. / 取樣、濾波、混疊、波形形態與凍結流程。 |
| [4. PTB-XL data, labels and file contracts / 資料、標籤與檔案規格](04-ptb-xl-data-and-labels.md) | WFDB and metadata, target mapping, patient separation, chunked data and leakage. / WFDB 與中繼資料、標籤映射、病人切分、分塊資料及資料洩漏。 |
| [5. Models, tensors and color / 模型、張量與色彩](05-models-and-representations.md) | 1D residual CNN, spatial tensor, Xception, image controls and implementation checks. / 一維殘差 CNN、空間張量、Xception、影像對照及實作檢核。 |
| [6. Evaluation and statistics / 評估與統計](06-evaluation-and-statistics.md) | AUROC, AP, probability losses, calibration, patient bootstrap and matching. / AUROC、AP、機率損失、校準、病人重抽樣與配對。 |
| [7. Thesis results and comparators / 論文結果與文獻比較](07-thesis-results-and-literature.md) | Full-cohort results, exploratory analyses, reproducibility and comparability. / 完整分析群體結果、探索性分析、可重現性及可比性。 |
| [8. Explainable AI / 可解釋人工智慧](08-explainable-ai.md) | Grad-CAM, matched masking, chroma perturbation and clinical plausibility. / Grad-CAM、配對遮罩、色度擾動與臨床合理性。 |
| [9. Posterior-lead reconstruction / 後壁導程重建](09-posterior-lead-reconstruction.md) | Standard vs posterior geometry, projection, paired measurement and assessment. / 標準與後壁導程幾何、投影、配對量測及評估。 |
| [10. ECG and potassium / 心電圖與血鉀](10-ecg-and-potassium.md) | Electrophysiology, ECG–lab pairing, cohort design and regression. / 電生理、ECG 與檢驗配對、研究群體設計及迴歸。 |
| [11. Validation and reproducibility / 驗證與可重現性](11-validation-and-reproducibility.md) | External transport, record linkage, review, artifact provenance and release. / 外部移轉、資料連結、審查、產物來源追溯與發布。 |
| [12. Literature reading guide / 文獻導讀](12-literature-reading-guide.md) | All 50 thesis-screening entries with DOI links and interpretation notes. / 論文篩讀的 50 筆文獻、DOI 連結及判讀提示。 |
| [13. Clinical reading and test selection / 臨床判讀與檢查選擇](13-clinical-reading.md) | Rate, rhythm, intervals, lead patterns and reference tests for clinical findings. / 心率、節律、間期、導程型態，以及各項臨床發現的參考檢查。 |

[Knowledge section / 知識專區](../README.md) · [General population / 一般讀者](../general-population/README.md)

## References / 參考資料

1. Kligfield et al. ECG technology standardization. / 心電圖技術標準化。[DOI 10.1161/CIRCULATIONAHA.106.180200](https://doi.org/10.1161/CIRCULATIONAHA.106.180200)
2. Wagner et al. PTB-XL v1.0.3. / 專案使用的 PTB-XL 版本。[DOI 10.13026/kfzx-aw45](https://doi.org/10.13026/kfzx-aw45)
3. Collins et al. TRIPOD+AI reporting guidance. / 臨床預測模型研究報告指引。[DOI 10.1136/bmj-2023-078378](https://doi.org/10.1136/bmj-2023-078378)
4. Thesis methodology and verification record. / 論文方法與查核紀錄。[Project preprocessing / 專案前處理](../../preprocessing.md) · [Notebook 15 evidence / N15 證據整合](../../notebook15_evidence.md)
