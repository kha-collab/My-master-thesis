# Run the Candidate C checks / 執行 Candidate C 品管檢查

> **Micro-QC 03:** Original October protocol raw SHA-256 was directly verified from the repository; 144/144 partial chunk records match the completed 301-chunk working manifest. The exact training-referenced cache manifest is still absent. November protocol reconciliation evidence is incomplete; no later authorization or actual cache binding is inferred. [Closeout](micro_qc_20261231.md).  
> **Micro-QC 03：** 已直接核對儲存庫內 10 月原始流程之 SHA-256；部分清單 144/144 分塊紀錄與完整 301 分塊工作清單相符。訓練引用的確切快取清單仍缺失。11 月流程調和證據不完整，不推論後續授權或實際快取綁定。[結案](micro_qc_20261231.md)。

> **31 December 2026 — calibration QC:** Per-lead percentile normalization can cancel a positive uniform gain in ideal arithmetic, but historical pixel or probability invariance is unverified. The missing N11 training-image manifest is separate from N12 posterior-cache calibration. [Scope and dependency matrix](calibration_provenance_qc.md).  
> **2026 年 12 月 31 日 — 校準品管：** 逐導程百分位正規化在理想算術下可抵銷正比例增益，但歷史像素或機率不變性未驗證。N11 訓練影像清單缺失與 N12 後壁快取校準為不同問題。 [範圍與相依性矩陣](calibration_provenance_qc.md)。

The public CPU example uses fabricated signals and predictions. Archive holders can also score original test predictions or compare regenerated validation probabilities on their own computer.  
公開 CPU 範例使用虛構訊號及預測資料。持有封存檔案者也可在本機重算原始測試成績，或比對重新產生的驗證機率。

## Start from a fresh clone / 從剛下載的儲存庫開始

Run these commands from the repository root in a macOS or Linux terminal. The tested environment used CPython 3.12.16. The file pins the six scientific packages used for this CPU release.  
在 macOS 或 Linux 終端機中，於儲存庫根目錄執行下列指令。測試環境為 CPython 3.12.16，套件檔列出本次 CPU 工具使用的六個科學運算套件版本。

```bash
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements-qc.txt
.venv/bin/python -m unittest discover -s tests -v
.venv/bin/python -m src.candidate_c.evaluate demo
```

The demo prints a CSV to the terminal. Every row carries the source label `synthetic_demo`. It uses 10 invented subjects, repeated observations and 40 paired draws. The thesis comparison used 1,877 patients and 2,000 draws.  
範例將 CSV 輸出至終端機，每列皆標示 `synthetic_demo`。範例含 10 位虛構受試者、重複觀測及 40 次成對抽樣。論文的比較涵蓋 1,877 位病人及 2,000 次抽樣。

## Score the original exports locally / 在本機重算歷史預測

Set `split_file` to the location of the frozen split and `evaluation_dir` to the N12 v9 results directory. The example paths below use the local `private/` directory, which Git ignores. Both prediction files come from the test run.  
將 `split_file` 指向凍結的切分檔，並將 `evaluation_dir` 指向 N12 v9 結果目錄。下例使用 Git 已忽略的本機 `private/` 目錄。兩個預測檔皆來自該次測試。

```bash
split_file="$PWD/private/supervised_split_manifest.csv"
evaluation_dir="$PWD/private/n12_evaluation"
.venv/bin/python -m src.candidate_c.evaluate score \
  --split "$split_file" \
  --evaluation-manifest "$evaluation_dir/test_evaluation_manifest.json" \
  --color "$evaluation_dir/candidate_c_color_test_predictions.csv" \
  --gray "$evaluation_dir/candidate_c_luminance_gray_test_predictions.csv" \
  --check-reported
```

The command checks the split SHA-256 and both prediction hashes recorded in the supplied evaluation manifest. It checks the two arm identities, patient separation and the ECG-to-label-row mapping before scoring. Saved probabilities use nine significant digits and are converted back to their original float32 precision. The program reads label values for test rows only.  
程式會核對切分檔的 SHA-256 與評估清單所載的兩個預測檔雜湊，並檢查組別、測試與開發集的病人是否重疊，以及心電圖與標籤列的對應。儲存的機率有九位有效數字，計算前會轉回原本的 float32 精度。計分時只讀取測試列的標籤值。

Each replicate samples 1,877 patients with replacement and applies the same patient multiplicities to both arms. Each sampled patient contributes all their ECGs. The estimator computes per-label AUROC, average precision (AP), binary cross-entropy (BCE) and Brier score using the archived clipping rule `[1e-7, 1 − 1e-7]`. Macro scores use equal weights across the five labels. A draw with only one outcome level for any label is omitted in full. The 95% intervals use the 2.5th and 97.5th percentiles of gray-minus-color differences. The macro interval uses the five-label mean **within each draw**. The seed is 20261020.  
每次有放回抽取 1,877 位病人，兩組套用相同的病人抽樣次數，且每位入選病人的所有心電圖一併納入。依封存程式的規則將機率限制在 `[1e-7, 1 − 1e-7]` 後，逐類計算 AUROC、平均精確率（AP）、二元交叉熵（BCE）及 Brier 分數，再以五類等權重求宏平均。若任一標籤在某次抽樣中僅有單一結果，該次整組略過。以灰階減彩色差值的第 2.5 與第 97.5 百分位數計算 95% 信賴區間。宏平均區間先在**每次抽樣內**對五類取平均。隨機種子為 20261020。

`--check-reported` compares all 24 rows against the published decimals, allowing half of one unit in the fourth decimal place, and checks the number of valid draws. On success, standard output contains only aggregate results. Output from the historical run is available below at its recorded display precision.  
`--check-reported` 逐一核對 24 列與已公布數值，容許誤差為小數第四位之半個單位，並核對有效抽樣次數。成功時標準輸出僅列出彙總結果。以下資料表保留歷史輸出的顯示精度。

## Compare validation probabilities before N14 explanations / N14 解釋分析前的驗證機率核對

Generate fresh probabilities with the frozen checkpoint and record an absolute tolerance suitable for its precision settings before comparing outputs. For each arm, supply the original validation CSV, the regenerated CSV and the N11 validation manifest. Both CSVs use `ecg_id`, `target_row` and the five `prob_*` columns. The command compares all 2,146 validation ECGs by default. For a prespecified batch, pass `--subset` with a CSV containing its two identifier columns.  
以凍結的模型檢查點重新產生預測機率，比對前依運算精度記錄絕對容許差。每一組均須提供原始驗證 CSV、重算的 CSV 與 N11 驗證清單。兩份 CSV 皆使用 `ecg_id`、`target_row` 與五個 `prob_*` 欄。預設核對全部 2,146 筆驗證心電圖。若事前指定一批樣本，可用 `--subset` 提供含兩個識別欄位的 CSV。

The example reads the tolerance from the local analysis record. The program reports the maximum absolute difference and the number of values exceeding the tolerance per label. Exit codes are 0 for agreement within tolerance, 1 for differences exceeding tolerance and 2 for input errors.  
下例從本機分析紀錄讀取容許差。程式列出各類別的最大絕對差異及超出容許差的筆數。結束代碼 0 表示均符合容許差，1 表示有差異超標，2 表示輸入資料有誤。

```bash
validation_dir="$PWD/private/validation_predictions"
.venv/bin/python -m src.candidate_c.validation_parity \
  --arm color --split "$PWD/private/supervised_split_manifest.csv" \
  --validation-manifest "$validation_dir/validation_artifact_manifest.json" \
  --reference "$validation_dir/legacy_xception_candidate_c_color_seed42_validation_predictions.csv" \
  --reproduced "$PWD/private/regenerated_color_validation.csv" \
  --atol "$(cat "$PWD/private/n14_prespecified_atol.txt")"
```

Repeat for the luminance arm with `--arm gray` and its corresponding archived and regenerated files. Record the checkpoint hash and environment used for the fresh inference run with its output. The validation comparison uses identifiers and probabilities only.  
亮度灰階組使用 `--arm gray` 及相應的原始與重算檔案。請將本次推論的模型雜湊及環境版本與輸出一併記錄。驗證比對僅使用識別欄位與預測機率。

## Evidence and precision / 證據與精度

| Artifact / 檔案 | Origin and interpretation / 來源與解讀 |
|---|---|
| [Locked protocol / 鎖定流程](../configs/notebook11_candidate_c_protocol_locked_v1_20261018T162842Z.json) | Original pretraining bytes. Both training arms recorded SHA-256 `bf629637fa91aa60e56f3d91f907936ae42dd9aa477c332edac3cab7efc913d8`. Its test and training status fields describe the time of locking. / 訓練前保留的原始位元組，兩組訓練紀錄均記載此雜湊。檔中的訓練與測試狀態係指鎖定當時。 |
| [Training records / 訓練紀錄摘要](../results/candidate_c/training_evidence.csv) | Selected fields from both original arm summaries. Each arm completed 10 epochs and selected epoch 3 by lowest validation BCE. / 擷取兩組原始訓練摘要的欄位，兩組皆完成 10 輪，並依驗證 BCE 最低值選取第 3 輪。 |
| [Renderer / 繪圖程式](../src/candidate_c/renderer.py) and [metrics / 指標程式](../src/candidate_c/metrics.py) | The RGB and metric functions come from the archived evaluation cell. The CLI adapts the same patient-weighted bootstrap for saved files. / RGB 繪圖函式與指標函式取自封存的評估程式，命令列工具沿用相同的病人加權重抽樣方法，讀取既有檔案。 |
| [Observed aggregate results / 實測彙總結果](../results/candidate_c/fold10_reported_4dp.csv) | Five labels and a macro row for each of four metrics. Extracted from the archived cell’s printed table, with four decimal places. Original output filename at higher precision was `test_paired_comparison_with_ci.csv`. / 四項指標各有五個類別及一列宏平均。資料取自封存程式印出的表格，保留四位小數。原始較高精度輸出檔名為 `test_paired_comparison_with_ci.csv`。 |
| Training-image cache manifest / 訓練影像快取清單 | Both arm summaries record the expected SHA-256 `7e72a862fd5655c347c527dca6451a0f865cd82eac9e039c5cf3830b6a3a656a`. Recovery of the exact historical file remains open. / 兩組摘要均記載此預期雜湊，原始訓練影像清單的位元組仍待尋回。 |

The archived notebook copy has SHA-256 `66661eb382523dce3cf5ae4b0df497f351f6982a4786ff828ec2f75c77330781`. The evaluation cell is at index 33 (zero-based), saved execution count 38. The project run record identifies Kaggle N12 v9 on a Tesla T4. The CPU tests check the renderer against the locked configuration, the scoring behavior and the published result table. Notebook 15 independently scored the original prediction files using the archived inputs above. All 24 rows matched at stored precision. [Verification and interpretation / 驗證與解讀](notebook15_evidence.md#candidate-c-saved-prediction-recalculation--candidate-c-封存預測重算)  
封存筆記本的 SHA-256 如上。評估程式位於從 0 起算的第 33 格，存檔時的執行序號為 38。專案執行紀錄記載使用 Kaggle N12 v9 與 Tesla T4。CPU 測試依鎖定設定核對繪圖程式，並檢查計算方法及公開的彙總結果表。獨立重算原始預測須使用上表所述封存資料。

## Read or regenerate the figures / 閱讀或重繪圖表

![Paired macro differences with 95% patient-bootstrap intervals / 宏平均差值及病人群集抽樣 95% 信賴區間](figures/candidate-c-intervals.png)

Higher AUROC and AP indicate better discrimination or ranking. Lower BCE and Brier scores indicate smaller probabilistic prediction errors. The reported macro intervals include zero. The STTC BCE difference was +0.0105 (nominal 95% CI +0.0011 to +0.0198). Higher BCE means greater loss for gray on this label. This was one of 20 label-by-metric comparisons, with unadjusted intervals.  
AUROC 與 AP 越高表示區辨或排序表現越佳。BCE 與 Brier 分數越低表示機率預測誤差越小。四項宏平均差值區間均涵蓋零。STTC 的 BCE 差值為 +0.0105（名目 95% 信賴區間 +0.0011 至 +0.0198），表示灰階組在該類的損失較大。此為 20 項類別與指標組合中的探索性觀察，區間未經多重比較校正。

Both PNGs are included for offline reading. Regenerate them with the command below. Supported fonts include Noto Sans CJK TC, PingFang TC, Microsoft JhengHei and Noto Sans CJK JP.  
兩張 PNG 圖皆可離線閱讀。下列指令可重繪兩張圖。支援字型包括思源黑體 TC、蘋方繁體、微軟正黑體及 Noto Sans CJK JP。

```bash
.venv/bin/python -m src.candidate_c.figures
```
