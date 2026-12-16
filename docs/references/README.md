# ECG thesis references / 心電圖論文參考文獻

This annotated bibliography covers the 13 supplied references. Summaries are the thesis team's reading notes, with an English line followed by Traditional Chinese.  
本註解書目涵蓋提供的 13 筆文獻。以下為論文團隊的閱讀摘要，每行英文後接繁體中文。

DOIs identify published articles. Reading links identify the publisher, an authorized preprint, or a book preview. The repository hosts ten licensed PDFs, including one size-optimized reading copy. Each entry gives its source and, where a PDF is hosted, its license.
DOI 用於識別已出版的文章。閱讀連結指向出版商、授權預印本或書籍預覽。儲存庫收錄十份可依法再散布的 PDF，其中一份為縮減檔案大小的閱讀版。各條目皆列出來源，收錄的 PDF 另附授權資訊。

## PTB-XL and model evaluation / PTB-XL 與模型評估

### 1. Wagner et al. (2020) — PTB-XL, a large publicly available electrocardiography dataset

**DOI and full text / DOI 與全文** [10.1038/s41597-020-0495-6](https://doi.org/10.1038/s41597-020-0495-6) · [Repository PDF / 儲存庫 PDF](pdfs/wagner-2020.pdf) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

**Summary.** The original descriptor presents 10-second 12-lead ECGs, multilabel SCP annotations, aggregated diagnostic superclasses, demographic and signal-quality metadata, and patient-aware folds.  
**摘要。** 原始資料集論文介紹 10 秒十二導程心電圖、多標籤 SCP 註記、彙整後的診斷大類、人口學與訊號品質資訊，以及以病人為單位的資料切分。

**Thesis use.** Cite this paper for dataset design. Use the versioned v1.0.3 release and the frozen project manifest for the thesis cohort and fold counts.  
**論文用途。** 以本文作為資料集設計的依據。論文分析族群與各折筆數則以 v1.0.3 發行版本及凍結的專案清單為準。 [PTB-XL v1.0.3](https://physionet.org/content/ptb-xl/1.0.3/)

### 2. Strodthoff et al. (2021) — Deep Learning for ECG Analysis: Benchmarks and Insights from PTB-XL

**Published DOI / 出版 DOI** [10.1109/JBHI.2020.3022989](https://doi.org/10.1109/JBHI.2020.3022989) · [Read the supplied preprint version / 閱讀同版本預印本](https://arxiv.org/pdf/2004.13701v1)

**Summary.** The benchmark compares waveform models across ECG tasks and examines hidden stratification, uncertainty, and exploratory layer-wise relevance maps for premature ventricular complexes and paced rhythm.  
**摘要。** 本研究比較不同心電圖任務的波形模型，並探討隱藏的次群差異、模型不確定性，以及心室早期收縮與心律調節器節律的逐層相關性圖。

**Thesis use.** Use the comparable tasks as context for N06 and the attribution examples to motivate N14 case review. Illustrative maps provide qualitative evidence.  
**論文用途。** 可比任務可作為 N06 的背景，歸因範例則可作為 N14 個案複核的參考。圖例提供的是定性證據。

### 3. Śmigiel et al. (2021) — ECG Signal Classification Using Deep Learning Techniques Based on the PTB-XL Dataset

**DOI and full text / DOI 與全文** [10.3390/e23091121](https://doi.org/10.3390/e23091121) · [Repository PDF / 儲存庫 PDF](pdfs/smigiel-2021.pdf) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

**Summary.** The authors compare a CNN, SincNet and a CNN augmented with entropy features across 2-, 5- and 20-class tasks. The entropy-augmented CNN achieved the highest accuracy among their tested approaches.  
**摘要。** 作者在 2 類、5 類及 20 類任務中比較 CNN、SincNet 與加入熵特徵的 CNN。在所測試的方法中，加入熵特徵的 CNN 準確率最高。

**Thesis use.** Record their 70/15/15 split and task definitions before comparing results with the thesis's official-fold multilabel experiments.  
**論文用途。** 與本論文採官方分折的多標籤實驗比較之前，應先列出該研究的 70/15/15 資料切分及任務定義。

### 4. Malik and Aras (2026) — A lightweight hybrid framework integrating convolutional neural networks and fast Fourier transform for reliable and calibrated ECG-based cardiac abnormality detection

**DOI and full text / DOI 與全文** [10.1371/journal.pone.0354834](https://doi.org/10.1371/journal.pone.0354834) · [Repository PDF / 儲存庫 PDF](pdfs/malik-2026.pdf) · [CC BY](https://journals.plos.org/plosone/s/licenses-and-copyright)

**Summary.** The hybrid model combines CNN-derived time-domain morphology with FFT features. The authors report patient-wise evaluation and assess calibration using expected calibration error and reliability plots.  
**摘要。** 此混合模型結合 CNN 擷取的時域波形特徵與 FFT 頻域特徵。作者以病人為單位評估，並以預期校準誤差及可靠度圖檢查校準情形。

**Thesis use.** Cite this study for evaluating probability calibration alongside discrimination. Keep both distinct from the perturbation tests used to assess N14 explanation faithfulness.  
**論文用途。** 可引用本文說明機率校準與辨識能力應並行評估，並與 N14 用於評估解釋忠實性的擾動試驗分別解讀。

### 5. Yanık (2026) — Homeostasis-Inspired, Quality-Adaptive Preprocessing for Multi-Label ECG Diagnosis

**DOI and full text / DOI 與全文** [10.3390/biomimetics11100744](https://doi.org/10.3390/biomimetics11100744) · [Repository PDF / 儲存庫 PDF](pdfs/yanik-2026.pdf) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

**Summary.** A preregistered PTB-XL study evaluated signal-quality-dependent filtering and calibration with frozen model weights. The adaptive policy failed to improve on the best fixed filter in the primary comparisons.  
**摘要。** 這項預先註冊的 PTB-XL 研究以凍結模型權重評估依訊號品質調整的濾波與校準策略。主要比較中，自適應策略未優於表現最佳的固定濾波方法。

**Thesis use.** Keep N14 preprocessing frozen, document artifacts, and report null or mixed robustness findings alongside positive results.  
**論文用途。** N14 應維持凍結的前處理流程、記錄訊號偽影，並同時呈現無明確差異、方向不一致及正向的穩健性結果。

## Image representation, XAI and transportability / 影像表示、可解釋性與跨資料來源適用性

### 6. Chen et al. (2024) — Improving deep-learning electrocardiogram classification with an effective coloring method

**DOI and publisher page / DOI 與出版商頁面** [10.1016/j.artmed.2024.102809](https://doi.org/10.1016/j.artmed.2024.102809) · [NYCU repository record / 陽明交大典藏書目](https://ir.lib.nycu.edu.tw/handle/11536/183260)

**Summary.** The authors encode demographic features in ECG trace colors. They compare age-only and multifeature coloring, use Shapley values to guide lead–feature pairing, and report a separate binary MI experiment on PTB Diagnostic. They propose Grad-CAM or SHAP-CAM as future work.  
**摘要。** 作者將人口學特徵編碼至心電圖曲線的顏色，比較僅依年齡著色與依多項特徵著色，並以 Shapley 值輔助配對導程與特徵。另以 PTB Diagnostic 進行心肌梗塞二元分類，並提出未來可使用 Grad-CAM 或 SHAP-CAM。

**Thesis use.** This is the closest motivation for testing color effects. State what each thesis renderer encodes before comparing N07, N11 Candidate C, or the published results.  
**論文用途。** 此文是測試顏色影響的重要依據。在比較 N07、N11 Candidate C 與已發表結果前，應說明各繪圖方法實際編碼的資訊。

### 7. Tassaddiq et al. (2026) — AI-Assisted Multilabel Diagnosis of 12-Lead Electrocardiograms Using an Interpretable Stacked Deep Learning Model with External Validation

**DOI and full text / DOI 與全文** [10.3390/diagnostics16172781](https://doi.org/10.3390/diagnostics16172781) · [Repository PDF / 儲存庫 PDF](pdfs/tassaddiq-2026.pdf) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

**Summary.** The study combines lead occlusion, temporal occlusion and class-logit Grad-CAM for a waveform model. Frozen Ningbo evaluation provides external prediction evidence for that model. Quantitative agreement among attribution methods was outside the reported analysis.  
**摘要。** 此研究在波形模型上結合導程遮蔽、時間窗遮蔽，以及針對類別 logit 的 Grad-CAM。寧波資料的凍結模型評估提供該模型的外部預測證據。文中未量化不同歸因方法的一致性。

**Thesis use.** Adapt Section 3.7 to the N14 image geometry. Compare changes in target scores using high-attribution and matched random masks, and report localization and score effects separately.  
**論文用途。** 可依 N14 的影像幾何調整第 3.7 節的方法，比較高歸因區域與配對隨機遮罩造成的目標分數變化，並分別報告定位結果及分數影響。

### 8. Lee and Shin (2025) — Cross-Database Learning Framework for Electrocardiogram Arrhythmia Classification Using Two-Dimensional Beat-Score-Map Representation

**DOI and full text / DOI 與全文** [10.3390/app15105535](https://doi.org/10.3390/app15105535) · [Repository PDF / 儲存庫 PDF](pdfs/lee-2025.pdf) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

**Summary.** A beat classifier pretrained on MIT-BIH is adapted to record-level rhythm labels and used to construct 2D beat-score maps for SPH and PTB-XL tasks. The PTB-XL task distinguishes sinus rhythm from atrial fibrillation.  
**摘要。** 研究先以 MIT-BIH 預訓練心搏分類器，再依整筆紀錄的心律標籤進行調整，為 SPH 與 PTB-XL 任務建立二維心搏分數圖。PTB-XL 任務區分竇性心律與心房顫動。

**Thesis use.** Compare the meaning of the representation axes and the role of target-dataset adaptation when discussing transfer to another database.  
**論文用途。** 討論跨資料庫應用時，可比較各表示方式座標軸的意義，以及是否利用目標資料集調整模型。

### 9. Aydın et al. (2026) — Source-Only Transportability of Engineered ECG Features for Healthy-Versus-Myocardial Infarction Classification

**DOI and full text / DOI 與全文** [10.3390/diagnostics16132061](https://doi.org/10.3390/diagnostics16132061) · [Repository PDF / 儲存庫 PDF](pdfs/aydin-2026.pdf) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

The repository reading copy recompresses one figure to reduce file size. The DOI links to the original.  
儲存庫的閱讀版重新壓縮一張圖以縮減檔案大小。原始版本可由 DOI 開啟。

**Summary.** In a binary healthy-versus-MI benchmark, engineered-feature classifiers transferred less successfully between hospital ECGs and PTB-XL than they performed internally. Results differed by transfer direction, and score ranking could diverge from performance at the frozen threshold.  
**摘要。** 在健康對心肌梗塞的二元基準任務中，手工設計特徵的分類器跨醫院資料與 PTB-XL 移轉時，表現低於內部評估。不同移轉方向的結果有差異，分數排序與凍結閾值下的表現也可能不一致。

**Thesis use.** Report held-out internal results, external transportability, and operating-threshold performance as separate questions.  
**論文用途。** 應分別報告內部保留測試結果、外部資料移轉表現，以及選定閾值下的效能。

### 10. Lin et al. (2026 issue) — Artificial intelligence-enabled electrocardiography from scientific research to clinical application

**DOI and full text / DOI 與全文** [10.1038/s44321-025-00351-y](https://doi.org/10.1038/s44321-025-00351-y) · [Repository PDF / 儲存庫 PDF](pdfs/lin-2026.pdf) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

**Summary.** The review describes applications of AI-enabled ECG in diagnosis, prediction, risk stratification and screening, and discusses evidence from clinical implementation and trials.  
**摘要。** 此綜述介紹人工智慧心電圖在診斷、預測、風險分層及篩檢的應用，也討論臨床實施與試驗所提供的證據。

**Thesis use.** Frame N14 as retrospective model-behavior analysis. Clinical benefit and workflow impact require additional evidence.  
**論文用途。** 將 N14 定位為回溯性模型行為分析。臨床效益及對工作流程的影響須由其他證據支持。

## Clinical interpretation and separate validation tasks / 臨床判讀與個別驗證任務

### 11. O’Keefe et al. (2008) — The Complete Guide to ECGs, 3rd edition

**Identifier and reading link / 識別碼與閱讀連結** ISBN 978-0-7637-6405-0 · [Book record and available preview / 書目與可用預覽](https://books.google.com/books?id=ndmxeOnpy9cC) · No DOI identified for this edition / 此版本未查得 DOI

**Summary.** The textbook organizes clinical interpretation around ECG waves, intervals, rhythm, conduction, ischemic changes and other patterns. It includes posterior infarction and electrolyte-related findings.  
**摘要。** 本教科書以心電圖波形、間期、心律、傳導、缺血變化及其他型態組織臨床判讀內容，涵蓋後壁心肌梗塞與電解質相關表現。

**Thesis use.** Use standard waveform terminology when reviewing examples. Case-level annotated regions and clinical reviewers' judgments require their own records.  
**論文用途。** 複核範例時可採用標準波形術語。個案層級的標註區域及臨床審閱者的判斷則須另行記錄。

### 12. Setoguchi et al. (2026) — Comparison between measured and synthesized posterior lead electrocardiograms during percutaneous coronary intervention-induced myocardial ischemia

**DOI and full text / DOI 與全文** [10.1016/j.jelectrocard.2026.154419](https://doi.org/10.1016/j.jelectrocard.2026.154419) · [Repository PDF / 儲存庫 PDF](pdfs/setoguchi-2026.pdf) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

**Summary.** In 26 patients undergoing PCI, simultaneous measured and synthesized V7–V9 were compared at prespecified ST-segment time points during balloon-induced ischemia. The authors assessed bias and limits of agreement. The diagnostic comparison was exploratory.  
**摘要。** 研究納入 26 位接受經皮冠狀動脈介入治療的病人，在氣球阻斷誘發缺血時，比較同步實測及合成的 V7–V9 於預定時間點的 ST 節段偏移，並評估偏差與一致性界限。診斷比較屬探索性分析。

**Thesis use.** This is a design precedent for an N12 agreement study with paired measured leads. The controlled setting and vendor-specific synthesis limit application to the thesis cache, which has no measured V7–V9 reference.  
**論文用途。** 可作為 N12 使用成對實測導程進行一致性研究的設計參考。該研究的受控情境與特定廠牌合成方法限制其結果的適用範圍，本論文快取也缺少實測 V7–V9 參考。

### 13. von Bachmann et al. (2024) — Evaluating regression and probabilistic methods for ECG-based electrolyte prediction

**DOI and full text / DOI 與全文** [10.1038/s41598-024-65223-w](https://doi.org/10.1038/s41598-024-65223-w) · [Repository PDF / 儲存庫 PDF](pdfs/von-bachmann-2024.pdf) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

**Summary.** Using ECG–laboratory pairs, the study distinguishes continuous concentration regression, extreme-value classification, and probabilistic uncertainty. Performance varied across analytes, and predictive uncertainty was imperfectly calibrated.  
**摘要。** 研究使用心電圖與實驗室檢驗配對，分別評估連續濃度迴歸、極端值分類及機率式不確定性。模型表現因檢驗項目而異，預測不確定性的校準仍有改善空間。

**Thesis use.** Use this reference for the separate ECG–potassium feasibility protocol. Document specimen timing and the laboratory reference. In the PTB-XL diagnostic task, HYP refers to hypertrophy.  
**論文用途。** 可作為獨立心電圖血鉀可行性研究的參考。應記錄採檢時間及實驗室參考值。PTB-XL 診斷任務中的 HYP 代表心肌肥厚。
