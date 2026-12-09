# Candidate C — model-development card / Candidate C — 模型開發卡

Updated: 2026-12-10  
更新：2026 年 12 月 10 日

Evidence status: author-reported records; original executable source is not yet published here.  
證據狀態：依作者已記錄資料整理；原始可執行程式碼尚未在此公開。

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

Color input is a 384 × 512 RGB render.  
彩色輸入為 384 × 512 RGB 渲染影像。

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

Exact library versions and renderer source remain release requirements.  
精確的套件版本與 renderer 原始碼仍是正式發布前的必要項目。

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

## Limitations / 限制

- Single recorded training seed per arm.  
  每組僅有一個已記錄的 training seed。
- Internal PTB-XL evaluation only; external generalization is not established.  
  目前僅有 PTB-XL 內部評估；尚未建立外部泛化證據。
- Original training-cache manifest was not recovered exactly.  
  原始 training-cache manifest 尚未完全找回。
- No executable source or weights are currently released in this repository.  
  目前本儲存庫尚未公開可執行原始碼或權重。
- Explanations and clinical plausibility remain to be investigated.  
  模型解釋與臨床合理性仍待研究。
- Repeated patient records require appropriate clustered uncertainty estimation.  
  重複病人記錄需要適當的 cluster-based 不確定性估計。

## Planned analysis / 規劃分析

Verify validation-prediction parity before interpretation.  
進行解釋前，先驗證 validation prediction 是否與已儲存結果一致。

Run a bounded XAI pilot on the same records in both arms.  
在兩組相同記錄上進行有限範圍的 XAI pilot。

Define target score, perturbation baseline and evaluation rules before scaling up.  
擴大分析前，先定義 target score、perturbation baseline 與評估規則。

Include randomization and matched perturbation controls.  
加入 randomization 與 matched perturbation controls。

Do not select methods using fold-10 results.  
不得使用 fold-10 結果來挑選方法。
