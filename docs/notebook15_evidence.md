# Notebook 15 — N09 evidence synthesis and reproducibility
# 第 15 號筆記本：N09 證據整合與可重現性

## Primary comparison / 主要比較

The held-out PTB-XL fold-10 evaluation included 2,158 ECGs from 1,877 patients. N06 was the 1D waveform baseline and N08 was the SpatialLeadTimeCNN system.  
PTB-XL 保留測試集第 10 折納入 1,877 位病人的 2,158 筆心電圖。N06 為一維波形基準模型，N08 為 SpatialLeadTimeCNN 系統。

| Macro metric / 宏平均指標 | N06 | N08 | N06 − N08 | 95% CI / 95% 信賴區間 |
|---|---:|---:|---:|---:|
| AUROC / ROC 曲線下面積 | 0.932798 | 0.926166 | +0.006632 | [+0.003173, +0.010070] |
| Average precision / 平均精確率 | 0.835431 | 0.825882 | +0.009549 | [+0.002117, +0.016886] |
| Brier score / Brier 分數 | 0.078989 | 0.081641 | −0.002652 | [−0.004705, −0.000576] |

The table preserves the precision printed in N09. Paired differences were calculated before rounding the individual model estimates.  
表格保留 N09 輸出的精度。成對差值在各模型估計值四捨五入前計算。

![Paired fold-10 differences and confidence intervals / 第 10 折成對差值與信賴區間](figures/n09-fold10-paired-differences.png)

**Figure 1.** Points show N06 minus N08. Horizontal bars indicate paired 95% patient-cluster bootstrap percentile intervals.  
**圖 1。** 各點為 N06 減 N08 的差值。橫線表示以病人為群集、採成對自助重抽樣百分位法估計的 95% 信賴區間。

## Bootstrap methods / 自助重抽樣方法

The archived code aligned predictions by ECG ID and checked label agreement for NORM, MI, STTC, CD and HYP. Each replicate sampled 1,877 patient clusters with replacement and retained all ECGs from each sampled cluster. Both models were scored on the same sampled rows.  
封存程式依心電圖 ID 對齊兩組預測，並核對 NORM、MI、STTC、CD、HYP 的標籤一致性。每次從 1,877 個病人群集中進行有放回抽樣，每個抽中的群集均保留該病人的全部心電圖。兩個模型使用相同的抽樣資料列計分。

| Analysis / 分析 | N09 cell / 儲存格 | Seed / 亂數種子 | Attempts / 嘗試次數 | Included draws / 納入次數 |
|---|---|---:|---:|---:|
| AUROC and AP / AUROC 與 AP | Index 19, execution 28 / 索引 19、執行序號 28 | 20261010 | 5,000 | 5,000 |
| Brier score / Brier 分數 | Index 21, execution 30 / 索引 21、執行序號 30 | 20261011 | 5,000 | 5,000 |

AUROC and AP shared bootstrap draws. The code would discard a draw if any label had only one outcome class. All 5,000 attempts were retained.  
AUROC 與 AP 共用相同的重抽樣結果。若任一標籤在某次抽樣中只有單一結果類別，程式會捨棄該次抽樣。本次 5,000 次抽樣皆符合條件。

Brier used a separately seeded bootstrap with no class-presence filter. The macro Brier score was the mean of the five label-specific mean squared probability errors. Both analyses used the 2.5th and 97.5th percentiles of the paired differences.  
Brier 分數使用不同的亂數種子進行重抽樣，抽樣時不依類別是否出現進行篩選。宏平均 Brier 分數為五項標籤各自的機率均方誤差之平均值。兩項分析均使用成對差值的第 2.5 與第 97.5 百分位數計算區間。

## Interpretation and evidence status / 解讀與證據狀態

N06 had higher AUROC and average precision and a lower Brier score on this cohort. The comparison evaluates two systems that differ in architecture and input representation.  
在此 cohort，N06 的 AUROC 與平均精確率較高，Brier 分數較低。此比較評估的是架構與輸入表示皆不同的兩個系統。

The full cohort was the primary analysis. The demographic-matched analyses were post hoc sensitivity analyses. The reported intervals quantify patient-sampling uncertainty for the evaluated models.  
完整 cohort 為主要分析。人口學配對分析屬於事後敏感度分析。此處的區間反映受評模型在病人抽樣下的不確定性。

The N06–N08 full-cohort comparison was independently recalculated from the archived predictions. The frozen split SHA-256 matched, the predictions aligned with the ECG IDs and labels, and test patients were absent from the other splits. All nine displayed point-estimate values and all six interval endpoints agreed with the archived N09 output at six decimal places.  
已使用封存的預測檔獨立重算 N06–N08 的完整 cohort 比較。凍結切分的 SHA-256 相符，預測檔與心電圖 ID 及標籤對齊，測試集病人未出現在其他切分中。九項表列點估計值及六個信賴區間端點均與 N09 封存輸出相符至小數點後六位。

The recalculation reproduced 5,000 valid AUROC/AP draws in 5,000 attempts and completed the separate 5,000-draw Brier analysis. It ran in Python 3.12.16 with NumPy 2.3.5, pandas 2.2.3 and scikit-learn 1.8.0. The verification covers the full-cohort comparison from saved predictions. Review of the demographic-matched analysis is pending.  
重算重現了 AUROC 與 AP 的 5,000 次有效抽樣（共嘗試 5,000 次），並完成另一組 5,000 次抽樣的 Brier 分析。執行環境為 Python 3.12.16、NumPy 2.3.5、pandas 2.2.3 與 scikit-learn 1.8.0。此次驗證涵蓋使用封存預測檔的完整 cohort 比較；人口學配對分析仍待核對。

| Input / 輸入 | Recalculation SHA-256 / 重算檔案 SHA-256 |
|---|---|
| Frozen supervised split / 凍結監督式切分 | `935cbe9c3f51fcc664e816e4703062839a0bc46fc16882dc6a5049c0c43738ae` |
| N06 predictions / N06 預測 | `57c630782b5139e53976da09b0439b2286d330119e29fc61727c834b650b3afb` |
| N08 predictions / N08 預測 | `7661c1559aa94bfd27fae73198c4344891fb6fde9de5c19c672ce5f9d5315365` |

SHA-256 of the mounted N09 notebook / 已掛載 N09 筆記本的 SHA-256

`b771b3bbc49efc9f2d9cc2bf871378f43ffad7753569eda205ed0c45927f83e5`
