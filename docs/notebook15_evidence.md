# Notebook 15 — Evidence synthesis and reproducibility
# 第 15 號筆記本：證據整合與可重現性

> **Micro-QC 06–07:** The bounded historical match search is closed with limitations: the prediction candidates and handoff are fingerprinted, but original ordered pairs and matching implementation remain unrecovered. N09 Mac/Kaggle bytes differ; N15 bytes match. Primary full-cohort and Candidate C saved-prediction recalculations are unchanged. N14 aggregate reconciliation is now 390/390; its corrected figure has a verified fingerprint, but V4 region notes and clinical morphology remain pending. [Consolidated closeout](micro_qc_20261231.md).  
> **Micro-QC 06–07：** 限定歷史配對搜尋帶限制結案：候選預測及交接報告均有指紋，但未取得原始有序配對及配對實作。N09 本機／Kaggle 位元組不同；N15 相同。主要完整族群及 Candidate C 保存預測重算結果不變。N14 彙總核對現為 390/390；修正圖已有校驗指紋，但 V4 區域註記及臨床形態仍待完成。[整合結案](micro_qc_20261231.md)。

> **31 December 2026 — calibration QC:** N06 minus N08 is a historical complete-pipeline comparison, including differing preprocessing/storage pathways, architectures and representations. Saved-prediction reproduction does not establish correct physical input calibration. Candidate C gray-minus-color results are likewise retained with their cache-provenance limitation. [Scope and dependency matrix](calibration_provenance_qc.md).  
> **2026 年 12 月 31 日 — 校準品管：** N06 減 N08 為歷史完整流程比較，包含不同前處理／儲存途徑、架構及表示方式。保存預測重算不證明實體輸入校準正確。Candidate C 灰階減彩色結果亦在其快取來源限制下保留。 [範圍與相依性矩陣](calibration_provenance_qc.md)。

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

Notebook 09 also plotted the observed positive proportions and mean predicted probabilities by bin for the same test predictions. [Fold-10 reliability diagrams / 第 10 折可靠度圖](notebook_figures.md#held-out-calibration--保留測試集校準)  
第 9 號筆記本亦使用同一組測試集預測，繪出各機率區間的觀察陽性比例與平均預測機率。[第 10 折可靠度圖](notebook_figures.md#held-out-calibration--保留測試集校準)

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

The recalculation reproduced 5,000 valid AUROC/AP draws in 5,000 attempts and completed the separate 5,000-draw Brier analysis. It ran in Python 3.12.16 with NumPy 2.3.5, pandas 2.2.3 and scikit-learn 1.8.0. The verification covers the full-cohort comparison from saved predictions. The historical demographic-matched analysis is summarized below.  
重算重現了 AUROC 與 AP 的 5,000 次有效抽樣（共嘗試 5,000 次），並完成另一組 5,000 次抽樣的 Brier 分析。執行環境為 Python 3.12.16、NumPy 2.3.5、pandas 2.2.3 與 scikit-learn 1.8.0。此次驗證涵蓋使用封存預測檔的完整 cohort 比較；歷史人口學配對分析摘要如下。

| Input / 輸入 | Recalculation SHA-256 / 重算檔案 SHA-256 |
|---|---|
| Frozen supervised split / 凍結監督式切分 | `935cbe9c3f51fcc664e816e4703062839a0bc46fc16882dc6a5049c0c43738ae` |
| N06 predictions / N06 預測 | `57c630782b5139e53976da09b0439b2286d330119e29fc61727c834b650b3afb` |
| N08 predictions / N08 預測 | `7661c1559aa94bfd27fae73198c4344891fb6fde9de5c19c672ce5f9d5315365` |

SHA-256 of the mounted N09 notebook / 已掛載 N09 筆記本的 SHA-256

`b771b3bbc49efc9f2d9cc2bf871378f43ffad7753569eda205ed0c45927f83e5`

## Historical demographic-matched sensitivity analysis / 歷史人口學配對敏感度分析

### Reported methods / 交接報告所載方法

According to the historical matching handoff, the analysis selected the earliest eligible fold-10 ECG per patient. When recording dates tied, it selected the ECG with the lowest ID.  
依歷史配對分析交接報告，分析為每位病人選取第 10 折最早符合納入條件的心電圖。若記錄日期相同，則選取心電圖 ID 最小者。

The handoff describes separate 1:1 samples for each diagnostic label, with exact sex matching, a maximum five-year gap for ordinary ages, and matching records coded with age 300 only to others in the same category. Patients were used at most once within each label.  
交接報告記載各診斷標籤分別建立一比一配對樣本，性別須完全相同，一般年齡的差距最多為五年，年齡編碼為 300 的紀錄僅與同類紀錄配對。同一病人在各標籤內最多使用一次。

### Reported balance and results / 交接報告所載平衡與結果

| Label / 標籤 | Pairs / 配對數 | Case coverage / 病例涵蓋率 | Ordinary-age SMD, case minus control / 一般年齡標準化平均差（病例減對照） |
|---|---:|---:|---:|
| NORM | 638 | 73.5% | −0.155 |
| MI | 453 | 99.8% | +0.005 |
| STTC | 434 | 98.9% | 0.000 |
| CD | 415 | 99.8% | −0.002 |
| HYP | 228 | 99.6% | 0.000 |

Among ordinary-age pairs, the reported age standardized mean difference ranged from −0.155 to +0.005. NORM retained 638 of 868 cases and had the largest residual age imbalance. The handoff provides post-matching balance statistics.  
在一般年齡的配對中，交接報告所列年齡標準化平均差介於 −0.155 至 +0.005。NORM 的 868 例中有 638 例成功配對，配對後的年齡不平衡也最大。交接報告提供的是配對後的平衡統計。

All reported N08-minus-N06 point estimates favored N06. Nominal 95% intervals excluded zero for NORM AUROC, average precision and BCE, and for CD AUROC. The N07 grayscale-minus-age-color contrast varied by label and metric. Grayscale had higher reported AUROC and average precision for NORM, MI and CD. Age-color had lower BCE for CD.  
以 N08 減 N06 表示時，所有報告中的點估計皆較有利於 N06。NORM 的 AUROC、平均精確率及 BCE，以及 CD 的 AUROC，其名目 95% 信賴區間皆未涵蓋零。N07 灰階減年齡著色的比較結果隨標籤與指標而異。灰階在 NORM、MI 與 CD 的 AUROC 及平均精確率較高；CD 的 BCE 則以年齡著色較低。

### Interpretation and verification / 解讀與驗證狀態

These post hoc estimates apply to label-specific samples with 50% case prevalence. The reported bootstrap intervals condition on the selected pairs and are unadjusted across labels and metrics. The full fold-10 cohort remains the primary comparison.  
這些事後估計值適用於各標籤個別建立、病例比例為 50% 的樣本。報告中的自助重抽樣區間以既定配對為條件，未針對跨標籤及跨指標的多重比較進行校正。完整的第 10 折 cohort 仍為主要比較。

The cohort totals, unmatched counts and coverage percentages reconcile in the handoff. Historical pair assignments, cross-contrast reuse, tie resolution, and minimum-total-age-gap optimality still require source verification. The historical matched estimates and intervals have yet to be independently recalculated.  
交接報告中的 cohort 總數、未配對筆數及涵蓋率相互一致。歷史配對的個別分派、跨比較組別是否沿用相同配對、平手處理及總年齡差是否達到最小，仍需原始資料驗證。歷史配對分析的估計值及區間尚未獨立重算。

## Candidate C saved-prediction recalculation / Candidate C 封存預測重算

Notebook 15 independently recalculated the N11 Candidate C comparison evaluated in N12 version 9. Both prediction files matched the evaluation manifest's byte sizes and SHA-256 digests. The frozen split digest matched, both files aligned by ECG ID and target-row ID, and the patient-separation check passed for 2,158 ECGs from 1,877 patients.  
第 15 號筆記本獨立重算 N12 第 9 版所執行的 N11 Candidate C 比較。兩份預測檔的大小與 SHA-256 均符合評估清單。凍結切分雜湊值相符，兩份檔案均依心電圖 ID 與標籤列 ID 對齊，並通過 1,877 位病人共 2,158 筆心電圖的病人切分檢查。

| Macro metric / 宏平均指標 | Color / 彩色 | Luminance gray / 亮度灰階 | Gray − color / 灰階減彩色 | 95% CI / 95% 信賴區間 |
|---|---:|---:|---:|---:|
| AUROC | 0.912743 | 0.912954 | +0.000211 | [−0.003078, +0.003544] |
| Average precision / 平均精確率 | 0.781206 | 0.782174 | +0.000967 | [−0.006181, +0.008086] |
| BCE / 二元交叉熵 | 0.292443 | 0.294673 | +0.002230 | [−0.003764, +0.007522] |
| Brier score / Brier 分數 | 0.089139 | 0.089153 | +0.000014 | [−0.001746, +0.001740] |

All 24 rows and 120 numeric fields matched the saved N12 result at its stored precision. The maximum absolute difference was 4.92 × 10⁻¹⁰. The CPU rerun used seed 20261020 and yielded 2,000 valid paired patient-cluster draws in 2,000 attempts, with 95% percentile intervals. The historical manifest records 2,000 requested and valid draws. The attempted-draw count for the historical execution remains unverified.  
24 列結果及 120 個數值欄位皆與 N12 封存輸出的儲存精度相符，最大絕對差為 4.92 × 10⁻¹⁰。CPU 重算使用種子 20261020，2,000 次嘗試均為有效的成對病人群集重抽樣，並採百分位法計算 95% 信賴區間。歷史清單記載要求與有效抽樣次數皆為 2,000，歷史執行的實際嘗試次數仍未驗證。

All macro intervals span zero. The comparison detected no clear overall advantage, and equivalence remains unestablished. STTC BCE was higher for gray by 0.010484 (nominal 95% CI +0.001090 to +0.019819). This was an exploratory comparison with an unadjusted interval. The original training-cache manifest remains unrecovered.  
所有宏平均信賴區間均涵蓋零。本比較未偵測到明確整體優勢，等效性仍未建立。灰階組的 STTC BCE 高出 0.010484（名目 95% 信賴區間 +0.001090 至 +0.019819）。此為探索性比較，信賴區間未作多重比較校正。原始訓練快取清單仍未尋回。

[Candidate C methods and published aggregate figure / Candidate C 方法與公開彙總圖](candidate_c_qc.md)

## N12–N14 synthesis / 第 12 至 14 號筆記本整合

**N12 posterior-lead QC.** The original annotation ledger has 38 unique records, all marked reviewed and retained. All 38 were independently aligned to the frozen split. The ledger attributes 32 entries to a ChatGPT source-only visual pass and records no separate reviewer attribution for six earlier entries. Individual review dates are absent. Source-to-derived visibility was unclear in all 38, and waveform agreement with measured V7–V9 and downstream clinical diagnostic validity remain unestablished.  
**N12 後胸導程品管。** 原始註記表含 38 筆不重複紀錄，皆標記為已審查並保留，且均已獨立核對至凍結切分。表中 32 筆註記歸於 ChatGPT 僅檢視來源波形的視覺審查，較早的六筆無另列審查者。表中無個別審查日期。38 筆的來源與衍生波形可見性均記為不明，與實測 V7–V9 的波形一致性及下游臨床診斷效度均尚未建立。

**N12 cohort counts.** A subsequent audit matched 21,799 source ECGs to the original N03 QC decisions, confirmed ECG 12722 as the only signal-QC exclusion and reapplied the N06 label rule. All 411 ECGs outside the five-target task lacked a mapped diagnostic superclass. The resulting 21,387 ECG IDs and all five labels matched the frozen split. Raw age=300 occurred 293 times in the source and preprocessing-ready sets and 285 times in the supervised set. [Cohort audit and input hashes](preprocessing.md#archive-reconciliation--封存紀錄核對)  
**N12 分析群體計數。** 後續稽核將 21,799 筆來源心電圖與 N03 原始品管決策核對，確認 ECG 12722 為唯一訊號品管排除，並重跑 N06 標籤規則。五大類別任務之外的 411 筆皆無可映射的診斷大類。所得 21,387 筆 ECG ID 與所有五項標籤均符合凍結切分。原始年齡編碼為 300 的筆數在來源及前處理後集合皆為 293 筆，監督式分析集合為 285 筆。[研究族群稽核及輸入檔雜湊](preprocessing.md#archive-reconciliation--封存紀錄核對)

**N13 Georgia feasibility.** The historical backup log records saved feasibility artifacts and three checksum matches. Project documentation reports 10,344 ECGs and a provisional diagnosis crosswalk. Confirmed negatives remain unresolved. The records reviewed for Notebook 15 provide feasibility evidence, with no external performance estimates reported.  
**N13 Georgia 可行性。** 歷史備份紀錄顯示可行性產物已保存，且三項校驗碼相符。專案文件記載 10,344 筆心電圖及暫定的診斷對照表。陰性病例的判定仍待確認。第 15 號筆記本審查的紀錄提供可行性證據，目前無外部效能估計。

**N14 exploratory XAI.** The Version 4 export documents full fold-9 probability parity within tolerance and completion of 15 quantitative and three illustration pairs. It shows the regenerated waveform-plus-Grad-CAM panel. Its visual notes were carried forward for confirmation against that PNG. Clinical morphology adjudication and final figure-package checksum confirmation remain pending.  
**N14 探索性可解釋 AI 分析。** 第 4 版匯出檔記載第 9 折全體機率重現結果均在容許範圍內，並完成 15 組量化配對與 3 組圖例配對。匯出檔顯示重新產生的波形與 Grad-CAM 疊圖。其視覺註記沿用前次版本，待對照該 PNG 確認。臨床形態判讀及最終圖組包的校驗碼確認仍待完成。

[N12 posterior-lead QC record / N12 後胸導程品管紀錄](notebook12_qc.md) · [N14 pilot / N14 先導分析](notebook14_xai.md)

## N16 development-validation addendum / N16 開發驗證增補

N16 v4 compared six ECG encodings on PTB-XL fold 9, comprising 2,146 ECGs from 1,917 patients. Fold 9 was used for checkpoint selection and evaluation. These development estimates are presented separately from the historical held-out internal test results above.  
N16 第 4 版於 PTB-XL 第 9 折比較六種心電圖編碼，共納入 1,917 位病人的 2,146 份心電圖。第 9 折用於選取權重及評估。本節開發階段估計值與前述既有保留內部測試結果分開呈現。

| Frozen contrast / 凍結比較 | Fold-9 macro AUROC difference / 第 9 折宏平均 AUROC 差異 | Nominal paired 95% CI / 名目成對 95% 信賴區間 |
|---|---:|---:|
| D1−D0 physiological color vs grayscale / 生理著色與灰階 | +0.005921 | [+0.002925, +0.008930] |
| D1−D5 aligned vs displaced physiological color / 對齊與移位生理著色 | +0.005319 | [+0.002238, +0.008582] |

The paired patient-cluster intervals are unadjusted and conditional on one fitted training seed. D1−D5 motivates further study of placement under the implemented displacement control. Clinical delineation validity and independent performance remain unresolved.  
成對病人叢集區間未經多重比較調整，且以單一訓練種子所得模型為條件。D1−D5 支持在此移位對照下進一步研究著色位置。臨床分段效度與獨立評估表現仍待釐清。

[Full N16 results, six frozen contrasts and published figures / N16 完整結果、六項凍結比較及公開圖表](https://github.com/kha-collab/My-master-thesis/blob/d4e3bed94d7ad16ad53aeb0ab7fec31974d12e7a/docs/notebook16_physiological_coloring.md)

N16 designates physiological ECG coloring. Potassium estimation is a separate future research direction.  
N16 指心電圖生理著色。血鉀估測是獨立的後續研究方向。

## Literature and offline writing / 文獻與離線寫作

The focused literature comparison distinguishes the original PTB-XL waveform benchmark, demographic information encoded through coloring, fixed lead coloring in Candidate C, and clinically informed QT pseudocoloring in a related preprint. Differences in tasks, datasets, inputs and metrics limit cross-study comparisons.  
核心文獻比較區分原始 PTB-XL 波形基準、以著色加入人口學資訊、Candidate C 的固定導程配色，以及相關預印本中依臨床知識設計的 QT 偽彩色。任務、資料、輸入與指標的差異限制跨研究比較。

[Bilingual comparison tables / 雙語文獻比較表](thesis_comparisons.md) · [Strodthoff et al. benchmark / 基準研究](https://doi.org/10.1109/JBHI.2020.3022989) · [Chen et al. demographic coloring / 人口學著色研究](https://doi.org/10.1016/j.artmed.2024.102809) · [Hutchinson et al. QT preprint / QT 預印本](https://arxiv.org/abs/2611.09971)

Notebook 15 v1 passed a OneDrive download and SHA-256 round-trip check for the notebook and its embedded outputs. A draft v2 offline writing package passed fresh-folder extraction, manifest checking and figure regeneration in the working environment. Saving Kaggle v2 and verifying a disconnected restore on the travel device remain pending.  
第 15 號筆記本 v1 已通過 OneDrive 重新下載與 SHA-256 核對，確認筆記本及內嵌輸出可還原。v2 離線寫作資料包初稿已於工作環境通過新資料夾解壓縮、清單校驗及圖表重建。仍待儲存 Kaggle v2，並於旅行裝置離線還原驗證。
