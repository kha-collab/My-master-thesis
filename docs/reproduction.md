# Reproduction guide — evidence-first release plan / 重現指南 — 證據優先發布計畫

> **Micro-QC 07:** Six local and mounted OneDrive packages and three consolidation files passed reported checksum checks. A [read-only local checksum verifier](../scripts/verify_qc_checksums.py) is available; remote restore and travel-device offline access remain untested. [Closeout and remaining boundaries](micro_qc_20261231.md).  
> **Micro-QC 07：** 回報六組本機及掛載 OneDrive 工作包及三個整合檔校驗通過。提供[本機唯讀校驗工具](../scripts/verify_qc_checksums.py)；遠端還原及旅行裝置離線存取仍未測試。[結案與剩餘界線](micro_qc_20261231.md)。

> **31 December 2026 — calibration QC:** The historical N06 training-array hash was not recorded; the exact N08 chunks and Candidate C training-image manifest remain unresolved. A rebuilt artifact cannot retroactively certify historical identity. [Scope and dependency matrix](calibration_provenance_qc.md).  
> **2026 年 12 月 31 日 — 校準品管：** 歷史 N06 訓練陣列未記錄雜湊；N08 原分塊與 Candidate C 訓練影像清單未明。重建產物不能回溯證明歷史身分。 [範圍與相依性矩陣](calibration_provenance_qc.md)。

Updated: 2026-12-10  
更新：2026 年 12 月 10 日

The Candidate C CPU examples run from a clean checkout. The guide covers the archived-prediction scoring command and the requirements for reproducing complete model inference and training. [Candidate C quick start / 快速入門](candidate_c_qc.md)  
從乾淨的儲存庫即可執行 Candidate C 的 CPU 範例。本指南說明封存預測的重算方式，以及重現完整模型推論與訓練所需的檔案。

Registry entries come from author-supplied records, not from a fresh artifact audit.  
模型登錄內容來自作者已提供的紀錄，不代表已完成最新一次 artifact 稽核。

PENDING means unknown or not inspected; it never means a successful check.  
PENDING 代表未知或尚未檢查，絕不代表已成功驗證。

## Three different goals / 三種不同目標

1. Recalculate metrics from saved predictions: requires predictions, aligned labels, patient IDs and evaluation code.  
   從已儲存 predictions 重算指標：需要 predictions、對齊 labels、patient IDs 與評估程式碼。
2. Reproduce inference: additionally requires exact model source, checkpoint, preprocessing and environment.  
   重現推論：另外需要精確模型原始碼、checkpoint、前處理與執行環境。
3. Repeat training: additionally requires initialization, training data, sampling order, optimizer, precision and stopping rules.  
   重複訓練：另外需要初始化、訓練資料、sampling order、optimizer、precision 與 stopping rules。

Success at one level does not prove success at the next.  
某一層級成功，不能自動證明下一層級也已成功。

## Preprocessing prerequisite / 前處理先決條件

Before reproducing model inference, verify the frozen preprocessing definition in [preprocessing.md](preprocessing.md).  
重現模型推論前，先依 [preprocessing.md](preprocessing.md) 驗證凍結前處理定義。

Confirm physical units, lead order, output sampling rate, output shape and the sole signal-level exclusion before applying model-specific scaling.  
在套用模型專用縮放前，先確認物理單位、導程順序、輸出取樣率、輸出形狀與唯一訊號層級排除記錄。

Do not confuse the 21,798 preprocessing-ready ECGs with the 21,387 task-specific analytic ECGs.  
不得把 21,798 筆前處理後可用 ECG 與 21,387 筆任務專屬分析 ECG 混為一談。

## First full inference release planned for N06 / 首個規劃完整重現推論的模型 N06

Obtain the original model-definition and inference/training source, `run_config.json`, frozen split, preprocessing code/configuration, scaling specification, best checkpoint, test predictions and training history.  
取得原始模型定義、推論／訓練原始碼、`run_config.json`、凍結 split、前處理程式／設定、scaling specification、最佳 checkpoint、test predictions 與 training history。

Extract original code into `src/models/` only after inspecting it.  
只有在檢查原始程式後，才將其整理至 `src/models/`。

Preserve original configurations in `configs/`; label any migration separately.  
原始設定保留於 `configs/`；任何移植版本都必須另外標示。

Do not fabricate `requirements.txt` from package names mentioned only in prose.  
不得僅依文字提到的套件名稱自行捏造 `requirements.txt`。

## Verification sequence / 驗證順序

1. Inventory files, sizes, hashes and originating notebook/version.  
   建立檔案、大小、雜湊與來源 notebook／版本清單。
2. Verify the frozen split against `935cbe9c3f51fcc664e816e4703062839a0bc46fc16882dc6a5049c0c43738ae`.  
   依上述 SHA-256 驗證凍結 split。
3. Verify ECG-to-array mappings and patient-separated splits.  
   驗證 ECG-to-array 對應與病人層級分離 split。
4. Verify target order NORM, MI, STTC, CD, HYP.  
   驗證目標順序 NORM、MI、STTC、CD、HYP。
5. Check signal units, lead order, resampling/filtering and model scaling.  
   檢查訊號單位、導程順序、重取樣／濾波與模型縮放。
6. Inspect architecture and load checkpoint with expected keys/shapes.  
   檢查架構並以預期 keys／shapes 載入 checkpoint。
7. Reproduce a small fixed validation batch and compare probabilities with saved outputs using an explicitly justified tolerance.  
   重現一個固定的小型 validation batch，並以明確合理的 tolerance 與已儲存輸出比較機率。
8. Recalculate selected metrics from saved evaluation outputs.  
   從已儲存評估輸出重算選定指標。
9. Record discrepancies, environment and command sequence.  
   記錄差異、執行環境與指令順序。
10. Publish only reviewed, shareable artifacts and a tested quick-start.  
    僅發布已審閱且可公開的 artifacts 與已測試 quick-start。

No training is required merely to publish source code or replot saved results.  
若只是公開原始碼或重新繪製已儲存結果，不需要重新訓練模型。

Do not tune on the already evaluated fold-10 cohort.  
不得使用已評估過的 fold-10 cohort 進行 tuning。

## Candidate C rendering and scoring / Candidate C 影像繪製與計分

Color: 384 × 512 RGB.  
彩色：384 × 512 RGB。

Gray: PIL RGB-to-L derived from the same render, then replicated to three equal channels.  
灰階：由相同渲染影像以 PIL RGB-to-L 轉換，再複製為三個相同通道。

Recorded normalization: `image / 127.5 - 1.0`.  
已記錄正規化：`image / 127.5 - 1.0`。

The evaluation renderer and tested CPU package versions accompany the executable examples. Matching archived validation probabilities still requires frozen checkpoints and the original inputs.  
可執行範例附有評估繪圖程式及已測試的 CPU 套件版本。與封存驗證機率逐筆比對仍須有凍結的模型檢查點及原始輸入。

Grayscale must derive from the same color rendering, not from an independently drawn waveform with altered geometry.  
灰階必須由相同彩色渲染影像衍生，而不能由幾何不同的獨立波形重新繪製。

Historical checkpoints were reportedly verified; see `model_registry.csv`.  
歷史 checkpoints 已記錄為完成驗證；詳見 `model_registry.csv`。

The original cache-manifest expected hash is `7e72a862fd5655c347c527dca6451a0f865cd82eac9e039c5cf3830b6a3a656a`.  
原始 cache-manifest 預期雜湊為 `7e72a862fd5655c347c527dca6451a0f865cd82eac9e039c5cf3830b6a3a656a`。

It was not recovered exactly.  
目前尚未完全找回。

Rebuilt files require new identifiers and a recorded relationship to the historical run; they must not silently replace historical provenance.  
重建檔案需要新的識別碼，並記錄其與歷史 run 的關係；不得無聲取代歷史 provenance。

## Evaluation interpretation / 評估解讀

Record attempted and valid bootstrap draws, random seed, interval construction and the exact patient-cluster resampling procedure.  
記錄 bootstrap 嘗試次數與有效次數、random seed、區間建構方式，以及精確的 patient-cluster resampling 程序。

Use identical resamples for paired arms.  
成對比較的兩組必須使用相同 resamples。

Patient-bootstrap uncertainty does not estimate training-seed variability.  
Patient-bootstrap 的不確定性並不估計 training-seed 變異。

Full-cohort and post-hoc matched analyses remain separate.  
完整 cohort 分析與 post-hoc matched 分析必須分開。

Do not reconstruct exact differences from rounded README values.  
不得從 README 的四捨五入數值反推精確差異。

## Release completion / 發布完成條件

- Source imported from original artifacts with attribution and permissions reviewed.  
  原始碼由原始 artifacts 匯入，並完成 attribution 與權限檢查。
- Environment and commands actually tested.  
  執行環境與指令已實際測試。
- Inference parity documented.  
  已記錄 inference parity。
- Data-acquisition instructions provided without prohibited redistribution.  
  提供資料取得方式，且不違反禁止重新散布的規定。
- Known limitations retained.  
  保留已知限制。
- Source, configs and compact outputs backed up and hash-verified.  
  原始碼、configs 與精簡輸出完成備份與 hash 驗證。

Publicly runnable today are the synthetic rendering and scoring examples and the aggregate figure rebuild. Full inference and repeat training require the artifacts listed above.  
目前可公開執行的項目包含模擬訊號繪圖、計分範例及彙總圖表重繪。重現完整推論與訓練仍須具備上述檔案。
