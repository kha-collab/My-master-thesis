# 7. Thesis results and comparators / 論文結果與文獻比較

[Chapter 6 / 第六章](06-evaluation-and-statistics.md) · [Technical contents / 技術目錄](README.md) · [Chapter 8 / 第八章](08-explainable-ai.md)

## Full-cohort N06 and N08 comparison / N06 與 N08 完整群體比較

Notebook 09 compared saved predictions on PTB-XL fold 10 for 2,158 ECGs from 1,877 patients. Both systems used the same frozen targets and test cohort. N06 used a compact 1D waveform model and N08 used a spatial lead–time CNN with coordinate features. Because architecture and representation both changed, the result estimates their joint system difference on this cohort. [1–2]  
第 9 號筆記本使用 PTB-XL 第 10 折的封存預測，比較 1,877 位病人的 2,158 筆心電圖。兩個系統使用同一組凍結標籤與測試群體。N06 採精簡的一維波形模型，N08 採含座標特徵的空間導程–時間 CNN。由於架構與表示皆有變更，結果估計的是兩套系統在此群體的整體差異。[1–2]

| Macro metric / 宏平均指標 | N06 | N08 | N06 − N08 | Paired 95% CI / 成對 95% 信賴區間 |
|---|---:|---:|---:|---:|
| AUROC ↑ | 0.932798 | 0.926166 | +0.006632 | [+0.003173, +0.010070] |
| AP ↑ | 0.835431 | 0.825882 | +0.009549 | [+0.002117, +0.016886] |
| Brier ↓ | 0.078989 | 0.081641 | −0.002652 | [−0.004705, −0.000576] |

Table source / 表格來源 [1].

Notebook 15 reports that independent scoring of the saved probabilities matched all nine displayed point estimates and six interval endpoints at six decimals. AUROC and AP shared 5,000 valid patient-cluster draws from 5,000 attempts using seed 20261010. Brier used a separate 5,000-draw calculation with seed 20261011. Positive AUROC/AP differences and a negative Brier difference all favor N06 in this comparison. The intervals represent patient-sampling uncertainty for the evaluated systems. [1]  
第 15 號筆記本記載，獨立重算封存機率後，表列九個點估計與六個區間端點均吻合至小數點後六位。AUROC、AP 共用種子 20261010 的 5,000 次有效病人群集重抽樣，總嘗試次數為 5,000 次。Brier 使用種子 20261011、另行抽樣 5,000 次。AUROC 與 AP 的正差值、Brier 的負差值在本比較中均有利於 N06。區間反映受評系統在病人抽樣下的不確定性。[1]

## Candidate C fixed lead color and luminance gray / Candidate C 固定導程配色與亮度灰階

Candidate C used paired images with shared geometry and two separately trained legacy Xception checkpoints. N12 version 9 ran the comparison on the same analytic fold 10. In Notebook 15, both prediction files and frozen split were verified, and all 24 result rows and 120 numeric fields matched the saved CSV at stored precision. The independent run used seed 20261020 and yielded 2,000 valid paired patient-cluster draws in 2,000 attempts. The archived historical run records 2,000 valid draws, while its exact attempt count remains unverified. [1,3]  
Candidate C 使用圖形配置相同的配對影像與各自訓練的 legacy Xception 檢查點。第 12 號筆記本第 9 版於相同分析第 10 折執行比較。第 15 號筆記本核對兩份預測檔及凍結切分，24 列結果的 120 個數值欄均與封存 CSV 吻合至儲存精度。獨立重算採種子 20261020，2,000 次成對病人群集重抽樣均有效。歷史封存執行記載 2,000 次有效抽樣，實際嘗試次數仍待核對。[1,3]

| Macro metric / 宏平均指標 | Color / 彩色 | Luminance gray / 亮度灰階 | Gray − color / 灰階減彩色 | Paired 95% CI / 成對 95% 信賴區間 |
|---|---:|---:|---:|---:|
| AUROC ↑ | 0.912743 | 0.912954 | +0.000211 | [−0.003078, +0.003544] |
| AP ↑ | 0.781206 | 0.782174 | +0.000967 | [−0.006181, +0.008086] |
| BCE ↓ | 0.292443 | 0.294673 | +0.002230 | [−0.003764, +0.007522] |
| Brier ↓ | 0.089139 | 0.089153 | +0.000014 | [−0.001746, +0.001740] |

*Table note. Differences were calculated before rounding. [1,3]*  
*表註。差值以四捨五入前的數值計算。[1,3]*

![Four macro paired intervals for Candidate C gray minus color / Candidate C 灰階減彩色的四項宏平均成對區間](../../figures/candidate-c-intervals.png)

*Figure 1. All four macro intervals contain zero. [1,3]*  
*圖 1。四項宏平均區間均包含零。[1,3]*

Among 20 exploratory label-by-metric comparisons, the STTC BCE difference was +0.010484, with a nominal 95% CI [+0.001090, +0.019819]. [1,3]  
20 項探索性的逐標籤與逐指標比較中，STTC BCE 差值為 +0.010484，名目 95% 信賴區間 [+0.001090, +0.019819]。[1,3]

On this test cohort the project detected no clear overall Candidate C advantage for either arm. An equivalence margin was outside the comparison design. The exact original training-cache manifest remains unrecovered. The preprocessing, archived inference and training trajectories are distinct provenance questions and should be reported separately. [1,3]  
此測試群體中，Candidate C 兩組均未見明確整體優勢。比較設計未包含等效界值。原始訓練快取的確切清單仍未尋回，報告時應分別敘明前處理、封存推論與訓練軌跡的來源證據。[1,3]

## Demographic matching and model lineage / 人口學配對與模型沿革

The historical N09 handoff reports 638 NORM, 453 MI, 434 STTC, 415 CD and 228 HYP pairs in separate one-label comparisons. NORM retained 73.5% of eligible cases and had an ordinary-age SMD of −0.155. All reported matched N08-minus-N06 point estimates favored N06. Matched N07 grayscale versus age-color findings varied by label and measure. The original ordered pair ledger and complete scoring provenance remain unavailable, so the historical results are attributed to the handoff. These exploratory samples have 50% case prevalence by design. The full cohort is the primary analysis. N10 explored separate original-coloring configurations whose final inventory remains under source review. [1–2]  
N09 歷史交接報告記載各標籤獨立配對，分別為 NORM 638、MI 453、STTC 434、CD 415 及 HYP 228 對。NORM 保留 73.5% 的合格病例，一般年齡的標準化平均差為 −0.155。配對後所報告的 N08 減 N06 點估計均有利於 N06；N07 灰階與年齡著色的配對結果則隨標籤及指標而異。原始有順序的配對清單和完整計分來源仍缺，歷史結果依交接報告引用。各探索性樣本設計為 50% 病例比例，主要分析仍為完整群體。N10 探索另外的原始著色組態，最終實驗清單仍待來源複核。[1–2]

## Context from the literature / 文獻脈絡

| Study / 研究 | What was tested / 所測試內容 | What changes the interpretation / 影響解讀的條件 |
|---|---|---|
| Strodthoff et al. [4] | Patient-fold PTB-XL benchmark. The author benchmark reports five-superclass ResNet1D macro AUROC about 0.930. / 依病人折次的 PTB-XL 基準，作者表列的五類 ResNet1D 宏平均 AUROC 約 0.930。 | Benchmark columns cover several target sets. Use the superclass column and document release and preprocessing. / 基準表涵蓋多種標籤集，應採用診斷大類欄，並記錄版本與前處理。 |
| Chen et al. [5] | Binary and multiclass experiments with demographic colors mapped into RGB, including a selected PTB-XL subset. The paper also includes a separate binary evaluation. / 將人口學配色映射至 RGB 的二元及多類別實驗，包含選取的 PTB-XL 子集與另外的二元評估。 | Additional covariates, experimental samples and targets differ from fixed lead color and luminance control. / 加入的共變數、實驗樣本及目標皆與固定導程配色及亮度灰階對照不同。 |
| Malik and Aras [6] | CNN–FFT five-label macro AUROC 0.9246. Read the reported fold-specific methods alongside the cross-validation wording in the abstract. / CNN–FFT 五標籤宏平均 AUROC 0.9246；閱讀時應並看正文的各折用法與摘要的交叉驗證措辭。 | Feature engineering, model and protocol differ. / 特徵工程、模型及流程不同。 |
| Yanık [7] | Adaptive preprocessing 0.9225 and best fixed bandpass 0.9231 on that study's five-label test, with a paired analysis. / 在該研究五標籤測試中，自適應前處理 0.9225，最佳固定帶通 0.9231，並採成對分析。 | The comparison concerns preprocessing choices for a particular waveform classifier. / 比較的是特定波形分類器的前處理選擇。 |
| Tassaddiq et al. [8] | A stacked model, macro AUROC 0.9083 internally and 0.8885 on frozen external Ningbo evaluation. / 堆疊模型的內部宏平均 AUROC 為 0.9083，寧波凍結外部評估為 0.8885。 | The external crosswalk, input processing and participating patients define its own result. / 外部標籤對照、輸入處理及納入病人共同界定此結果。 |
| Aydın et al. [9] | Engineered features on a binary healthy-versus-MI task in both transfer directions. / 以工程特徵進行健康對心肌梗塞的二元任務，測試雙向移轉。 | Source-only transfer showed a transport gap. Target-side threshold adaptation answers a separate question. / 僅用來源資料的移轉出現落差；在目標資料上調整閾值則回答另一個問題。 |
| Hutchinson et al. [10] | Preprint of lead-II images and QT-nomogram risk in an external epilepsy cohort. / 以導程 II 影像和 QT 列線圖風險為目標的癲癇外部群體預印本。 | QT-based color encodes a prior related to its binary target. Repeat visits include overlapping participants. / QT 配色編入與其二元目標相關的先驗，且不同訪視包含重疊受試者。 |

When comparing two rows, record data release, target semantics, split unit, input information, processing, training and the exact metric definition. The thesis's paired confidence intervals apply to its within-cohort contrasts. [1,4,6–11]  
比較兩列時，應記錄資料版本、標籤定義、切分單位、輸入資訊、資料處理、訓練方式及指標的確切定義。論文的成對信賴區間適用於本研究群體內的比較。[1,4,6–11]

## References / 參考資料

1. Notebook 15. Cohorts, paired results, matched sensitivity and provenance. / 分析群體、成對結果、配對敏感度及來源。[Project evidence / 專案證據](../../notebook15_evidence.md)
2. Thesis model inventory and N06–N10 lineage. / 論文模型清單及 N06–N10 沿革。[Repository overview / 儲存庫總覽](../../../README.md)
3. Candidate C metrics, evaluation methods and renderer. / Candidate C 指標、評估方法及繪圖程式。[Candidate C QC / Candidate C 品管](../../candidate_c_qc.md) · [Rounded source table / 彙總表](../../../results/candidate_c/fold10_reported_4dp.csv)
4. Strodthoff et al. Waveform baselines and benchmark tables. / 波形基準及作者基準表。[DOI 10.1109/JBHI.2020.3022989](https://doi.org/10.1109/JBHI.2020.3022989) · [Author tables / 作者資料表](https://github.com/helme/ecg_ptbxl_benchmarking)
5. Chen et al. Demographic coloring. / 人口學著色。[DOI 10.1016/j.artmed.2024.102809](https://doi.org/10.1016/j.artmed.2024.102809)
6. Malik and Aras. CNN–FFT with calibration-aware evaluation. / CNN–FFT 與校準評估。[DOI 10.1371/journal.pone.0354834](https://doi.org/10.1371/journal.pone.0354834)
7. Yanık. Quality-adaptive preprocessing study. / 自適應品質前處理研究。[DOI 10.3390/biomimetics11100744](https://doi.org/10.3390/biomimetics11100744)
8. Tassaddiq et al. Stacked ECG classification model. / 心電圖堆疊分類模型。[DOI 10.3390/diagnostics16172781](https://doi.org/10.3390/diagnostics16172781)
9. Aydın et al. Source-only transfer of MI classification. / 心肌梗塞分類的僅來源移轉。[DOI 10.3390/diagnostics16132061](https://doi.org/10.3390/diagnostics16132061)
10. Hutchinson, Nkgari and Alahmadi. Clinically informed QT encoding, preprint. / 臨床導向的 QT 配色預印本。[arXiv:2611.09971](https://arxiv.org/abs/2611.09971)
11. Collins et al. TRIPOD+AI. / 臨床預測模型研究的報告指引。[DOI 10.1136/bmj-2023-078378](https://doi.org/10.1136/bmj-2023-078378)
