# Notebook 16 — Clinically informed ECG coloring / 第 16 號筆記本：生理資訊導向心電圖著色

> **31 December 2026 — calibration QC:** Supplementary fold-9 development-validation only. The historical nominal fixed amplitude range is potentially calibration-sensitive; N13H has not demonstrated a fivefold discrepancy in N16 itself. The observed results do not establish clinical benefit or independent generalizability. [Scope and dependency matrix](calibration_provenance_qc.md).  
> **2026 年 12 月 31 日 — 校準品管：** 僅補充性第 9 折開發驗證。歷史名目固定振幅範圍可能受校準影響；N13H 未於 N16 本身證實五倍差異。既有結果不證明臨床效益或獨立泛化能力。 [範圍與相依性矩陣](calibration_provenance_qc.md)。

[Project overview / 專案總覽](../README.md) · [Earlier test-cohort evidence / 既有測試族群證據](notebook15_evidence.md) · [Data policy / 資料政策](data_provenance.md)

**Status: completed development experiment, Version 4 (29 December 2026).**  
**狀態：開發階段實驗完成，第 4 版（2026 年 12 月 29 日）。**

> **Research question:** Does mapping ECG physiological delineation to color improve five-label classification relative to matched grayscale and displaced-color controls?  
> **研究問題：** 相較於配對灰階及色彩位置移動對照，將心電圖生理分段資訊轉換為顏色，能否改善五標籤分類效能？

> **Scope:** fold 9 is development-validation, used for checkpoint selection and reporting. Whole-file integrity hashes and identifier/cohort-alignment checks included broader-cohort artifacts containing fold-10 records. No fold-10 waveform samples, target values, clinical measurement values or demographic values were selected for N16 modeling or evaluation. This is not an independent test, clinical segmentation validation, or a diagnostic product.  
> **範圍：** 第 9 折為開發驗證集，用於模型檢查點選擇及結果報告。整檔完整性雜湊與識別碼／族群對齊核對涵蓋包含第 10 折記錄的較大族群產物；N16 未選取第 10 折波形樣本、目標值、臨床量測值或人口學特徵進行建模或評估。本研究並非獨立測試、臨床分段驗證或診斷產品。

## 1. Main result / 主要成果

| Frozen contrast / 凍結比較 | Macro AUROC difference / 宏平均 AUROC 差異 | Paired 95% CI / 成對 95% 信賴區間 |
|---|---:|---:|
| D1 − D0 (primary / 主要) | **+0.005921** | [+0.002925, +0.008930] |
| D1 − D5 (mechanistic / 機制) | **+0.005319** | [+0.002238, +0.008582] |

The physiological-color arm had a 0.5921 percentage-point AUROC advantage over grayscale and a 0.5319 percentage-point advantage over displaced color. Both unadjusted intervals exclude zero. These small, consistent development-validation differences support investigating the contribution of physiologically aligned color placement, not proof of clinical benefit or causal mediation.  
生理著色組的 AUROC 比灰階組高 0.5921 個百分點，比移位著色組高 0.5319 個百分點。兩項未校正信賴區間均不含零。此幅度有限但方向一致的開發驗證結果支持進一步探討生理對應色彩位置的貢獻，並非臨床效益或因果中介的證明。

![Six experimental arms with absolute macro AUROC, AP and Brier score and 95% intervals](figures/n16-six-arm-performance.png)

**Figure 1.** Absolute performance on the same 2,146 validation ECGs. D1 has the most favorable point estimates of the six arms; differences should be assessed using paired intervals, not visual overlap of absolute intervals.  
**圖 1。** 同一批 2,146 筆驗證心電圖的絕對效能。D1 在六組的點估計最有利；組間差異應以成對信賴區間評估，而非僅看絕對信賴區間是否重疊。

## 2. Cohort and design / 研究族群與設計

| Split / 資料切分 | ECGs / 心電圖數 | Patients / 病人數 | Use / 用途 |
|---|---:|---:|---|
| Folds 1–8 / 第 1–8 折 | 17,083 | 14,822 | Training / 訓練 |
| Fold 9 / 第 9 折 | 2,146 | 1,917 | Development-validation / 開發驗證 |
| Development total / 開發總計 | 19,229 | 16,739 | Patient-separated / 病人層級分離 |
| Fold 10 / 第 10 折 | — | — | Integrity/ID checks only; values not selected for modeling or evaluation / 僅完整性及識別碼核對；未選取數值建模或評估 |

The frozen project split and historical five-superclass targets are retained: NORM, MI, STTC, CD and HYP. The outputs are five independent sigmoid probabilities; HYP denotes hypertrophy/enlargement, not hyperkalemia. No new diagnostic labels or exclusions were introduced in N16.  
保留專案既有凍結切分與五大診斷類別：NORM（正常）、MI（心肌梗塞）、STTC（ST 段及 T 波改變）、CD（傳導異常）及 HYP（肥厚／擴大，非高血鉀）。使用五個獨立 sigmoid 機率輸出。N16 未新增診斷標籤或排除記錄。

### Six matched arms / 六組配對實驗

| Arm / 組別 | Image / 影像 | Auxiliary input / 輔助輸入 | Purpose / 目的 |
|---|---|---|---|
| D0 | Grayscale / 灰階 | Zero / 全零 | Baseline / 基準 |
| D1 | Physiological P, QRS, inferred ST, T color / 生理 P 波、QRS、推定 ST、T 波著色 | Zero / 全零 | Physiological encoding / 生理編碼 |
| D2 | Quantitative-feature fixed-slot color / 定量特徵固定區段著色 | Zero / 全零 | Image encoding of quantitative codes / 定量代碼影像編碼 |
| D3 | Grayscale / 灰階 | 600-dimensional numerical one-hot / 600 維數值 one-hot | Numerical fusion / 數值融合 |
| D4 | Grayscale / 灰階 | 6-dimensional demographic vector / 6 維人口學向量 | Demographic fusion / 人口學融合 |
| D5 | Displaced physiological color / 生理色彩位置移動 | Zero / 全零 | Matched color-histogram control / 配對色彩直方圖對照 |

All arms retain the 12-lead 10-second signal geometry (250 Hz, 2,500 samples per lead), nominal fixed median-centered ±2 mV display range under historical preprocessing calibration, 768 × 1024 RGB image, and common 606-dimensional auxiliary input interface. Inactive features are zero. D3 encodes the same 120 quantitative feature codes used by D2 (10 families × 12 leads); quantile thresholds are fitted on training data only, with an explicit missing code. They are not clinical diagnostic thresholds.  
各組保留 12 導程、10 秒、250 Hz、每導程 2,500 點之幾何配置，採依歷史前處理校正慣例中位數置中、名目固定 ±2 mV 顯示範圍、768 × 1024 RGB 影像與共同 606 維輔助輸入介面。未啟用特徵為零。D3 與 D2 使用相同 120 個定量特徵代碼（10 類 × 12 導程）；分位數門檻僅於訓練集擬合，另設缺失代碼，並非臨床診斷門檻。

D1 uses conservatively accepted ECGDeli fiducials from the PTB-XL+ feature dataset (recorded Kaggle mirror v1.0.1). Beat association is provisional: require compatible R anchors and equal marker counts, reject inconsistent intervals, leave conflicts neutral, and infer the ST region between accepted QRS offset and T onset. No independently adjudicated clinical segmentations were established.  
D1 使用 PTB-XL+ 特徵資料集（已記錄 Kaggle 鏡像 v1.0.1）中保守接受的 ECGDeli 特徵點。心搏對應為暫定方法：要求相容 R 波錨點及相同標記數量，拒絕不一致區間，衝突區域保留中性色，並由接受的 QRS 終點與 T 波起點之間推定 ST 區域。尚未建立獨立臨床判讀分段。

D5 circularly displaces the color sequence within each lead's ink positions while preserving the sampled per-lead color histograms, grayscale appearance and waveform geometry. D5 still contains color proportions and displaced structure; it is not an information-free or random-noise control.  
D5 在各導程波形墨跡位置內循環移動色彩序列，抽樣核對導程色彩直方圖、灰階外觀及波形幾何保持一致。D5 仍保留顏色比例與移位後的結構，並非無資訊或隨機雜訊對照。

### Additional QC considerations / 追加品質稽核事項

The fiducials are algorithm-derived, not independent expert annotations. Conservative ordinal association requires equal marker counts and compatible global/lead R anchors; neutral or rejected intervals can reflect difficult rhythms, absent waves, ectopy, or delineation failure. Thus D1 may encode timing and morphology as well as the segmentation algorithm's missingness or rejection patterns. D1−D0 evaluates a combined information/representation intervention, not decorative color alone. The local PTB-XL+ mirror hashes are documented, but official-release byte parity remains unverified.  
特徵點由演算法產生，並非獨立專家標註。保守的序位對應要求標記數相等及全域／導程 R 波錨點相容；中性或拒絕區間可能反映困難心律、波形缺失、異位心搏或分段失敗。因此 D1 可能同時編碼時序、形態，以及分段演算法的缺失或拒絕模式。D1−D0 評估的是資訊與表示方式結合的介入，而非裝飾性顏色本身。已記錄 PTB-XL+ 在地鏡像雜湊，但與官方版本的位元組一致性仍未核對。

ST_Elev feature availability in the frozen development data (recorded Cells 14 and 21A) is structured, not isolated lead-level missingness. Code 0 explicitly denotes missing data. The subsequent [N16S audit](notebook16_supplementary_post_qc_audit.md) describes diagnosis-associated missingness; its mechanism remains unestablished.  
凍結開發資料中 ST_Elev 特徵的可用性（第 14、21A 格記錄）呈結構性缺失，而非零星導程缺失。代碼 0 明確表示缺失。後續 [N16S 稽核](notebook16_supplementary_post_qc_audit.md) 描述診斷相關缺失；其機制仍未建立。

| Split / 切分 | All 12 ST features available / 12 導程皆可用 | All 12 missing / 12 導程皆缺失 | Missing proportion / 缺失比例 |
|---|---:|---:|---:|
| Training / 訓練 | 14,415 | 2,668 | 15.62% |
| Validation / 驗證 | 1,824 | 322 | 15.00% |

The renderer maps 2,500 samples per lead onto 1,024 horizontal pixels; collisions, median centering and clipping may lose source information. D1 can emphasize timing not as observable in the raster alone. The nominal ±2 mV display range depends on the historical signal preprocessing convention; official-source voltage calibration remains a separate validator audit.  
繪圖程式將每導程 2,500 個樣本映射至 1,024 個水平像素；像素碰撞、中位數置中與截斷可能造成來源資訊損失。D1 可強調單純柵格波形較不易觀察的時序資訊。名目 ±2 mV 顯示範圍依賴歷史訊號前處理慣例；官方來源的電壓校正仍屬獨立驗證稽核議題。

### Engineering QC / 工程品質管制

| Measure / 指標 | Result / 結果 |
|---|---:|
| ECGDeli annotation files inventoried / 特徵點檔案 | 249,977 / 249,977 |
| Development masks / 開發集遮罩 | 19,229 / 19,229 |
| Train / validation physiological mask sample coverage / 訓練／驗證遮罩樣本覆蓋率 | 60.9417% / 61.2103% |
| D1 colored ink mean / D1 著色墨跡平均比例 | 69.5787% |
| D2 colored ink mean / D2 著色墨跡平均比例 | 98.4302% |
| D5 changed ink mean (range) / D5 移位墨跡平均比例（範圍） | 73.0166% (23.7267–98.8920%) |
| Empty quantitative slots or waveform columns / 空特徵區段或波形欄 | 0 |
| Mean waveform clipping / 平均波形截斷比例 | 0.1120% |
| ECGs with >1% clipping / 截斷比例大於 1% | 428 |
| ECGs with >5% clipping / 截斷比例大於 5% | 4 (training / 訓練集) |
| Exact sampled image comparisons / 抽樣精確影像比較 | 704 comparisons; 174 unique ECGs |
| Shared compressed cache / 共用壓縮快取 | 620.099 MiB vs 169.005 GiB dense RGB |
| Storage reduction / 儲存量減少 | 99.6417% |

Clipping review triggers were retained, not excluded post hoc. Structural QC covers the full development set; independent reference pixel-equivalence checks are sampled, not full-cohort. The recovered mask was verified against the historical annotation fingerprint, aggregate counts and 32 historical pilot masks; the original full-cohort mask hash was unavailable.  
保留截斷複核標記，未事後排除個案。結構性品管涵蓋全開發集；獨立參考影像的逐像素比對採抽樣，非全族群。重建遮罩已核對歷史特徵點指紋、彙總計數及 32 筆歷史先導遮罩；原始全族群遮罩雜湊未能取得。

## 3. Matching and training / 配對與訓練

A shared compact CNN (648,261 trainable parameters) uses invertible initial pixel rearrangement, separable convolution blocks, spatial average/max pooling, image and auxiliary encoders and five logits. All arms use seed 42, identical initial parameter bytes, matched epoch sample order and no pretrained weights.  
共用精簡 CNN（648,261 個可訓練參數）包含可逆初始像素重排、可分離卷積區塊、空間平均／最大池化、影像及輔助編碼器與五個 logits。各組採種子 42、相同初始權重位元組、配對每輪樣本順序，無預訓練權重。

The auxiliary encoder has 40,832 parameters (approximately 6.3% of the total). Its bias-free layers yield zero for inactive all-zero auxiliary inputs. D0/D1/D2/D5 have matched active image pathways, whereas D3/D4 activate additional input-dependent processing. D2−D3 is a practical encoding-and-fusion-system comparison, not a pure color-only ablation or fully crossed factorial experiment.  
輔助編碼器有 40,832 個參數（約占總數 6.3%）；無偏差項的層對未啟用全零輔助輸入產生零輸出。D0/D1/D2/D5 的啟用影像路徑配對，而 D3/D4 啟用額外依輸入變化的處理路徑。D2−D3 為實際編碼與融合系統比較，並非單純顏色消融或完整交叉因子實驗。

| Setting / 設定 | Frozen value / 凍結設定 |
|---|---|
| Optimizer / 優化器 | Adam, LR 0.001, weight decay 0 |
| Loss / 損失 | Unweighted mean BCEWithLogitsLoss / 未加權平均二元交叉熵 |
| Precision / 精度 | FP16 AMP, FP32 parameters |
| Microbatch / 微批次 | 4 × 8 accumulation = effective batch 32 |
| Last effective batch / 最後有效批次 | 27, weighted by actual sample count / 依實際樣本數加權 |
| Selection / 選擇 | Minimum validation BCE / 最低驗證 BCE |
| Maximum epochs / 最大訓練輪數 | 15; patience 4 |
| Actual / 實際 | All six stopped at 7; selected epoch 3 / 六組皆於第 7 輪停止，第 3 輪為選定模型 |
| Optimizer updates / 優化器更新 | 22,428 successful; 0 skipped / 成功 22,428 次；跳過 0 次 |

![Matched training and validation curves with minimum validation BCE selection at epoch three](figures/n16-matched-training-history.png)

**Figure 4.** All arms were evaluated using the epoch with minimum development-validation BCE, not the epoch with the highest AUROC. The observed training–validation divergence supports early-stopping selection.  
**圖 4。** 各組以開發驗證 BCE 最低之輪次作評估，而非選擇 AUROC 最高之輪次。訓練與驗證曲線出現分歧，支持早停選擇。

## 4. Absolute and paired results / 絕對與成對結果

All estimates are from the selected epoch 3 checkpoints, on fold 9. Higher AUROC/AP and lower Brier indicate more favorable values. Brier measures probability error; it is not a standalone calibration assessment.  
各估計均來自第 3 輪選定模型，使用第 9 折。AUROC／AP 越高、Brier 越低較有利。Brier 衡量機率誤差，並非單獨的校準評估。

| Arm | Validation BCE | Macro AUROC ↑ (95% CI) | Macro AP ↑ (95% CI) | Macro Brier ↓ (95% CI) |
|---|---:|---|---|---|
| D0 | 0.303983 | 0.909705 [0.901623, 0.917150] | 0.782421 [0.763810, 0.799717] | 0.093994 [0.089581, 0.098723] |
| D1 | 0.295378 | **0.915626** [0.907708, 0.922952] | **0.791378** [0.773441, 0.808986] | **0.091406** [0.086755, 0.095982] |
| D2 | 0.301590 | 0.911553 [0.903702, 0.918957] | 0.776548 [0.757655, 0.794317] | 0.093539 [0.089048, 0.098336] |
| D3 | 0.296687 | 0.914661 [0.906946, 0.921932] | 0.788961 [0.771309, 0.805335] | 0.091977 [0.087371, 0.096755] |
| D4 | 0.301093 | 0.910731 [0.902698, 0.918046] | 0.784559 [0.766539, 0.801541] | 0.093172 [0.088781, 0.097941] |
| D5 | 0.299670 | 0.910308 [0.902181, 0.918109] | 0.784711 [0.766112, 0.801847] | 0.092245 [0.087770, 0.096960] |

![Paired macro AUROC, AP and Brier contrasts with percentile 95% intervals](figures/n16-paired-macro-forest.png)

**Figure 2.** Six frozen contrasts. Differences are first arm minus second arm; plots multiply raw differences by 100. Positive AUROC/AP and negative Brier favor the first arm. Green and orange indicate intervals excluding zero in favorable and unfavorable directions, respectively; gray intervals include zero. All intervals are unadjusted.  
**圖 2。** 六項凍結比較。差異為第一組減第二組，圖中將原始差異乘以 100。AUROC／AP 正值及 Brier 負值有利於第一組。綠色及橘色分別表示不含零的有利及不利方向；灰色表示區間含零。所有區間未經多重比較校正。

| Contrast / 比較 | AUROC difference [95% CI] | AP difference [95% CI] | Brier difference [95% CI] |
|---|---|---|---|
| D1−D0 primary / 主要 | +0.005921 [0.002925, 0.008930] | +0.008957 [0.002518, 0.015508] | −0.002588 [−0.004146, −0.000992] |
| D1−D5 mechanistic / 機制 | +0.005319 [0.002238, 0.008582] | +0.006667 [0.000234, 0.013544] | −0.000839 [−0.002508, 0.000865] |
| D2−D0 secondary / 次要 | +0.001848 [−0.002918, 0.006718] | −0.005873 [−0.015841, 0.004343] | −0.000455 [−0.002925, 0.001959] |
| D2−D3 secondary / 次要 | −0.003108 [−0.006875, 0.000682] | −0.012414 [−0.021070, −0.003561] | +0.001562 [−0.000530, 0.003519] |
| D3−D0 secondary / 次要 | +0.004956 [0.000749, 0.009196] | +0.006541 [−0.003030, 0.015808] | −0.002017 [−0.004210, 0.000138] |
| D4−D0 secondary / 次要 | +0.001026 [−0.000827, 0.003012] | +0.002138 [−0.001584, 0.006032] | −0.000822 [−0.001707, 0.000033] |

D1−D0 favors D1 on all three unadjusted macro intervals. D1−D5 favors D1 on AUROC and AP; the Brier interval includes zero. D3−D0 has a positive AUROC interval, while D2−D3 has an AP interval favoring numerical fusion. These latter comparisons are secondary; D2−D3 changes the information pathway as well as representation. An interval including zero is not evidence of equivalence. No direct D1−D3 contrast was frozen; the point-estimate ranking does not establish superiority over D3.  
D1−D0 的三項未校正宏平均區間皆較有利於 D1。D1−D5 的 AUROC 及 AP 較有利於 D1，但 Brier 區間含零。D3−D0 的 AUROC 區間為正；D2−D3 的 AP 區間較有利於數值融合。後兩者屬次要比較；D2−D3 同時改變資訊路徑及表示方式。區間含零不等於等效。未凍結 D1−D3 直接比較，點估計排序不能證明 D1 優於 D3。

### Classwise exploratory results / 類別層級探索性結果

![Classwise AUROC contrasts D1 minus D0 and D1 minus D5](figures/n16-classwise-auroc-forest.png)

**Figure 3.** Both contrasts have positive unadjusted intervals for MI, STTC and CD; NORM and HYP intervals include zero. These are hypothesis-generating observations, not claims about diagnostic accuracy for individual patients.  
**圖 3。** 兩項比較的 MI、STTC、CD 未校正區間皆為正；NORM 與 HYP 區間含零。這些屬產生假說的探索性觀察，不代表個別病人的診斷準確性。

## 5. Paired uncertainty / 成對不確定性

![Paired patient-cluster bootstrap distributions for the principal AUROC contrasts](figures/n16-bootstrap-distributions.png)

**Figure 5.** Two thousand paired patient-cluster bootstrap replicates per contrast. Resample 1,917 patients with replacement and include their ECGs with multiplicity, applying the same patient draws to all arms. Percentile intervals reflect validation-cohort sampling uncertainty for the fitted models. There were zero degenerate replicates; 90 weighted metric audits and 30 explicit expansion audits passed.  
**圖 5。** 每項比較採 2,000 次成對病人群集自助重抽樣。以放回方式抽樣 1,917 位病人，保留其心電圖及重複抽樣權重；各組共用病人抽樣。百分位數區間反映已擬合模型於驗證族群的抽樣不確定性。無退化重抽樣；90 項加權指標及 30 項明確展開稽核皆通過。

## 6. Traceability and release boundary / 來源追溯與公開界線

| Evidence / 證據 | Verified record / 已核對紀錄 |
|---|---|
| Cell 27 / 第 27 格 | Six checkpoint and metric reproductions; 64,380 probabilities, max difference 0.0 within the recorded runtime / 六組檢查點與指標重現，64,380 個機率，已記錄環境內最大差異 0.0 |
| Cell 28 / 第 28 格 | 2,000 draws, 216 intervals; six frozen contrasts / 2,000 次抽樣、216 個區間、六項凍結比較 |
| Cell 29 / 第 29 格 | Five figures, five manuscript tables, bilingual captions / 五張圖、五張論文表格、雙語圖說 |
| Cell 30 / 第 30 格 | 31 payloads in final private package, six final checkpoints and three evidence archives verified / 私人最終包 31 個內容檔、六組最終檢查點與三個證據壓縮檔核對通過 |
| Version 4 / 第 4 版 | 51 executed code cells; saved final results; Mac and OneDrive backups verified and sync confirmed / 51 個已執行程式格、保留最終輸出、Mac 與 OneDrive 備份核對及同步確認 |

The public PNGs above are the exact five embedded display images from Cell 29 in the verified notebook (not the separate 300-DPI PNG/PDF exports). The original publication-quality files remain in the private evidence archive. No raw ECGs, patient/record identifiers, individual predictions, weights, private bundle, or full executed notebook are included in this release.  
上列公開 PNG 為已核對筆記本第 29 格內嵌的五張原始顯示圖（並非另存的 300 DPI PNG／PDF）。出版品質原檔保留於私人證據包。本次公開內容不含原始心電圖、病人／記錄識別碼、個別預測、權重、私人資料包或完整執行筆記本。

**Artifact identity / 產物識別（SHA-256）**

| Artifact / 產物 | SHA-256 |
|---|---|
| Executed Version 4 notebook / 已執行筆記本 | `0e7e0f972f3fffa8f33ba12156403f2381294126341b7f68e6c7c44da8e16bb3` |
| Frozen training protocol / 凍結訓練流程 | `94f2cb58d420cad20dfd7fb8baf12ed6fded2d2324a44392aa83e798ce7329ad` |
| Verified validation predictions / 已核對驗證預測 | `8df57b7d97a1c6a2adcf6b23f6d46d115d01a3359380170ebebb480bb3f9b9c3` |
| Patient bootstrap evidence / 病人群集抽樣證據 | `523c4b358270e4a33c58b3b9eb476ba693abeed4bceabb56d5caff2ebb8068ed` |
| Publication evidence / 出版圖表證據 | `948d9cf013a3abd2e4a0ff380857112866110de21126af340688b2afe21ee442` |
| Final reproducibility package / 最終重現包 | `348db9994f6103488d9f895ab9b8556ccb81bc3a1f593fc98805c05fbc119caf` |

At Version 4, fresh-runtime recovery and independent retraining had not been tested. The subsequent [N16S supplementary audit](notebook16_supplementary_post_qc_audit.md) verified fresh-runtime artifact recovery and sampled CPU inference; full fresh-runtime validation inference and independent retraining remain untested. The private final package references, but does not duplicate, the large compact and physiological-mask caches. Hashes document artifact identity, not clinical correctness.  
第 4 版尚未測試全新環境復原及獨立重新訓練。後續 [N16S 補充稽核](notebook16_supplementary_post_qc_audit.md) 已核對全新環境產物復原及抽樣 CPU 推論；全新環境完整驗證集推論及獨立重新訓練仍未測試。私人最終包引用大型精簡快取及生理遮罩快取，但不重複儲存。雜湊證明產物身分，而非臨床正確性。

## 7. Independent project QC and next steps / 專案獨立品管與後續工作

A separate QC assistant's review of Version 4 reported computational integrity PASS, statistical interpretation conditional PASS, and unresolved clinical segmentation validity and independent generalizability. It reported regenerating the patient-draw fingerprint and testing weighted metric implementations on 200 synthetic cases against explicitly expanded calculations (maximum absolute discrepancy approximately 2.22 × 10⁻¹⁶). This is an independent project-level code/record review, not an external replication of training; the reviewer did not directly inspect the final archive bytes. The locally verified private copies remain the authoritative archive evidence. No result, frozen checkpoint or protocol was changed in response to the review.  
另一品管助理對第 4 版的審閱報告指出：運算完整性通過、統計解讀有條件通過，臨床分段有效性與獨立泛化仍未解決。其報告重現病人抽樣指紋，並將 200 組合成案例的加權指標與明確展開計算比對（最大絕對差異約 2.22 × 10⁻¹⁶）。此為專案層級獨立程式與紀錄審閱，非外部重新訓練；審閱者未直接檢視最終壓縮檔位元組。經本機核對之私人副本仍為封存證據依據。此次審閱未修改任何結果、凍結檢查點或流程。

**30 December follow-up:** bounded fresh-runtime artifact recovery, descriptive diagnosis-stratified missingness/coverage analysis and sampled six-arm CPU inference are documented in the [N16S supplementary audit](notebook16_supplementary_post_qc_audit.md). The standalone recovery notebook completed all eight code cells in a fresh CPU environment; 480/480 sampled probability comparisons passed the frozen tolerance. Original fresh-run archive retrieval and local and OneDrive backups were verified, with cloud sync confirmed by the author. Supervisor and clinical-advisor review remain appropriate next steps. No new training or fold-10 modeling/evaluation is authorized by this documentation update.  
**12 月 30 日追蹤：** 範圍受限的全新環境產物復原、依診斷分層之缺失與覆蓋率描述性分析及六組抽樣 CPU 推論已記錄於 [N16S 補充稽核](notebook16_supplementary_post_qc_audit.md)。獨立復原筆記本已於全新 CPU 環境完成八個程式格，480／480 項抽樣機率比較通過凍結容許誤差。原始全新執行壓縮檔復原、本機及 OneDrive 備份皆已核對，作者確認雲端同步完成。後續仍需指導教授及臨床顧問審閱。本次文件更新不授權新增訓練或第 10 折建模／評估。


- **Development only:** preserve the separation from N06/N08/N11 fold-10 findings. Do not rank N16 against those test results or use N16 to claim independent generalization. / **限開發階段：** 與 N06、N08、N11 的第 10 折結果分開呈現，不直接排序或宣稱獨立泛化。
- **Training uncertainty:** one matched initialization seed; patient resampling does not capture between-seed variation or validation checkpoint-selection optimism. No multiple-comparison correction. / **訓練不確定性：** 單一配對種子；病人重抽樣不涵蓋跨種子變異或驗證集選模的樂觀偏差。未校正多重比較。
- **Mechanistic boundary:** D1 vs D5 supports the relevance of color alignment; displacement preserves some information and may introduce different spatial artifacts. / **機制界線：** D1 與 D5 的比較支持色彩對應位置的重要性，但移位仍保留部分資訊，且可能產生不同空間特徵。
- **Clinical adjudication:** request independent review of fiducial assignments, inferred ST regions, missing feature codes and clipping flags. / **臨床審閱：** 建議獨立複核特徵點分段、推定 ST 區域、缺失代碼及截斷標記。
- **Next protocol:** freeze any additional seeds, contrasts, independent evaluation plan and preprocessing before new evaluation; do not tune to fold 10. / **後續流程：** 新評估前凍結新增種子、比較項目、獨立評估計畫及前處理，不以第 10 折調參。

## Sources / 資料來源

1. [PTB-XL v1.0.3, PhysioNet](https://physionet.org/content/ptb-xl/1.0.3/) — source dataset and diagnostic code documentation / 原始資料集及診斷代碼說明.
2. N16 Version 4, author-provided executed notebook, Cells 21–30 — primary project evidence; private archive retained / 作者提供之第 4 版執行筆記本第 21–30 格，主要專案證據，私人封存。
3. [Frozen project preprocessing / 凍結專案前處理](preprocessing.md) and [N15 evidence synthesis / N15 證據整合](notebook15_evidence.md) — previous project protocol and distinct evaluation cohorts / 既有專案流程與不同評估族群。

4. [PTB-XL+ v1.0.1, PhysioNet](https://doi.org/10.13026/g6h6-7g88) and [ECGDeli software paper](https://doi.org/10.1016/j.softx.2020.100639) — official feature release and delineation method / 官方特徵資料版本及波形分段方法。
5. [N16 research-gap matrix / N16 研究缺口矩陣](knowledge/literature/n16-research-gaps.md) and [citation register / 引用查核登錄](knowledge/literature/citation-register.md) — physiological pseudocolor, lead-specific encoding, numerical fusion, rendering and interpretability precedents / 生理偽彩、固定導程配色、數值融合、渲染及臨床可解讀性之文獻先例。

Research use only; no clinical diagnostic validity is claimed. / 僅供研究使用，不宣稱臨床診斷有效性。
