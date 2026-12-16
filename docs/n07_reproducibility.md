# N07 frozen-prediction reproducibility / N07 凍結預測重現性

**QC verdict — reported pass.** Independent verification of the archived artifacts is pending. This check covers N07 age-color and grayscale validation probabilities. The N11 Candidate C models and the separate N07 fold-10 evaluation (2,158 ECGs from 1,877 patients) have their own evidence.

**品管結論：依執行報告通過。** 封存產物仍待獨立查核。本項檢查涵蓋 N07 年齡著色與灰階模型的驗證集預測機率。N11 Candidate C 模型與 N07 第 10 折測試評估（1,877 位受試者的 2,158 筆心電圖）各有獨立的證據紀錄。

| Arm / 組別 | Worst class P99 / 最大類別 P99 (≤0.0005) | Largest individual difference / 最大單筆差異 (≤0.001) | Reported status / 報告結果 |
|---|---:|---:|---|
| Age-color / 年齡著色 | 0.000187204 (CD) | 0.000295163 (CD) | Pass / 通過 (5/5) |
| Grayscale / 灰階 | 0.000190202 (MI) | 0.000352695 (STTC) | Pass / 通過 (5/5) |

Frozen-checkpoint inference was repeated on the PTB-XL validation cohort (2,146 ECGs from 1,917 patients). For each arm and each diagnostic superclass (NORM, MI, STTC, CD, and HYP), reproduced probabilities were compared with frozen references. Both the 32-ECG preflight and the full validation run met the prespecified P99 and maximum absolute-difference limits in all 10 arm–class combinations. No individual difference exceeded 0.001. The full run took 8.0 minutes. The result establishes numerical agreement within tolerance for the reported validation run.

以凍結的模型權重在 PTB-XL 驗證集（1,917 位受試者的 2,146 筆心電圖）上重新推論，並逐組逐類別比較重現機率與凍結參考機率。五大診斷類別為 NORM、MI、STTC、CD 與 HYP。32 筆心電圖的預檢及完整驗證集推論中，全部 10 個組別與類別組合均符合預先設定的第 99 百分位數與最大絕對差異門檻，無任何單筆差異超過 0.001。完整執行耗時 8.0 分鐘。依本次驗證集執行報告，兩組重現機率均在容許誤差內一致。

**Reported runtime / 回報的執行環境** — Kaggle Tesla T4, PyTorch `2.11.0+cu130`, CUDA build `13.0`, cuDNN `92700`, timm `1.0.30`, NumPy `2.1.3`, Pillow `13.0.0`, Matplotlib `3.10.0` with the `Agg` backend. cuDNN runtime flags / cuDNN 執行參數 — `benchmark=False`, `deterministic=False`, `allow_tf32=True`.

## Notebook review / 筆記本審查

| Material reviewed / 審查資料 | Audit implication / 品管重點 |
|---|---|
| N01 and both N02 EDA versions / N01 與 N02 兩個探索性分析版本 | Dataset inspection and descriptive analyses. Use the frozen split to determine model cohort membership. / 這些版本用於資料檢視及描述性分析。模型納入名單以凍結切分檔為準。 |
| N03–N05 Python, MATLAB and Kaggle / N03–N05 前處理 | Keep the signal-processing and artifact QC records upstream of model and prediction checks. / 訊號前處理與產物品管紀錄應保留為模型與預測檢查的上游依據。 |
| N06 and N08 / 基準與空間表示模型 | N06 defines the supervised split and target row. N08 uses a distinct lead-time representation. / N06 定義監督式分析的切分及標籤列，N08 則另用導程與時間的表示方式。 |
| N07 / 年齡著色與灰階對照 | The uploaded copy documents rendering, grayscale control and held-out evaluation. Its renderer uses per-lead display limits. The latest validation comparison is documented here from the reported run summary. / 上傳版本記錄繪圖、灰階對照與保留測試評估。繪圖時各導程分別設定顯示範圍。本頁的最新驗證集比對結果來自該次執行摘要。 |
| N09–N10 / 結果查核與後續模型 | Keep comparisons tied to the prediction exports and configurations for their specific runs. / 比較結果應連結至各次實驗對應的預測匯出檔與設定。 |
| N11–N12 / Candidate C 與合成後壁導程 | The Candidate C cache lineage and synthetic posterior-lead QC have separate evidence. See [Candidate C QC](candidate_c_qc.md) and [N12 QC](notebook12_qc.md). / Candidate C 影像快取來源與合成後壁導程品管各有獨立證據，請參考同列連結。 |

## Independent sign-off pending / 待完成的獨立查核

- Verify checkpoint and reference-file SHA-256 against trusted run records for both arms. Confirm which checkpoints, code revision, preprocessing and renderer configuration the inference actually used. / 依可信的執行紀錄核對兩組權重與參考檔的 SHA-256，並確認實際使用的權重、程式版本、前處理及繪圖設定。
- Verify the frozen split manifest and exact fold-9 membership and counts. Check the saved preflight IDs and full run outputs. / 核對凍結切分清單、第 9 折成員與筆數，並查核預檢 ECG ID 與完整執行輸出。
- Independently align saved probabilities one-to-one by ECG ID for both arms, confirm complete coverage, and recalculate all 10 rows. Confirm the original quantile convention against the run code. / 依 ECG ID 將兩組封存機率一對一對齊，確認完整涵蓋後重算全部 10 組，並查核原程式的百分位數計算方式。

## Run the CPU check / 執行 CPU 查核

Run from the repository root after installing the dependencies in `requirements-qc.txt`. Supply trusted reference digests from your archive. The split digest defaults to the one recorded by this repository.

請於儲存庫根目錄安裝 `requirements-qc.txt` 所列套件後執行，並提供封存紀錄中的可信參考檔雜湊值。切分檔雜湊值預設使用本儲存庫所記錄的版本。

```bash
PYTHONPATH=src python -m candidate_c.n07_validation_parity \
  --split /path/to/supervised_split_manifest.csv \
  --age-color-reference /path/to/age_color_reference.csv \
  --age-color-reference-sha256 "$AGE_COLOR_REFERENCE_SHA256" \
  --age-color-reproduced /path/to/age_color_reproduced.csv \
  --grayscale-reference /path/to/grayscale_reference.csv \
  --grayscale-reference-sha256 "$GRAYSCALE_REFERENCE_SHA256" \
  --grayscale-reproduced /path/to/grayscale_reproduced.csv
```

Prediction CSVs need `ecg_id` and all five columns in either the `prob_` or `probability_` naming convention. If present, `target_row` is also checked. P99 uses NumPy's linear quantile. JSON output contains aggregate results and digests. Exit codes are 0 (pass), 1 (tolerance failure), and 2 (input error). Checkpoint identity and the original execution record require separate verification.

預測 CSV 須含 `ecg_id`，並以 `prob_` 或 `probability_` 同一命名方式提供五欄機率。若檔案含 `target_row`，也會一併查核。P99 以 NumPy 線性插值計算。JSON 輸出包含彙總結果與雜湊值。結束代碼 0 為通過、1 為超出容許差、2 為輸入錯誤。權重身分與原始執行紀錄須另行查核。
