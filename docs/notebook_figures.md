# ECG figures from the thesis notebooks / 論文筆記本心電圖圖集

> **31 December 2026 — calibration QC:** Historical ECG figures and amplitude axes reflect their original rendering or decoding conventions, not independently validated physical voltage. Probability reliability plots address prediction calibration, a separate question. [Scope and dependency matrix](calibration_provenance_qc.md).  
> **2026 年 12 月 31 日 — 校準品管：** 歷史 ECG 圖及振幅軸反映其原始繪圖或解碼慣例，非經獨立驗證的實體電壓。機率可靠度圖探討預測校準，屬不同議題。 [範圍與相依性矩陣](calibration_provenance_qc.md)。

These figures show recorded PTB-XL training ECGs, signal-processing experiments, and aggregate evaluation plots from the saved notebooks. The captions distinguish model inputs, exploratory previews, and held-out results. [1–5]  
這些圖來自已保存的筆記本，涵蓋 PTB-XL 訓練集實測心電圖、訊號處理實驗及彙總評估。圖說區分模型輸入、探索性預覽及保留測試集結果。[1–5]

[Candidate C / Candidate C 配色](#candidate-c-color-and-luminance-grayscale--candidate-c-彩色與亮度灰階) · [Other encodings / 其他編碼](#other-ecg-image-encodings--其他心電圖影像編碼) · [Signal processing / 訊號前處理](#signal-preprocessing--訊號前處理) · [Dataset / 資料集](#dataset-and-splits--資料集與切分) · [Calibration / 校準](#held-out-calibration--保留測試集校準)

## Notebook 16 — development-validation figures / 第 16 號筆記本開發驗證圖集

[![N16 paired macro contrasts](figures/n16-paired-macro-forest.png)](notebook16_physiological_coloring.md)

[All five exact saved publication-figure previews, methods and limitations / 五張原始保存之出版圖預覽、方法及限制](notebook16_physiological_coloring.md). This is fold-9 development-validation evidence, not held-out fold-10 or clinical validation. / 此為第 9 折開發驗證證據，並非第 10 折保留測試或臨床驗證。

## Notebook 16S — supplementary post-QC figures / 第 16S 號筆記本追加品管圖集

[![N16S diagnosis-associated physiological color coverage](figures/n16s-diagnosis-stratified-coverage.png)](notebook16_supplementary_post_qc_audit.md)

[Five supplementary figures and bounded fresh-runtime CPU reproduction / 五張補充圖與範圍受限的全新環境 CPU 重現](notebook16_supplementary_post_qc_audit.md). Descriptive, post-hoc development-cohort audits only; not clinical segmentation validation. / 僅開發族群之事後描述性稽核，並非臨床分段驗證。

## Candidate C color and luminance grayscale / Candidate C 彩色與亮度灰階

The two images below come from the same recorded training ECG. They use the same geometry, with each row showing ten seconds of one lead. Fixed colors distinguish leads. The right image uses PIL luminance conversion of the left image, replicated into three channels. Per-lead percentile scaling makes wave shape visible at this resolution and prevents comparison of absolute mV between rows. [1,3]  
下列兩圖出自同一筆實測訓練用心電圖，採用相同繪圖配置。每列顯示一個導程的十秒訊號，固定配色用來區分導程。右圖由左圖經 PIL 亮度轉換並複製成三通道。每個導程各自以百分位數縮放，使波形在這個解析度下更容易辨識；各列之間無法直接比較絕對毫伏值。[1,3]

| Fixed lead-color input / 固定導程配色輸入 | Matched luminance grayscale / 配對亮度灰階 |
|---|---|
| ![Twelve stacked leads from a recorded training ECG with each lead drawn in a fixed color / 實測訓練 ECG 的十二個導程以固定配色堆疊](figures/notebook-outputs/n11-candidate-c-training-color.png) | ![Identical ECG layout after luminance conversion / 同一張心電圖經亮度轉換後的相同配置](figures/notebook-outputs/n11-candidate-c-training-luminance-gray.png) |

**Reading the rows / 導程讀法.** From top to bottom, read I, II, III, aVR, aVL, aVF, then V1 through V6. Each image is 512 pixels wide by 384 pixels high. The original grayscale output matches the color output's PIL L conversion pixel for pixel. [3]  
由上而下依序為 I、II、III、aVR、aVL、aVF、V1 至 V6。各圖為寬 512、高 384 像素。已核對原始灰階輸出與彩色圖經 PIL L 轉換後的結果逐像素相符。[3]

| Training example B / 訓練集範例 B | Training example C / 訓練集範例 C |
|---|---|
| ![A second recorded training ECG rendered as twelve full-width colored traces / 第二筆實測訓練 ECG 的十二條全寬彩色波形](figures/notebook-outputs/n11-candidate-c-training-example-b.png) | ![A third recorded training ECG with the same lead colors and row positions / 第三筆實測訓練 ECG 採相同導程配色與列位置](figures/notebook-outputs/n11-candidate-c-training-example-c.png) |

These two waveform panels were extracted from the saved training preview sheet. The extraction excludes the separate record headings and preserves every pixel inside each 512 × 384 panel. Use them to see how the same row placement and palette present different recorded signals. [1,3]  
這兩張波形圖取自已存的訓練集預覽拼圖。擷取時省去獨立的記錄標頭，保留每張 512 × 384 面板內的所有像素。可用它們觀察相同列位置與配色如何呈現不同的實測訊號。[1,3]

## Other ECG image encodings / 其他心電圖影像編碼

### Tiled spatial-color preview / 格狀空間配色預覽

N11 also drew the recorded training waveform in a three-row, four-column grid. Each tile spans the full ten seconds for its lead. On the left, limb-lead hue follows the nominal frontal lead angles and chest-lead colors follow the V1–V6 order. The right panel draws black lines directly at the same display scale. This is an exploratory rendering pair. Candidate C uses twelve full-width rows and derives its gray input from the color image. [1,3]

N11 也把實測訓練波形畫成三列四欄的格狀圖，每格是對應導程的完整十秒。左圖的肢體導程色相依額面導程軸角度，胸前導程則按 V1–V6 順序配色。右圖在相同顯示尺度下直接畫黑線。這是探索階段的配對渲染。Candidate C 使用十二個全寬列，並由彩色圖轉換出灰階輸入。[1,3]

| Lead-angle and chest-order colors / 導程軸角度與胸前順序配色 | Direct black-line control / 直接畫黑線的對照 |
|---|---|
| ![Exploratory three-by-four ECG tile grid in spatial colors / 探索性三列四欄空間彩色心電圖](figures/notebook-outputs/n11-tiled-spatial-color.png) | ![Same twelve tiles rendered with black traces / 同一組十二格心電圖以黑線繪製](figures/notebook-outputs/n11-tiled-black-line-control.png) |

| Grid row / 格狀圖列 | Left to right / 由左至右 |
|---|---|
| Top / 上 | I, aVR, V1, V4 |
| Middle / 中 | II, aVL, V2, V5 |
| Bottom / 下 | III, aVF, V3, V6 |

### Lead-by-time mean-voltage image / 導程 × 時間平均電壓圖

![Exploratory lead-time map in which red and blue indicate positive and negative mean voltage / 以紅藍表示正負平均電壓的探索性導程時間圖](figures/notebook-outputs/n11-lead-time-mean-voltage.png)

Each column shows the signed mean within one time bin. The notebook mapped 2,500 source samples into 512 bins across ten seconds, or about 19.5 ms per bin on average. It scaled each lead separately. Red means positive voltage, blue negative voltage, and pale tones values near zero on that lead's scale. This heatmap encodes signal voltage. The Grad-CAM gallery uses color to show model attribution. [1,3,5]  
每欄顯示一個時間區間內保留正負號的平均電壓。筆記本把十秒的 2,500 個樣本分成 512 區，平均每區約 19.5 毫秒，各導程分別縮放。紅色為正電壓、藍色為負電壓，淺色則表示在該導程尺度下接近零。此熱圖編碼的是訊號電壓。Grad-CAM 圖集的配色則表示模型歸因。[1,3,5]

## Signal preprocessing / 訊號前處理

### Resampling one Lead II segment / 導程 II 片段重取樣

![The same Lead II interval plotted at 500, 250 and 100 Hz / 同一段導程 II 以 500、250 與 100 Hz 疊圖](figures/notebook-outputs/n03-lead-ii-resampling.png)

N03 compares the 2–4 second portion of a recorded Lead II. The 500 Hz trace is the filtered reference and the 250 Hz trace was derived from it by polyphase resampling. The exploratory 100 Hz branch used its own 40 Hz low-pass front end before resampling. Review both the overall shape and the sharp peaks. The frozen classification inputs use the 250 Hz branch. [1–2]  
N03 比較實測導程 II 在第 2 至 4 秒間的波形。500 Hz 為濾波後參考波形，250 Hz 由該訊號以多相濾波重取樣而成。探索性的 100 Hz 分支則先經其 40 Hz 低通處理，再重取樣。可觀察整體波形與尖銳峰值。凍結分類模型的輸入採用 250 Hz 分支。[1–2]

### Recovering from added baseline wander / 加入基線漂移後的波形恢復

![Recorded Lead II with added low-frequency interference and three recovery methods / 實測導程 II 加入低頻干擾後，以三種方法恢復波形](figures/notebook-outputs/n03-baseline-wander-recovery.png)

N03 added a 0.30 Hz, 0.15 mV sinusoidal drift to a recorded reference ECG. The graph shows the original Lead II, the altered signal and recovery by two high-pass settings and a median baseline correction. The added drift is synthetic. Compare the curves near peaks and near the start and end of the record. The example illustrates how baseline removal and morphology can change together. [1–2]  
N03 在實測參考心電圖上加入 0.30 Hz、振幅 0.15 mV 的正弦基線漂移。圖中顯示導程 II 原始波形、加入干擾後的訊號，以及兩種高通設定與中位數基線校正所得的波形。加入的漂移為合成訊號。可比較波峰附近及記錄兩端的曲線，觀察基線校正與波形形態如何同時改變。[1–2]

## Dataset and splits / 資料集與切分

| Diagnostic superclass counts / 診斷大類筆數 | Recordings per patient / 每位病人的記錄數 |
|---|---|
| ![Bar chart of the five superclass counts in the released dataset / 資料來源五大診斷類別的筆數圖](figures/notebook-outputs/n02-diagnostic-superclasses.png) | ![Histogram of the number of ECG recordings per patient / 每位病人的心電圖記錄數直方圖](figures/notebook-outputs/n02-recordings-per-patient.png) |

N02 used all 21,799 released ECG records for this exploration. A record can contribute to several diagnostic superclass bars. The displayed counts are NORM 9,514, MI 5,469, STTC 5,235, CD 4,898, and HYP 2,649. Patients could contribute up to ten recordings. These properties motivate reporting class-wise results, keeping each patient's recordings in the same split, and resampling by patient when estimating uncertainty. The subsequent supervised cohort uses its own eligibility and QC rules. [1–2,4]  
N02 探索分析使用該版本的全部 21,799 筆心電圖。一筆心電圖可同時納入數個診斷大類的柱狀圖。圖中筆數為 NORM 9,514、MI 5,469、STTC 5,235、CD 4,898、HYP 2,649。每位病人最多提供十筆紀錄。這些特性說明了逐類報告結果、將同一病人的紀錄保留在同一切分，以及按病人重抽樣估計不確定性的原因。後續監督式分析群體另依納入條件及品管規則建立。[1–2,4]

## Held-out calibration / 保留測試集校準

![Five fold-10 reliability diagrams comparing the N06 waveform model and N08 spatial model / 比較 N06 波形模型與 N08 空間模型的第 10 折五張可靠度圖](figures/notebook-outputs/n09-fold10-reliability.png)

N09 compares the saved N06 and N08 probabilities on the same 2,158 ECGs from 1,877 patients in fold 10. For each label and model, the notebook used ten equal-width probability bins. Each plotted point pairs the average predicted probability in a populated bin with the observed positive proportion. The dashed diagonal is the reference for perfect calibration. These are descriptive curves for the held-out cohort. The project reports paired Brier-score estimates and intervals in the evidence synthesis. [4,6]  
N09 以第 10 折同一組 1,877 位病人的 2,158 筆心電圖，比較 N06 與 N08 已保存的預測機率。筆記本針對每個標籤及模型使用十個等寬機率區間，各點表示有樣本區間的平均預測機率及觀察陽性比例。虛線對角線代表完美校準。這些曲線是保留測試群體的描述性結果。專案證據整合頁另列 Brier 分數配對估計及其區間。[4,6]

## Other published notebook figures / 其他已公開的筆記本圖表

| Public figure / 公開圖表 | What it shows / 圖表內容 |
|---|---|
| [N12 posterior-lead projection / N12 後壁導程投影](notebook12_qc.md#projection-illustration--投影圖解) | Matrix coefficients for the eight measured inputs used to synthesize V7–V9. [7] / 以八個實測導程合成 V7–V9 的矩陣係數。[7] |
| [N12 amplitude and visual QC / N12 振幅與視覺品管](notebook12_qc.md#amplitude-review--振幅複核) | Aggregate review flags and source-waveform tags. Fidelity assessment requires paired measured V7–V9. [7] / 複核標記及來源波形註記的彙總。波形忠實度評估需有配對的實測 V7–V9。[7] |
| [N14 waveform and Grad-CAM gallery / N14 波形與 Grad-CAM 圖集](notebook14_xai.md#waveform-and-grad-cam-gallery--波形與-grad-cam-圖集) | Three fold-9 illustrations with color and grayscale waveforms and attribution overlays. [5] / 三組第 9 折圖例，含彩色、灰階波形及歸因疊圖。[5] |

## Figure sources and attribution / 圖表來源與授權標示

Cell positions count all cells starting at 1 in the saved notebook export. Execution numbers are also recorded. The new PNGs retain the saved figure bytes except for the two training panels, whose waveform pixels were extracted intact from the preview sheet.  
儲存格位置依已保存筆記本匯出的全部儲存格自 1 起算，並列出執行序號。此次新增的 PNG 皆保留原始圖檔位元組；兩張訓練範例則從預覽拼圖取出，波形像素完整保留。

| Figures / 圖表 | Saved notebook output / 已保存的筆記本輸出 |
|---|---|
| Superclass bars and recordings per patient / 大類筆數與每人記錄數 | N02, positions 51 and 55, executions 39 and 42. / N02 第 51、55 格，執行序號 39、42。 |
| Baseline wander and resampling / 基線漂移與重取樣 | N03, positions 66 and 100, executions 41 and 59. / N03 第 66、100 格，執行序號 41、59。 |
| Fold-10 reliability curves / 第 10 折可靠度曲線 | N09, position 21, execution 29. / N09 第 21 格，執行序號 29。 |
| Tiled pair and mean-voltage image / 格狀配對及平均電壓圖 | N11, positions 14 and 16, executions 17 and 19. / N11 第 14、16 格，執行序號 17、19。 |
| Candidate C color and luminance-gray pair / Candidate C 彩色與亮度灰階配對 | N11, positions 17 and 19, executions 20 and 22. / N11 第 17、19 格，執行序號 20、22。 |
| Additional training panels / 其他訓練波形面板 | N11, position 21, execution 24. The top-right and bottom-left waveform panels were extracted. / N11 第 21 格，執行序號 24。擷取右上及左下的波形面板。 |

Recorded signals and dataset summaries are adapted from Patrick Wagner, Nils Strodthoff, Ralf-Dieter Bousseljot, Wojciech Samek and Tobias Schaeffter, PTB-XL v1.0.3, PhysioNet. Notebook figures apply processing, resampling, display scaling, color or luminance conversion, and aggregation as described above. [PTB-XL v1.0.3 DOI](https://doi.org/10.13026/kfzx-aw45) · [CC BY 4.0 license](https://creativecommons.org/licenses/by/4.0/)  
實測訊號及資料集摘要改編自 Patrick Wagner、Nils Strodthoff、Ralf-Dieter Bousseljot、Wojciech Samek 與 Tobias Schaeffter 發布於 PhysioNet 的 PTB-XL 第 1.0.3 版。筆記本各圖依上文所述進行訊號處理、重取樣、顯示縮放、色彩或亮度轉換，以及彙總。[PTB-XL 第 1.0.3 版 DOI](https://doi.org/10.13026/kfzx-aw45) · [CC BY 4.0 授權](https://creativecommons.org/licenses/by/4.0/)

## References / 參考資料

1. Wagner et al. PTB-XL v1.0.3 and the dataset descriptor. / PTB-XL 第 1.0.3 版與資料集論文。[Release DOI 10.13026/kfzx-aw45](https://doi.org/10.13026/kfzx-aw45) · [Article DOI 10.1038/s41597-020-0495-6](https://doi.org/10.1038/s41597-020-0495-6)
2. Thesis preprocessing specification and archive reconciliation. / 論文前處理規格及封存紀錄核對。[Project documentation / 專案文件](preprocessing.md)
3. Candidate C representation and exact color-to-gray conversion. / Candidate C 表示與色彩轉灰階實作。[Model card / 模型卡](candidate_c_model_card.md) · [Renderer / 繪圖程式](../src/candidate_c/renderer.py)
4. Notebook 15 evidence synthesis and reproduced fold-10 comparisons. / 第 15 號筆記本證據整合及重現的第 10 折比較。[Evidence synthesis / 證據整合](notebook15_evidence.md)
5. Notebook 14 exploratory explanation results. / 第 14 號筆記本探索性解釋結果。[Grad-CAM review / Grad-CAM 複核](notebook14_xai.md)
6. Van Calster et al. Calibration of prediction models. / 預測模型校準。[DOI 10.1186/s12916-019-1466-7](https://doi.org/10.1186/s12916-019-1466-7)
7. Notebook 12 synthetic posterior-lead methods and QC. / 第 12 號筆記本的合成後壁導程方法與品管。[Notebook 12 QC / 第 12 號筆記本品管](notebook12_qc.md)
