# Candidate C — model-development card / Candidate C — 模型開發卡

> **Micro-QC 03:** Partial-to-completed cache-manifest continuity was confirmed for 144 recorded entries, and the October protocol was verified directly from GitHub; exact training cache identity and later protocol reconciliation remain unresolved. [Evidence and limitations](micro_qc_20261231.md).  
> **Micro-QC 03：** 核對部分至完整快取清單之 144 筆紀錄連續性，並直接驗證 GitHub 內 10 月流程；確切訓練快取身分及後續流程調和仍未解。[證據與限制](micro_qc_20261231.md)。

> **31 December 2026 — calibration QC:** Frozen results remain reportable with historical cache and physical input provenance qualifications. The per-lead adaptive renderer does not prove exact historical gain invariance. [Scope and dependency matrix](calibration_provenance_qc.md).  
> **2026 年 12 月 31 日 — 校準品管：** 凍結結果仍可在歷史快取及實體輸入來源限制下報告；逐導程自適應繪圖非確切歷史增益不變性證明。 [範圍與相依性矩陣](calibration_provenance_qc.md)。

Updated: 2026-12-10  
更新：2026 年 12 月 10 日

The locked protocol, training-summary fields, evaluation renderer, scoring code and displayed aggregate results accompany this card. [Evidence and commands / 證據與指令](candidate_c_qc.md)  
本卡附有鎖定流程、訓練摘要欄位、評估繪圖程式、計分程式與歷史輸出的彙總結果。

## Intended research task / 預定研究任務

Five-superclass multilabel classification of PTB-XL ECG representations.  
針對 PTB-XL ECG 表示進行五大 superclass 的多標籤分類。

Targets: NORM, MI, STTC, CD, HYP.  
目標：NORM、MI、STTC、CD、HYP。

HYP denotes hypertrophy/enlargement, not hyperkalemia.  
HYP 代表心肌肥厚／心臟擴大，不是高血鉀。

This model has not been validated for clinical decisions, posterior-lead reconstruction or potassium estimation.  
此模型尚未被驗證可用於臨床決策、後壁導程重建或血鉀估測。

## Paired arms / 成對實驗組

Both arms use timm legacy_xception and seed 42 with a recorded shared initialization.  
兩組皆使用 timm legacy_xception 與 seed 42，並使用已記錄的共同初始化。

Each 384 × 512 RGB image has twelve rows in fixed lead order. Each row spans ten seconds and its color identifies the lead. The renderer finds the 1st and 99th percentiles per ECG and lead, pads both limits by 10% of their difference, then clips to the padded range. This reduces comparability of absolute amplitude across leads.  
每張 384 × 512 的 RGB 影像依固定導程順序排列為十二列，每列涵蓋十秒，顏色用以識別導程。程式針對每筆心電圖的各導程取第 1 與第 99 百分位數，向上下各擴張兩者差值的 10%，再將超出範圍的值截限。此作法降低跨導程絕對振幅的可比性。

The luminance control is derived from the same color render using PIL convert("L"), then replicated across three channels.  
亮度灰階對照由相同彩色渲染影像使用 PIL convert("L") 轉換，再複製為三個通道。

Recorded normalization is `x / 127.5 - 1.0`.  
已記錄的正規化為 `x / 127.5 - 1.0`。

Adam; learning rate 0.0001; weight decay 0; batch size 8.  
使用 Adam；learning rate 0.0001；weight decay 0；batch size 8。

Full fine-tuning; BCEWithLogitsLoss; maximum 30 epochs.  
完整 fine-tuning；BCEWithLogitsLoss；最多 30 epochs。

Best checkpoint is selected by validation BCE; early-stopping patience is 7.  
最佳 checkpoint 依 validation BCE 選擇；early-stopping patience 為 7。

CUDA FP16 autocast and gradient scaling were recorded.  
已記錄使用 CUDA FP16 autocast 與 gradient scaling。

The best validation BCE occurred at epoch 3 of 10 for each arm. Macro AUROC was the primary endpoint specified before training.  
兩組皆訓練 10 輪，驗證 BCE 均於第 3 輪最低。宏平均 AUROC 是訓練開始前指定的主要評估指標。

## Cohort / Cohort

Training: 17,083 ECGs.  
訓練集：17,083 筆 ECG。

Validation: 2,146 ECGs.  
驗證集：2,146 筆 ECG。

Test: 2,158 ECGs from 1,877 patients.  
測試集：2,158 筆 ECG，來自 1,877 位病人。

See the preprocessing record and repository overview for the distinction between the source, preprocessing-ready and task-specific analytic cohorts.  
原始 cohort、前處理後可用 cohort 與任務專屬分析 cohort 的差異，請參閱前處理紀錄與儲存庫總覽。

## Main reported result / 主要已記錄結果

Gray minus color macro AUROC difference: +0.0002.  
灰階減彩色的 macro AUROC 差異：+0.0002。

Reported 95% interval: [-0.0031, +0.0035], with 2,000 valid paired patient-bootstrap draws reported.  
已記錄 95% 區間為 [-0.0031, +0.0035]，並記錄 2,000 次有效的成對 patient-bootstrap 抽樣。

No clear overall color advantage was detected.  
尚未觀察到明確的整體彩色優勢。

Equivalence was not established.  
也尚未證明兩者等效。

Because the grayscale control retains row position and lead-dependent luminance, the contrast estimates the incremental value of hue for these two seed-42 classifiers on PTB-XL.  
灰階對照保留列位置與各導程的對應亮度，因此這項比較估計的是色相對這兩個 seed 42 分類器在 PTB-XL 上的額外價值。

## Limitations / 限制

- Single recorded training seed per arm.  
  每組僅有一個已記錄的 training seed。
- Internal PTB-XL evaluation only; external generalization is not established.  
  目前僅有 PTB-XL 內部評估；尚未建立外部泛化證據。
- Original training-cache manifest was not recovered exactly.  
  原始 training-cache manifest 尚未完全找回。
- Public execution covers image rendering, scoring and figure generation. Checkpoints and training dependencies are held in the research archive or await reconciliation.  
  公開工具可執行影像繪製、計分與圖表產生。模型權重與訓練環境資料由研究端保存或仍待核實。
- Explanations and clinical plausibility remain to be investigated.  
  模型解釋與臨床合理性仍待研究。
- Repeated patient records require appropriate clustered uncertainty estimation.  
  重複病人記錄需要適當的 cluster-based 不確定性估計。

## Planned analysis / 規劃分析

Compare regenerated fold-9 probabilities with the archived files before interpreting explanations. [Validation comparison command / 驗證機率比對指令](candidate_c_qc.md)  
解讀模型解釋前，先核對第 9 折重算機率與封存機率。

Run a bounded XAI pilot on the same records in both arms.  
在兩組相同記錄上進行有限範圍的 XAI pilot。

Define target score, perturbation baseline and evaluation rules before scaling up.  
擴大分析前，先定義 target score、perturbation baseline 與評估規則。

Include randomization and matched perturbation controls.  
加入 randomization 與 matched perturbation controls。

Do not select methods using fold-10 results.  
不得使用 fold-10 結果來挑選方法。
