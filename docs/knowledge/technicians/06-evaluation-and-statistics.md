# 6. Evaluation and statistics / 評估與統計

[Chapter 5 / 第五章](05-models-and-representations.md) · [Technical contents / 技術目錄](README.md) · [Chapter 7 / 第七章](07-thesis-results-and-literature.md)

## Four questions an evaluation can ask / 評估可能提出的四個問題

| Question / 問題 | Typical measures / 常見指標 | Quantities to report with it / 應同時報告的量 |
|---|---|---|
| Can the model rank annotated ECGs? / 能否把有標註的心電圖排在前面？ | Per-label AUROC and average precision (AP). / 各標籤 AUROC 與平均精確率（AP）。 | Class support, prevalence, target order and uncertainty. / 各類樣本數、陽性比例、標籤順序及不確定性。 |
| Do probabilities match observed frequencies? / 預測機率是否符合觀察頻率？ | Calibration curve, intercept and slope. Brier and BCE summarize broader probability loss. / 校準曲線、截距及斜率；Brier 與 BCE 概括機率預測的整體損失。 | Loss definition, calibration method, fitting split and change in case mix. / 損失定義、校準方法、擬合分組及病例組成變化。 |
| What happens at a decision threshold? / 在某一決策閾值下表現如何？ | Sensitivity, specificity, predictive values, F1 and confusion counts. / 敏感度、特異度、預測值、F1 及混淆矩陣計數。 | Threshold origin, prevalence and handling of missing outputs. / 閾值來源、陽性比例及缺少輸出的處理。 |
| Is the intervention useful in care? / 用於照護是否有用？ | Workflow, harms, benefit, and patient-centered outcomes in the intended setting. / 在預定使用情境中的流程、傷害、效益及以病人為中心的結果。 | Comparator, intended use, action after a result and prospective study design. / 比較對象、預定用途、結果觸發的處置及前瞻設計。 |

Table sources / 表格來源 [1–4].

## Ranking, probability losses and micro versus macro / 排序、機率損失、微平均與宏平均

AUROC is the probability that a sampled positive has a higher score than a sampled negative, counting a tie as half. For a binary label, precision is $TP/(TP+FP)$, recall is $TP/(TP+FN)$, and specificity is $TN/(TN+FP)$. Standard noninterpolated AP sums precision at score thresholds weighted by the increment in recall. Different software may call a trapezoidal area under the PR curve AUPRC. AP and trapezoidal PR area can differ. The expected random-ranking precision reference is tied to prevalence. [1,5]  
AUROC 為隨機抽取的陽性樣本分數高於陰性樣本的機率；兩者同分時以半次計。對單一二元標籤，精確率為 $TP/(TP+FP)$，召回率為 $TP/(TP+FN)$，特異度為 $TN/(TN+FP)$。標準非插值 AP 以召回率在各分數閾值的增加量為權重，加總對應的精確率。部分軟體稱梯形積分的 PR 曲線下面積為 AUPRC；它與 AP 數值可能不同。隨機排序的精確率基準與陽性比例有關。[1,5]

For outcome $y_i$ and predicted probability $p_i$, the binary Brier score is the mean of $(p_i-y_i)^2$. Binary cross-entropy (BCE) averages $-\{y_i\log p_i+(1-y_i)\log(1-p_i)\}$ and penalizes confident errors more strongly. The published Candidate C evaluator clips probabilities to $[10^{-7},1-10^{-7}]$ before all four metrics. Macro aggregation averages the five label-specific metrics with equal weights. Micro aggregation pools record–label contributions before computing a metric, which can give frequently occurring label outcomes more influence. Report whether missing or single-class labels are excluded or given a prescribed treatment. [2,5–6]  
若實際結果為 $y_i$、預測機率為 $p_i$，二元 Brier 分數為 $(p_i-y_i)^2$ 的平均。二元交叉熵（BCE）取 $-\{y_i\log p_i+(1-y_i)\log(1-p_i)\}$ 的平均，對信心過高的誤判懲罰更大。公開的 Candidate C 計分工具在計算四項指標前，把機率截限於 $[10^{-7},1-10^{-7}]$。宏平均對五個標籤各自的指標給予等權重；微平均將逐筆、逐標籤的結果合併後再計算，常見標籤結果可能具有較高影響力。應報告缺值或僅有單一結果類別的標籤如何處理。[2,5–6]

**Worked example / 算例.** For four records with sorted scores 0.80, 0.60, 0.50 and 0.10 and labels 1, 0, 1 and 0, three of four positive–negative score pairs are in the correct order, so AUROC is 0.75. The positives appear at ranks 1 and 3, so AP is $(1+2/3)/2=0.8333$. Brier is $(0.04+0.36+0.25+0.01)/4=0.165$. At threshold 0.70, sensitivity is 1/2 and precision 1/1. Each result answers a different question. [1–2,5]  
四筆紀錄若依分數排列為 0.80、0.60、0.50、0.10，標籤依序為 1、0、1、0，四個正負樣本對中三個排序正確，因此 AUROC 為 0.75。陽性位於第 1 與第 3 名，AP 為 $(1+2/3)/2=0.8333$。Brier 為 $(0.04+0.36+0.25+0.01)/4=0.165$。閾值設在 0.70 時，敏感度為 1/2，精確率為 1/1。每個結果回答不同的問題。[1–2,5]

## Calibration and operating points / 校準與決策操作點

Calibration describes agreement between estimated probabilities and outcome frequencies. In a calibration model that regresses outcome on the logit of predicted probability, an intercept near 0 and slope near 1 support agreement under that specification. A slope below 1 typically signals predictions that are too extreme. Calibration curves show where error occurs, particularly at the probabilities relevant to action. A monotone rescaling can change probability loss and threshold decisions while preserving rankings if it introduces no ties. [2–3]  
校準描述估計機率與實際發生頻率的一致性。若以預測機率的 logit 為解釋變數建立結果的校準模型，截距接近 0、斜率接近 1，支持在該規格下預測與觀察相符。斜率小於 1 通常表示預測過於極端。校準曲線可顯示偏差出現在哪些機率範圍，尤其是與行動有關的範圍。如果沒有引入同分，單調重新縮放可改變機率損失與閾值判定，同時保留排序。[2–3]

![Illustrative predicted probabilities and observed frequencies for two scores / 兩組教學用預測機率及觀察頻率](calibration-example.svg)

*Figure 1. Hypothetical groups share the same increasing outcome frequencies. One score agrees with these frequencies and the other is more extreme. The group ranking is unchanged. [2–3]*  
*圖 1。假想分組具有同一組遞增的結果頻率。一組分數與頻率相符，另一組分數較極端；各組的排序相同。[2–3]*

For an observed example, N09 plotted per-label reliability for N06 and N08 on the same held-out fold. [Fold-10 reliability diagrams / 第 10 折可靠度圖](../../notebook_figures.md#held-out-calibration--保留測試集校準)  
在實測資料的例子中，N09 比較 N06 與 N08 在同一保留測試折的各標籤可靠度。[第 10 折可靠度圖](../../notebook_figures.md#held-out-calibration--保留測試集校準)

## Paired patient-cluster bootstrap / 成對病人群集自助重抽樣

A paired test comparison uses the same eligible ECGs and ground-truth labels for both outputs. Check unique record keys, matching target order and matching labels. For each replicate, sample as many patient clusters as present in the original set, with replacement. Include every ECG in each sampled cluster, repeating rows when a cluster is sampled twice. Score both arms on exactly those rows, compute the signed difference, and take the 2.5th and 97.5th percentiles of retained differences for a percentile 95% interval. Report how draws with a missing outcome class are treated, the attempts and valid draws, and the random seed. [4,6–7]  
成對比較使用相同的合格心電圖與真實標籤評估兩組輸出。先核對記錄鍵唯一性、標籤順序與標籤內容。每次重抽樣以有放回方式抽取與原資料相同數量的病人群集。每個抽中的群集納入該病人的全部心電圖，同一群集若被重複抽中，其資料列亦會重複。使用完全相同的資料列為兩組計分，再計算有方向的差值；有效差值的第 2.5 與第 97.5 百分位數形成 95% 百分位信賴區間。應記錄缺少某類結果時的處理、嘗試及有效抽樣數，以及亂數種子。[4,6–7]

The project metric weights ECGs within the sampled clusters. Computing one score per patient and giving each patient equal weight would define another estimand. These intervals describe patient-sampling uncertainty given particular frozen systems, and different training seeds, acquisition sites or label definitions could change outcomes. A two-sided interval spanning zero leaves room for both effect directions. An equivalence claim needs a prespecified tolerable difference and a design that can evaluate that margin. [4,6–7]  
本專案指標以抽中群集內的心電圖為計分單位。若改為每人先算一個分數、再給每位病人相同權重，會形成另一種待估目標。這些區間反映特定凍結系統下病人抽樣的不確定性，訓練種子、擷取場域或標籤定義不同時結果可能改變。雙側區間跨零，表示資料容許兩個方向的效果。等效主張需要預先指定可容忍差距，並用可評估該界線的設計。[4,6–7]

## Demographic matching as a sensitivity analysis / 以人口學配對做敏感度分析

A matched set changes the target population. The historical thesis analysis selected one index ECG per patient, formed one-to-one case–control pairs separately for each label, matched recorded sex exactly, and used an age caliper of five years for ordinary ages. The age-300 group was handled separately. Balance can be summarized by an age standardized mean difference, for example the difference in group mean ages divided by the pooled standard deviation. Report case coverage, residual imbalance, pairing rules and the fate of missing values. At 50% case prevalence by design, AP, predictive values and probability losses describe the matched sample. Bootstrap intervals conditional on the selected pairs leave pairing uncertainty outside their scope. [6–8]  
配對集會改變研究對象。論文歷史分析先為每位病人選一筆指標心電圖，再針對各標籤個別形成一對一病例–對照配對。紀錄性別需完全相同，一般年齡的配對卡尺為五年；年齡代碼 300 另行處理。年齡平衡可用標準化平均差摘要，例如兩組平均年齡之差除以合併標準差。應報告病例涵蓋率、殘餘不平衡、配對規則及缺值去向。病例比例依設計為 50%，因此 AP、預測值及機率損失反映的是配對樣本。以已選配對為條件的重抽樣區間，未涵蓋選擇配對本身的不確定性。[6–8]

## References / 參考資料

1. Saito and Rehmsmeier. Precision–recall and ROC in imbalanced data. / 不平衡資料的 PR 與 ROC 評估。[DOI 10.1371/journal.pone.0118432](https://doi.org/10.1371/journal.pone.0118432)
2. Van Calster et al. Calibration assessment in clinical prediction. / 臨床預測模型校準評估。[DOI 10.1186/s12916-019-1466-7](https://doi.org/10.1186/s12916-019-1466-7)
3. Guo et al. Neural network calibration. / 神經網路校準。[ICML proceedings / 會議論文](https://proceedings.mlr.press/v70/guo17a.html)
4. Collins et al. TRIPOD+AI clinical prediction model reporting. / 臨床預測模型報告指引。[DOI 10.1136/bmj-2023-078378](https://doi.org/10.1136/bmj-2023-078378)
5. Scikit-learn metric definitions. / Scikit-learn 指標定義。[Average precision / 平均精確率](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.average_precision_score.html) · [Brier loss / Brier 損失](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.brier_score_loss.html)
6. Project metric code and paired-cohort methods. / 專案計分程式及成對群體方法。[Metric implementation / 指標實作](../../../src/candidate_c/metrics.py) · [Notebook 15 / 第 15 號筆記本](../../notebook15_evidence.md)
7. Efron. The bootstrap. / 自助重抽樣基礎。[DOI 10.1214/aos/1176344552](https://doi.org/10.1214/aos/1176344552)
8. Austin. Balance diagnostics for matched samples. / 配對樣本的平衡診斷。[DOI 10.1002/sim.3697](https://doi.org/10.1002/sim.3697)
