# 5. Reading the thesis results / 閱讀論文結果

[Chapter 4 / 第四章](04-teaching-computers-to-read-ecgs.md) · [General population / 一般讀者](README.md) · [Chapter 6 / 第六章](06-posterior-leads-and-potassium.md) · [Technical chapter / 技術章節](../technicians/07-thesis-results-and-literature.md)

## How to read a score / 怎麼讀模型分數

AUROC describes ranking ability. For one label, imagine drawing one ECG with the annotation and one without it. A higher value means the model more often gives the annotated ECG the higher score. Average precision focuses on how many retrieved records have the label as more positives are retrieved. The Brier score averages squared differences between predictions and 0-or-1 outcomes, so smaller is better. The project first calculated scores for each of five labels, then averaged them. A model can rank records well while giving probabilities that disagree with observed frequencies. [1–3]  
AUROC 描述排序能力。針對一個標籤，可想像抽出一筆有該標註及一筆沒有該標註的心電圖。值越高，代表模型越常給有該標註的心電圖較高分。平均精確率著重在找到越多陽性紀錄的過程中，被找出的紀錄有多少確實帶有該標籤。Brier 分數取預測機率與 0 或 1 結果的平方誤差平均，越小越好。本專案先計算五個標籤各自的指標，再取平均。模型可能排序得很好，給出的機率卻和觀察到的頻率不一致。[1–3]

## What the thesis found / 論文發現了什麼

| Question / 問題 | Result on the evaluated records / 在受評資料上的發現 |
|---|---|
| How did the waveform and spatial systems compare? / 波形模型與空間模型的表現如何？ | On the internal test set of 2,158 ECGs from 1,877 patients, the N06 waveform system had higher macro AUROC and average precision and lower Brier loss. Architecture and input representation both differed. / 內部測試集含 1,877 位病人的 2,158 筆心電圖。N06 波形系統的宏平均 AUROC 與平均精確率較高，Brier 損失較低。兩者的架構與輸入表示均有差異。 |
| Did fixed coloring outperform the matched gray images? / 固定配色是否優於對應的灰階影像？ | The overall differences were small, and all four macro confidence intervals included zero. Establishing equivalence would require a margin chosen in advance and an appropriate design. / 整體差異很小，四項宏平均指標的信賴區間均包含零。若要證明等效，需預先設定可接受差距並採用適當設計。 |
| What do the explanation heat maps show? / 解釋熱圖顯示什麼？ | A separate fold-9 pilot checked how the frozen models responded when selected image regions or color were altered. The quantitative pilot used 15 ECG–label pairs, three per label, and clinical review of the illustrated waveforms is pending. / 另一項第 9 折先導分析改動影像區域或色彩，觀察凍結模型的反應。定量分析含 15 組心電圖與標籤配對，每類三組，圖例波形的臨床複核仍待完成。 |

Table sources / 表格來源 [3–4].

![Paired differences and confidence intervals for waveform versus spatial systems / 波形系統與空間系統的成對差值與信賴區間](../../figures/n09-fold10-paired-differences.png)

*Figure 1. Dots mark N06 minus N08. The horizontal bars show the 95% intervals estimated by resampling patients. Positive differences favor N06 for the two ranking measures. The negative Brier difference also favors N06 because lower loss is better. [3]*  
*圖 1。圓點為 N06 減 N08 的差值，橫線是用病人重抽樣估計的 95% 信賴區間。兩項排序指標的正差值代表 N06 較佳；Brier 分數越低越好，其負差值同樣有利於 N06。[3]*

## Three questions to ask about any AI result / 看任何 AI 結果時可提出的三個問題

1. Who was tested? The thesis examined a held-out group from the same dataset. Performance at another hospital needs separate testing. [3,5]  
   測試對象是誰？論文使用同一資料集內保留的一組病人。其他醫院的表現需要另行測試。[3,5]
2. What counted as a correct answer? The classification target was agreement with five ECG annotation groups. A clinical question needs its own reference evidence. [3,5]  
   怎樣才算答對？本分類任務評估與五類心電圖標註的符合程度。每一項臨床問題都需要各自的參考證據。[3,5]
3. What did the heat map measure? In this pilot it indicated image regions linked to a model's score. Judging whether a highlighted region is a clinically meaningful finding requires review of the waveform and context. [4,6]  
   熱圖量的是什麼？在這項先導分析中，它顯示與模型分數有關的影像區域。若要判斷該處是否有臨床意義，仍需複核波形與情境。[4,6]

## References / 參考資料

1. Saito and Rehmsmeier. Precision–recall and ROC evaluation. / 精確率–召回率與 ROC 評估。[DOI 10.1371/journal.pone.0118432](https://doi.org/10.1371/journal.pone.0118432)
2. Van Calster et al. Calibration of prediction models. / 預測模型的校準。[DOI 10.1186/s12916-019-1466-7](https://doi.org/10.1186/s12916-019-1466-7)
3. Thesis results and resampling methods. / 論文結果與重抽樣方法。[Notebook 15 evidence / N15 證據整合](../../notebook15_evidence.md)
4. Fold-9 explanation pilot and examples. / 第 9 折解釋先導分析與圖例。[Notebook 14 / 第 14 號筆記本](../../notebook14_xai.md)
5. Collins et al. TRIPOD+AI reporting guidance. / 臨床預測模型研究報告指引。[DOI 10.1136/bmj-2023-078378](https://doi.org/10.1136/bmj-2023-078378)
6. Gliner et al. An ECG model interpretability study with clinical reviewers. / 納入臨床複核人員的心電圖模型可解釋性研究。[DOI 10.1038/s41746-025-01467-8](https://doi.org/10.1038/s41746-025-01467-8)
