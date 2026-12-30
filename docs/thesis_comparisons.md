# Thesis results and literature comparisons / 論文結果與文獻比較

> **31 December 2026 — calibration QC:** Interpret N06/N08 as a complete-pipeline comparison with calibration-provenance limitations, not a controlled representation-only comparison. Historical results and literature task boundaries remain unchanged. [Scope and dependency matrix](calibration_provenance_qc.md).  
> **2026 年 12 月 31 日 — 校準品管：** N06/N08 應解讀為具校準來源限制之完整流程比較，非僅表示方式之控制比較。歷史結果及文獻任務界線不變。 [範圍與相依性矩陣](calibration_provenance_qc.md)。

[Project overview / 專案總覽](../README.md) · [N15 evidence synthesis / N15 證據整合](notebook15_evidence.md) · [Clinical validation plan / 臨床驗證規劃](clinical_validation_plan.md)

The tables compare the task, inputs, evaluation cohort and outcome before comparing numerical results. A reported score is tied to the study and evaluation that produced it.  
下表先比較任務、輸入、評估族群與結果指標，再比較數值。各項分數均對應其原始研究與評估方式。

## 1. Thesis classification results / 本論文分類結果

The primary test cohort was PTB-XL v1.0.3 fold 10, with 2,158 ECGs from 1,877 patients. The N09 and Candidate C contrasts were independently recalculated from saved predictions in N15.  
主要測試族群為 PTB-XL v1.0.3 第 10 折，包含 1,877 位病人的 2,158 筆心電圖。N15 以封存預測檔獨立重算 N09 與 Candidate C 的成對比較。

| Experiment / 實驗 | Input / 輸入 | Macro AUROC / 宏平均 AUROC | Macro AP / 宏平均精確率 | Evidence / 證據 |
|---|---|---:|---:|---|
| N06 waveform baseline / 波形基準 | Standard 12-lead waveform / 標準十二導程波形 | 0.932798 | 0.835431 | N09, recalculated in N15 / N09，由 N15 重算 |
| N08 spatial model / 空間模型 | Waveform with lead-view coordinates / 波形與導程視角座標 | 0.926166 | 0.825882 | N09, recalculated in N15 / N09，由 N15 重算 |
| N07 age-color / 年齡著色 | Images with age encoded in color / 以顏色編碼年齡的影像 | 0.878209 | 0.721446 | Historical fold-10 point estimates / 歷史第 10 折點估計 |
| N07 grayscale / 灰階 | Grayscale image control / 灰階影像對照 | 0.883378 | 0.731688 | Historical fold-10 point estimates / 歷史第 10 折點估計 |
| N11 Candidate C color / 彩色 | ECG image with a fixed palette assigned to leads / 各導程採固定配色的心電圖影像 | 0.912743 | 0.781206 | N12 v9, recalculated in N15 / N12 第 9 版，由 N15 重算 |
| N11 Candidate C luminance grayscale / 亮度灰階 | Same rendering geometry and three copies of the PIL L plane / 相同繪圖幾何，將 PIL L 平面複製至三個通道 | 0.912954 | 0.782174 | N12 v9, recalculated in N15 / N12 第 9 版，由 N15 重算 |

**N06 minus N08** compares systems that differ in architecture and representation. The paired 95% intervals favored N06 for macro AUROC, AP and Brier score on this cohort.  
**N06 減 N08** 比較的是架構與輸入表示皆不同的兩套系統。在此族群中，宏平均 AUROC、平均精確率及 Brier 分數的成對 95% 信賴區間均較有利於 N06。

**Candidate C grayscale minus color** showed no clear overall advantage. All four macro intervals included zero, and equivalence remains unestablished. The higher grayscale STTC BCE is exploratory and its interval is unadjusted.  
**Candidate C 灰階減彩色** 未顯示明確整體優勢。四項宏平均指標的信賴區間均包含零，等效性尚未建立。灰階組較高的 STTC 二元交叉熵屬探索性結果，其信賴區間未經多重比較校正。

The historical demographic-matched analysis is a secondary sensitivity analysis. Each label's matched sample contains 50% cases by design. NORM case coverage was 73.5%, with residual ordinary-age imbalance (case-minus-control SMD −0.155). The original ordered pair ledger is unavailable, so the historical matched contrasts remain attributed to their handoff.  
歷史人口學配對分析屬次要敏感度分析。每個標籤各自建立的配對樣本中，病例占 50%。NORM 病例涵蓋率為 73.5%，一般年齡仍有殘留不平衡（病例減對照的標準化平均差為 −0.155）。原始有序配對清單尚未尋回，故歷史配對比較仍依交接報告引述。

[Paired intervals, subtraction directions and provenance / 成對信賴區間、相減方向及資料來源](notebook15_evidence.md)

### Separate development-validation experiment: N16 / 獨立列出的開發驗證實驗：N16

N16 compared six ECG representations on fold 9, which was used for selection of the lowest validation BCE checkpoint. Physiological color D1 achieved macro AUROC 0.915626; the matched differences were D1−D0 +0.005921 (95% CI +0.002925 to +0.008930) and D1−D5 +0.005319 (+0.002238 to +0.008582), from 2,000 paired patient-cluster draws. These are unadjusted estimates for one training seed. No N16 fold-10 evaluation was performed; do not directly rank this result against the held-out test table above.  
N16 於第 9 折比較六種 ECG 表示，並以該驗證集選擇 BCE 最低的檢查點。生理著色 D1 的宏平均 AUROC 為 0.915626；D1−D0 成對差異 +0.005921（95% 信賴區間 +0.002925 至 +0.008930），D1−D5 +0.005319（+0.002238 至 +0.008582），以 2,000 次成對病人群集抽樣估計。以上為單一訓練種子且未校正的估計。N16 未進行第 10 折評估，不應與上列保留測試表直接排名。

[Full N16 protocol, figures and uncertainty / N16 完整流程、圖表及不確定性](notebook16_physiological_coloring.md)

## 2. Waveforms and image representations in the literature / 文獻中的波形與影像表示

| Study / 研究 | Task and evaluation / 任務與評估 | Benchmark or contrast / 基準或比較 | Comparison boundary / 比較界線 |
|---|---|---|---|
| [Strodthoff et al. (2021), Table II](https://doi.org/10.1109/JBHI.2020.3022989) | Diagnostic superclasses, original PTB-XL release, internal test / 原始 PTB-XL 版本的診斷大類內部測試 | Waveform macro AUROC: ResNet1D-Wang **0.930**, XResNet1D101 **0.928**, ensemble **0.934** / 波形模型宏平均 AUROC 分別為 **0.930**、**0.928**、**0.934** | Use the superclass column. Original release, pipeline and models differ. Fmax and AP are distinct. / 採用診斷大類欄位。原始資料版本、處理流程與模型皆有差異，Fmax 與平均精確率是不同指標。 |
| [Chen et al. (2024), Table 5](https://doi.org/10.1016/j.artmed.2024.102809) | Selected PTB-XL subset of 14,967 ECGs from 13,555 patients. Three subsets contain 10,476 train, 2,246 validation and 2,245 test ECGs. / 選取 13,555 位病人的 14,967 筆 PTB-XL 心電圖，訓練、驗證及測試分別為 10,476、2,246、2,245 筆。 | Five-class Xception AUC **0.854** uncolored, **0.876** age-only HSV, **0.907** 12-feature HSV / 五類 Xception 的未著色、僅年齡 HSV、12 特徵 HSV 組 AUC 分別為 **0.854**、**0.876**、**0.907**。 | The 12 features include four personal or physical measurements and eight ECG-derived features. Patient disjointness and uncertainty for these contrasts were unverified in this review. / 12 項特徵包含四項個人或身體量測資訊及八項心電圖衍生特徵。本次審查未核實切分是否在病人層級互斥，也未核實這些差值的不確定性。 |
| [Yanık (2026)](https://doi.org/10.3390/biomimetics11100744) | Five-superclass multilabel classification on PTB-XL v1.0.3, using 100 Hz waveforms / 採用 100 Hz 波形，在 PTB-XL v1.0.3 進行五大類別的多標籤分類 | Fold-10 macro AUROC **0.9225** adaptive policy, **0.9231** best fixed band-pass / 第 10 折宏平均 AUROC 為自適應策略 **0.9225**、最佳固定帶通 **0.9231**。 | Cohort eligibility and preprocessing differ. The study gives context for fixed-pipeline and robustness comparisons. / 納入條件與前處理不同，可作為固定流程及穩健性比較的背景。 |
| [Hutchinson et al. (2026), preprint v1, Table I](https://arxiv.org/abs/2611.09971v1) | Binary QT-nomogram risk in lead-II heartbeat images, with 873 participants at the first UK Biobank visit and 168 at follow-up / 以第二導程心搏影像進行 QT 列線圖風險二元分類，UK Biobank 首次評估 873 人、追蹤評估 168 人。 | QT-region pseudocolor versus monochrome AUROC **0.903 / 0.719** and **0.914 / 0.720** across visits / QT 區域偽彩色與單色組 AUROC 在兩次評估分別為 **0.903／0.719** 與 **0.914／0.720**。 | Visits overlap in participants. The target, unit of analysis and color encoding differ from Candidate C. / 兩次評估的參與者部分重疊，研究目標、分析單位及顏色編碼均與 Candidate C 不同。 |

**Label note.** Chen et al.'s Table 5 footnote gives the MI and CD abbreviations in reverse. In this thesis, MI denotes myocardial infarction and CD denotes conduction disturbance, in line with the [PTB-XL release](https://physionet.org/content/ptb-xl/1.0.3/) and mapping dictionary.  
**標籤說明。** Chen 等人的表 5 註腳將 MI 與 CD 的縮寫對調。本論文依 [PTB-XL 發行版本](https://physionet.org/content/ptb-xl/1.0.3/)及對應字典，將 MI 定義為心肌梗塞、CD 定義為傳導異常。

The three coloring approaches expose different information to the model. N07 encodes age, Candidate C uses fixed lead colors, and QT-region pseudocoloring marks a waveform region selected for a specific task. The N14 analysis asks how the trained Candidate C models respond to targeted image edits.  
這三種著色方法提供給模型的資訊不同。N07 編碼年齡，Candidate C 使用固定導程配色，QT 區域偽彩色則標記特定任務所關注的波形區域。N14 分析的是已訓練 Candidate C 模型對特定影像修改的反應。

## 3. External validation and clinical reference examples / 外部驗證與臨床參考實例

| Study or project / 研究或專案 | What was evaluated / 評估內容 | What it contributes / 對本論文的用途 |
|---|---|---|
| [Tassaddiq et al. (2026)](https://doi.org/10.3390/diagnostics16172781) | Frozen five-superclass waveform model tested on 15,931 Ningbo ECGs with reported macro AUROC **0.8885**, versus **0.9083** on its internal PTB-XL test. / 使用凍結的五類波形模型評估 15,931 筆寧波心電圖，文中宏平均 AUROC 為 **0.8885**，其 PTB-XL 內部測試為 **0.9083**。 | A precedent for frozen external scoring and structured label mapping. The reported estimates are specific to that model and cohort. / 可作為凍結模型外部計分及結構化標籤映射的範例，數值適用於該模型與研究族群。 |
| [Aydın et al. (2026)](https://doi.org/10.3390/diagnostics16132061) | In a healthy-versus-MI task, the best observed strict source-only balanced accuracy was **0.580** hospital-to-PTB-XL and **0.632** PTB-XL-to-hospital. / 在健康對心肌梗塞的任務中，僅使用來源資料訓練時，跨域最高平衡準確率為醫院至 PTB-XL **0.580**、PTB-XL 至醫院 **0.632**。 | Documents transfer-direction sensitivity in a different binary task. Balanced accuracy and macro AUROC answer different questions. / 說明不同二元分類任務可能對移轉方向敏感。平衡準確率與宏平均 AUROC 的解讀有別。 |
| [Gliner et al. (2025)](https://doi.org/10.1038/s41746-025-01467-8) | Jacobian-based assessment of ECG-image explanations included clinical reference interpretations by three electrophysiologists. / 採用雅可比矩陣評估心電圖影像解釋，並納入三位心臟電生理專家的參考判讀。 | A precedent for structured clinical review of explanations. Clinical morphology review remains pending for the N14 examples. / 可作為解釋圖臨床評閱的設計範例。N14 圖例的臨床波形判讀仍待進行。 |
| [N13 Georgia assessment](notebook15_evidence.md) / Georgia 評估 | Header and diagnosis-code feasibility, with a provisional crosswalk and unresolved confirmed negatives. / 完成檔頭與診斷代碼可行性評估，標籤對應仍為暫定，確定陰性的定義未解決。 | The project has no reported external performance for this cohort. / 目前尚無此族群的外部效能結果。 |
| [Setoguchi et al. (2026)](https://doi.org/10.1016/j.jelectrocard.2026.154419) and [von Bachmann et al. (2024)](https://doi.org/10.1038/s41598-024-65223-w) | Paired measured posterior leads in the former study, and ECG–laboratory electrolyte pairs in the latter. / 前者使用成對實測後壁導程，後者使用心電圖與實驗室電解質配對。 | Reference designs for two separate clinical questions. See the [clinical validation plan](clinical_validation_plan.md). / 分別供兩項臨床問題的參考標準設計，詳見[臨床驗證規劃](clinical_validation_plan.md)。 |

Numerical study claims in these tables are sourced to the cited publication or to the linked project record.  
表列文獻數值以所引原始文獻為依據，本論文數值則以連結中的專案紀錄為準。
