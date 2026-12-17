# N07 frozen-prediction reproducibility audit / N07 凍結預測重現性查核

**QC status — N07 validation parity remains unverified.** The previously cited log was traced to N11 Candidate C color and luminance-grayscale inference in Notebook 14 Version 1, Cell 6. See the corrected [Candidate C parity record](https://github.com/kha-collab/My-master-thesis/blob/main/docs/notebook14_xai.md). The N07 age-color and grayscale validation comparison requires its own checkpoint, reference, split and execution evidence. The separate N07 fold-10 evaluation has its own record (2,158 ECGs from 1,877 patients).

**品管狀態：N07 驗證集預測一致性尚待查核。** 先前引用的執行紀錄已追溯至第 14 號筆記本第 1 版第 6 格，屬於 N11 Candidate C 彩色與亮度灰階模型的推論。請參閱已更正的 [Candidate C 一致性紀錄](https://github.com/kha-collab/My-master-thesis/blob/main/docs/notebook14_xai.md)。N07 的年齡著色與灰階驗證集比較須使用其對應的權重、參考檔、資料切分及執行紀錄。N07 第 10 折評估（1,877 位受試者的 2,158 筆心電圖）另有獨立紀錄。

## Notebook review / 筆記本審查

| Material reviewed / 審查資料 | Audit implication / 品管重點 |
|---|---|
| N01 and both N02 EDA versions / N01 與 N02 兩個探索性分析版本 | Dataset inspection and descriptive analyses. Use the frozen split to determine model cohort membership. / 這些版本用於資料檢視及描述性分析。模型納入名單以凍結切分檔為準。 |
| N03–N05 Python, MATLAB and Kaggle / N03–N05 前處理 | Keep the signal-processing and artifact QC records upstream of model and prediction checks. / 訊號前處理與產物品管紀錄應保留為模型與預測檢查的上游依據。 |
| N06 and N08 / 基準與空間表示模型 | N06 defines the supervised split and target row. N08 uses a distinct lead-time representation. / N06 定義監督式分析的切分及標籤列，N08 則另用導程與時間的表示方式。 |
| N07 / 年齡著色與灰階對照 | The uploaded copy documents rendering, grayscale control and held-out evaluation. Its renderer uses per-lead display limits. N07 validation parity remains pending its own verified run evidence. / 上傳版本記錄繪圖、灰階對照與保留測試評估。繪圖時各導程分別設定顯示範圍。N07 驗證集預測一致性仍待該實驗的執行證據核驗。 |
| N09–N10 / 結果查核與後續模型 | Keep comparisons tied to the prediction exports and configurations for their specific runs. / 比較結果應連結至各次實驗對應的預測匯出檔與設定。 |
| N11–N12 / Candidate C 與合成後壁導程 | The Candidate C cache lineage and synthetic posterior-lead QC have separate evidence. See [Candidate C QC](candidate_c_qc.md) and [N12 QC](notebook12_qc.md). / Candidate C 影像快取來源與合成後壁導程品管各有獨立證據，請參考同列連結。 |

## N07 evidence required / 待取得的 N07 證據

- Verify checkpoint and reference-file SHA-256 against trusted run records for both arms. Confirm which checkpoints, code revision, preprocessing and renderer configuration the inference actually used. / 依可信的執行紀錄核對兩組權重與參考檔的 SHA-256，並確認實際使用的權重、程式版本、前處理及繪圖設定。
- Verify the frozen split manifest and exact fold-9 membership and counts. Check the saved preflight IDs and full run outputs. / 核對凍結切分清單、第 9 折成員與筆數，並查核預檢 ECG ID 與完整執行輸出。
- Independently align saved probabilities one-to-one by ECG ID for both arms, confirm complete coverage, and recalculate all 10 rows. Confirm the original quantile convention against the run code. / 依 ECG ID 將兩組封存機率一對一對齊，確認完整涵蓋後重算全部 10 組，並查核原程式的百分位數計算方式。

## Run the CPU check / 執行 CPU 查核

Use this checker with independently identified N07 artifacts. Run from the repository root after installing the dependencies in `requirements-qc.txt`. Supply trusted N07 reference digests. Confirm the split digest against the N07 run record before using the repository default.

僅使用已獨立確認屬於 N07 的產物。請從儲存庫根目錄安裝 `requirements-qc.txt` 所列套件後執行，並提供可信的 N07 參考檔雜湊值。使用儲存庫預設切分檔雜湊前，請先與 N07 執行紀錄核對。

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
