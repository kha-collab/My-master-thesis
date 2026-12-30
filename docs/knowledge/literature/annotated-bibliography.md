# Annotated bibliography / 雙語註解書目

[Collection index / 主題索引](README.md) · [DOI register / DOI 登錄](citation-register.md) · [Comparison tables / 比較表](comparison-tables.md) · [Manuscript citation map / 論文引用位置](manuscript-citation-map.md)

Each citation records the study design, finding and boundary needed to use it in this thesis. Full-text checks included the relevant methods, results or guideline sections. The access level for each item appears under its citation. Original publications and official releases provide the source for data and numerical results. Reviews, standards and methods papers support interpretation or study design.

各筆引用記錄研究設計、發現及在論文中使用的界線。全文查核涵蓋相關方法、結果或指引段落；每筆列明可查核層級。資料及數值以原始論文與官方版本為來源。回顧、標準及方法論文用於解讀或研究設計。

## A. PTB-XL and PTB-XL+ benchmarks / PTB-XL 與 PTB-XL+ 基準資料集

### A01

**PTB-XL original descriptor**
Wagner P, Strodthoff N, Bousseljot R-D, Kreiseler D, Lunze FI, Samek W, Schaeffter T. PTB-XL, a large publicly available electrocardiography dataset. *Scientific Data*. 2020;7:154.

- **Type and verification / 類型與查核** · Primary data descriptor, peer reviewed / 一手資料論文，同儕審查. Full text / 全文. [Official record / 正式紀錄](https://www.nature.com/articles/s41597-020-0495-6) · [DOI 10.1038/s41597-020-0495-6](https://doi.org/10.1038/s41597-020-0495-6) · [Verification source / 查核來源](https://pmc.ncbi.nlm.nih.gov/articles/PMC7248071/).
- **Cohort, inputs, outcome and evaluation / 群體、輸入、終點與評估** · The original release contained 21,837 ten-second 12-lead ECGs from 18,885 patients. Clinical reports were mapped to multi-label ECG statements, including diagnostic superclasses. The descriptor documents annotation, technical checks and patient-level folds. / 原始版本有 18,885 名病人的 21,837 筆 10 秒十二導程 ECG。臨床報告經轉換成多標籤心電圖敘述，包含診斷大類。資料論文交代標註、技術查核及病人層級切分。
- **Reported findings and limitations / 原文結果與限制** · Provides waveforms, structured metadata and a benchmark split. Label provenance and the historical acquisition context limit inference about clinical outcomes or present-day populations. / 提供波形、結構化中繼資料與基準切分。標籤來源與歷史擷取環境限制對臨床結局及當代族群的推論。
- **Use in this thesis / 論文用途** · Cite for dataset design and the meaning of the targets. Pair with A02 for the actual release and with the project manifest for analytic counts. / 用於資料設計及目標定義；實際版本另引 A02，分析族群筆數另引專案清冊。

### A02

**PTB-XL v1.0.3**
Wagner P, Strodthoff N, Bousseljot R, Samek W, Schaeffter T. *PTB-XL, a large publicly available electrocardiography dataset*. Version 1.0.3. PhysioNet; 2022.

- **Type and verification / 類型與查核** · Official dataset release, repository record / 官方資料版本，資料庫紀錄. Official release or resource documentation / 官方版本或資源文件. [Official record / 正式紀錄](https://physionet.org/content/ptb-xl/1.0.3/) · [DOI 10.13026/kfzx-aw45](https://doi.org/10.13026/kfzx-aw45).
- **Cohort, inputs, outcome and evaluation / 群體、輸入、終點與評估** · Versioned ECG waveforms in WFDB at 100 and 500 Hz, recording and patient metadata, SCP-ECG statements, diagnostic grouping and proposed folds. The release has 21,799 recordings from 18,869 patients. The release documentation describes removal of duplicates. / 具版本的資料含 100 與 500 Hz WFDB 波形、紀錄與病人中繼資料、SCP-ECG 敘述、診斷分組及建議切分；共 18,869 名病人、21,799 筆紀錄。版本文件說明移除重複紀錄。
- **Reported findings and limitations / 原文結果與限制** · The version fixes the distributed files and record set. It provides no trained-model result. The thesis preprocessing, label filtering and analytic counts are separate project records. / 版本明確界定發布檔案與紀錄集合，無模型成效。論文前處理、標籤篩選及分析筆數由專案另行記錄。
- **Use in this thesis / 論文用途** · Use this DOI for the source data actually read and when attributing waveform-derived figures under its CC BY 4.0 license. / 引用實際來源資料時使用此 DOI；依 CC BY 4.0 標示波形衍生圖的資料出處。

### A03

**PTB-XL+ descriptor**
Strodthoff N, Mehari T, Nagel C, Aston PJ, Sundar A, Graff C, Kanters JK, Haverkamp W, Dössel O, Loewe A, Bär M, Schaeffter T. PTB-XL+, a comprehensive electrocardiographic feature dataset. *Scientific Data*. 2023;10:279.

- **Type and verification / 類型與查核** · Primary data descriptor, peer reviewed / 一手資料論文，同儕審查. Full text / 全文. [Official record / 正式紀錄](https://www.nature.com/articles/s41597-023-02153-8) · [DOI 10.1038/s41597-023-02153-8](https://doi.org/10.1038/s41597-023-02153-8) · [Verification source / 查核來源](https://pmc.ncbi.nlm.nih.gov/articles/PMC10183020/).
- **Cohort, inputs, outcome and evaluation / 群體、輸入、終點與評估** · Links PTB-XL records to harmonized features from ECGDeli and two commercial algorithms, with available fiducials and median beats and 12SL diagnostic statements. Technical validation compares features, mapped labels and waveform versus feature-based multilabel benchmarks. / 將 PTB-XL 紀錄連結至 ECGDeli 與兩套商用演算法的標準化特徵，並包含可用的特徵點、中位心搏及 12SL 診斷敘述。技術驗證比較特徵、轉換後標籤及波形與特徵式多標籤基準。
- **Reported findings and limitations / 原文結果與限制** · Extracted features supported classification. Agreement and cross-evaluation depended on the label source. Feature generation and diagnostic labels are linked to PTB-XL, and automated values carry algorithm-specific errors and missingness. / 擷取特徵可用於分類；一致性及交叉評估受標籤來源影響。特徵與診斷標籤依附 PTB-XL，自動數值有演算法特有誤差與缺失。
- **Use in this thesis / 論文用途** · Supports N16 feature provenance and engineered-feature comparators. Use F01 for delineator mechanics and A04 for the versioned release. / 支持 N16 特徵來源與工程特徵對照；分段工具機制引 F01，特定版本引 A04。

### A04

**PTB-XL+ v1.0.1**
Strodthoff N, Mehari T, Nagel C, Aston P, Sundar A, Graff C, Kanters J, Haverkamp W, Dössel O, Loewe A, Bär M, Schaeffter T. *PTB-XL+, a comprehensive electrocardiographic feature dataset*. Version 1.0.1. PhysioNet; 2023.

- **Type and verification / 類型與查核** · Official dataset release, repository record / 官方資料版本，資料庫紀錄. Official release or resource documentation / 官方版本或資源文件. [Official record / 正式紀錄](https://physionet.org/content/ptb-xl-plus/1.0.1/) · [DOI 10.13026/g6h6-7g88](https://doi.org/10.13026/g6h6-7g88).
- **Cohort, inputs, outcome and evaluation / 群體、輸入、終點與評估** · Companion release keyed to PTB-XL. It inventories ECGDeli annotations, features and other algorithm outputs. Fiducial availability varies by record and algorithm. The documentation describes aggregation across eligible beats. / 以 PTB-XL 索引連結的伴隨版本，盤點 ECGDeli 標記、特徵及其他演算法輸出。特徵點可用性隨紀錄與演算法而異，文件說明如何彙整符合條件的心搏。
- **Reported findings and limitations / 原文結果與限制** · The release provides values and provenance for reproducible retrieval. Its presence cannot certify a derived rendering, a local mirror, or expert boundary accuracy. / 提供可追溯的值與來源供重取。衍生影像、在地鏡像及專家邊界準確性皆須另有證據。
- **Use in this thesis / 論文用途** · Cite as the official counterpart to the v1.0.1 mirror reported by N16. Official-to-local byte parity remains an open project check. / 用於指出 N16 所記錄 v1.0.1 鏡像的官方對應；在地檔案與官方版本的位元組一致性仍待核對。

## B. Deep learning for multi-label ECG classification / 深度學習多標籤心電圖分類

### B01

**PTB-XL waveform benchmarks**
Strodthoff N, Wagner P, Schaeffter T, Samek W. Deep Learning for ECG Analysis: Benchmarks and Insights from PTB-XL. *IEEE Journal of Biomedical and Health Informatics*. 2021;25(5):1519–1528.

- **Type and verification / 類型與查核** · Primary empirical or technical article, peer reviewed / 一手實證或技術論文，同儕審查. Full text, author-supplied PDF / 全文，作者提供的 PDF. [Official record / 正式紀錄](https://doi.org/10.1109/JBHI.2020.3022989) · [DOI 10.1109/JBHI.2020.3022989](https://doi.org/10.1109/JBHI.2020.3022989) · [Verification source / 查核來源](https://pubmed.ncbi.nlm.nih.gov/32903191/).
- **Cohort, inputs, outcome and evaluation / 群體、輸入、終點與評估** · Original PTB-XL waveform benchmark across ECG statement taxonomies and demographic endpoints. Compared 1D time-series architectures on the benchmark split, with analyses of label stratification and uncertainty and separate experiments using ICBEB2018. / 使用原始 PTB-XL 波形評估多種 ECG 敘述分組及人口學終點；在基準切分比較一維時序架構，也另以 ICBEB2018 作實驗，並分析標籤分層與不確定性。
- **Reported findings and limitations / 原文結果與限制** · Residual and Inception-style CNNs were strong among the architectures investigated. Release, tasks and selection matter when comparing metrics. / 在該比較範圍中，殘差及 Inception 類 CNN 表現較佳。對照效能時應核對資料版本、任務與選模。
- **Use in this thesis / 論文用途** · Direct rationale for a competitive waveform baseline and for reporting benchmark tasks separately from external transfer. / 可支持設立有競爭力的波形基準，並將基準任務與外部移轉分開報告。

### B02

**Large-scale waveform diagnosis**
Ribeiro AH, Ribeiro MH, Paixão GMM, Oliveira DM, Gomes PR, Canazart JA, Ferreira MPS, Andersson CR, Macfarlane PW, Meira W Jr, Schön TB, Ribeiro ALP. Automatic diagnosis of the 12-lead ECG using a deep neural network. *Nature Communications*. 2020;11:1760.

- **Type and verification / 類型與查核** · Primary empirical or technical article, peer reviewed / 一手實證或技術論文，同儕審查. Full text / 全文. [Official record / 正式紀錄](https://www.nature.com/articles/s41467-020-15432-4) · [DOI 10.1038/s41467-020-15432-4](https://doi.org/10.1038/s41467-020-15432-4) · [Verification source / 查核來源](https://www.nature.com/articles/s41467-020-15432-4.pdf).
- **Cohort, inputs, outcome and evaluation / 群體、輸入、終點與評估** · The Minas Gerais Telehealth Network provided over two million training-source ECGs. A 12-lead waveform DNN detected six specified rhythm or conduction abnormalities with separate, specialist-read evaluation. / 訓練資料來自巴西 Minas Gerais 遠距醫療網，超過兩百萬筆；以十二導程波形辨識六項特定節律或傳導異常，另以專家判讀資料評估。
- **Reported findings and limitations / 原文結果與限制** · Reported F1 over 0.80 and specificity over 0.99 across the studied diagnoses in its evaluation. The training/report labels and evaluated conditions differ from the thesis superclasses. / 作者於其評估中報告各研究診斷之 F1 大於 0.80、特異度大於 0.99。訓練標註及評估疾病與論文診斷大類不同。
- **Use in this thesis / 論文用途** · Use as context for waveform DNN feasibility. Compare annotation and test designs before citing an accuracy benchmark. / 可作波形深度學習可行性的背景；引用為效能基準前先比對標註及測試設計。

### B03

**Multi-label PTB-XL to Ningbo transport**
Tassaddiq A, Albarakati A, Alharbi R, Cattani C, Almutairi DK, Md Kasmani R. AI-Assisted Multilabel Diagnosis of 12-Lead Electrocardiograms Using an Interpretable Stacked Deep Learning Model with External Validation. *Diagnostics*. 2026;16(17):2781.

- **Type and verification / 類型與查核** · Primary empirical or technical article, peer reviewed / 一手實證或技術論文，同儕審查. Full text / 全文. [Official record / 正式紀錄](https://www.mdpi.com/2075-4418/16/17/2781) · [DOI 10.3390/diagnostics16172781](https://doi.org/10.3390/diagnostics16172781) · [Verification source / 查核來源](https://pmc.ncbi.nlm.nih.gov/articles/PMC13565196/pdf/).
- **Cohort, inputs, outcome and evaluation / 群體、輸入、終點與評估** · A 12-lead stacked waveform classifier predicts NORM, MI, STTC, CD and HYP. The study used PTB-XL for development and internal evaluation and evaluated a locked model and thresholds on the mapped Ningbo First Hospital partition (15,931 evaluated of 34,905 source ECGs). / 以十二導程堆疊波形模型預測 NORM、MI、STTC、CD、HYP。用 PTB-XL 進行開發與內部評估，再將鎖定的模型與閾值用於經標籤對應的寧波第一醫院分區（來源 34,905 筆，實際評估 15,931 筆）。
- **Reported findings and limitations / 原文結果與限制** · The study reported lower discrimination in the external cohort. External metrics depend on the label crosswalk and electrode, case-mix and acquisition differences. Scope is retrospective. / 外部群體的判別表現較低。外部指標受標籤對照表、電極、病例組成及擷取情境影響；證據屬回溯性。
- **Use in this thesis / 論文用途** · Task-level comparator for transfer and mapping. Cite its cohort and endpoint separately from N13 Georgia readiness and N16 fold 9. / 可比較相同任務的移轉與標籤映射；其群體及終點應與 N13 Georgia 準備度及 N16 第 9 折分開。

### B04

**Waveform and image multilabel models**
Sangha V, Mortazavi BJ, Haimovich AD, Ribeiro AH, Brandt CA, Jacoby DL, Schulz WL, Krumholz HM, Ribeiro ALP, Khera R. Automated multilabel diagnosis on electrocardiographic images and signals. *Nature Communications*. 2022;13:1583.

- **Type and verification / 類型與查核** · Primary empirical or technical article, peer reviewed / 一手實證或技術論文，同儕審查. Full text / 全文. [Official record / 正式紀錄](https://www.nature.com/articles/s41467-022-29153-3) · [DOI 10.1038/s41467-022-29153-3](https://doi.org/10.1038/s41467-022-29153-3) · [Verification source / 查核來源](https://pmc.ncbi.nlm.nih.gov/articles/PMC8948243/).
- **Cohort, inputs, outcome and evaluation / 群體、輸入、終點與評估** · Rendered 2,228,236 Brazilian 12-lead ECGs using several layouts to train an image CNN with six rhythm and conduction labels and a separate recorded-sex output. Compared against waveform models with a cardiologist-read holdout, external German PTB-XL and print/image sets. Introduced offsets and ordinary plot color schemes as format variations. / 用不同版型轉繪 2,228,236 筆巴西十二導程 ECG，訓練影像 CNN 預測六種節律與傳導標籤及另一性別輸出。與波形模型比較，評估包含醫師判讀保留集、德國 PTB-XL 及紙本／影像資料。以時間起點偏移及常見圖面色彩作格式變化。
- **Reported findings and limitations / 原文結果與限制** · The paper reports high discrimination within its six-label mapping and comparisons favoring the image model in its settings. Architectures, layout transformations and target definitions delimit inference. The format perturbations retain a full rendered trace. / 論文在自身六標籤映射下報告較佳判別力，且自己的比較偏向影像模型；推論受架構、版型轉換及目標定義限制。格式擾動保留完整繪製波形。
- **Use in this thesis / 論文用途** · Direct comparative precedent for waveform versus image ECG classification. Cite separately for time-offset and color-style robustness, which address different interventions from D5. / 是 ECG 波形與影像分類直接比較的先例。可另引為時間起點及圖面配色穩健性參考；介入內容與 D5 不同。

## C. Waveform and image-based representations / 波形與影像式表示

### C01

**ECG image diagnosis across cohorts**
Sangha V, Nargesi AA, Dhingra LS, Khunte A, Mortazavi BJ, Ribeiro AH, Banina E, Adeola O, Garg N, Brandt CA, Miller EJ, Ribeiro ALP, Velazquez EJ, Giatti L, Barreto SM, Foppa M, Yuan N, Ouyang D, Krumholz HM, Khera R. Detection of Left Ventricular Systolic Dysfunction From Electrocardiographic Images. *Circulation*. 2023;148(9):765–777.

- **Type and verification / 類型與查核** · Primary empirical or technical article, peer reviewed / 一手實證或技術論文，同儕審查. Full text / 全文. [Official record / 正式紀錄](https://www.ahajournals.org/doi/10.1161/CIRCULATIONAHA.122.062646) · [DOI 10.1161/CIRCULATIONAHA.122.062646](https://doi.org/10.1161/CIRCULATIONAHA.122.062646) · [Verification source / 查核來源](https://pmc.ncbi.nlm.nih.gov/articles/PMC10982757/).
- **Cohort, inputs, outcome and evaluation / 群體、輸入、終點與評估** · Printed-format representations of 12-lead ECGs linked to echocardiography. Trained at Yale New Haven Hospital and tested on independent institutional and population/community cohorts and multiple layouts. Outcome was low left-ventricular ejection fraction (LVEF). / 以十二導程紙本格式影像連結心臟超音波。於 Yale New Haven Hospital 訓練，並於獨立機構及社區群體與多種版型測試。終點為低左心室射出分率。
- **Reported findings and limitations / 原文結果與限制** · Reported discrimination across multiple cohorts and formats for the linked LVEF endpoint. Study-specific timing windows, cohorts and rendering constraints govern transfer. / 針對配對 LVEF 終點在不同群體與格式皆報告判別表現；移轉受配對時窗、研究群體和影像生成條件限制。
- **Use in this thesis / 論文用途** · Shows image input and an independent clinical reference can be paired. The target differs from the five PTB-XL superclasses. / 說明影像輸入可和獨立臨床參考配對；其終點有別於 PTB-XL 五大標籤。

### C02

**ECG rasterization and simulated artifacts**
Kodthalu Shivashankara K, Deepanshi, Mehri Shervedani A, Clifford GD, Reyna MA, Sameni R. ECG-Image-Kit: a synthetic image generation toolbox to facilitate deep learning-based electrocardiogram digitization. *Physiological Measurement*. 2024;45:055019.

- **Type and verification / 類型與查核** · Primary empirical or technical article, peer reviewed / 一手實證或技術論文，同儕審查. Full text / 全文. [Official record / 正式紀錄](https://iopscience.iop.org/article/10.1088/1361-6579/ad4954) · [DOI 10.1088/1361-6579/ad4954](https://doi.org/10.1088/1361-6579/ad4954) · [Verification source / 查核來源](https://pmc.ncbi.nlm.nih.gov/articles/PMC11135178/pdf/).
- **Cohort, inputs, outcome and evaluation / 群體、輸入、終點與評估** · Toolbox renders sampled ECGs with controllable grids, layout, image properties and imaging artifacts. Demonstrations use paired signal-derived images and evaluate recovery of the underlying traces and ECG intervals. / 工具將取樣 ECG 繪為可控制格線、版型、影像屬性及成像偽影的影像。示範用波形與衍生影像配對，評估波形及 ECG 間期的還原。
- **Reported findings and limitations / 原文結果與限制** · Shows a design for measuring digitization errors under configurable printing and scanning conditions. Synthetic effects and signal recovery metrics have limited transfer to disease classification. / 提供在可設定列印與掃描條件下量測數位化誤差的設計。模擬偽影及波形還原指標對疾病分類的移轉有限。
- **Use in this thesis / 論文用途** · Justifies stating resolution, grid, spacing, amplitude scale and clipping when documenting N16. Does not quantify the impact of N16's chosen display range. / 可支持 N16 交代解析度、格線、間隔、振幅標尺及截斷；N16 所選顯示範圍的效應需由專案另行量化。

### C03

**Paired ECG images with acquisition artifacts**
Reyna MA, Deepanshi, Weigle AT, Koscova Z, Campbell K, Kodthalu Shivashankara K, Saghafi S, Nikookar S, Motie-Shirazi M, Kiarashi Y, Seyedi S, Hassannia M, Bjørnstad AM, Stenhede E, Ranjbar A, Clifford GD, Sameni R. ECG-image-database: large-scale paired ECG images and time-series with real-world artifacts; a foundation for computerized ECG digitization and analysis. *Physiological Measurement*. 2026;47:075015.

- **Type and verification / 類型與查核** · Primary data descriptor, peer reviewed / 一手資料論文，同儕審查. Full text / 全文. [Official record / 正式紀錄](https://iopscience.iop.org/article/10.1088/1361-6579/ae85b2) · [DOI 10.1088/1361-6579/ae85b2](https://doi.org/10.1088/1361-6579/ae85b2) · [Verification source / 查核來源](https://pmc.ncbi.nlm.nih.gov/articles/PMC13402943/pdf/).
- **Cohort, inputs, outcome and evaluation / 群體、輸入、終點與評估** · ECG images from Emory Healthcare, PTB-XL and Akershus University Hospital are paired with underlying time-series. Image variants reflect printing, scanning, mobile capture and other real artifacts. Evaluation emphasis is digitization benchmarking. / 將 Emory Healthcare、PTB-XL 與 Akershus University Hospital 的 ECG 影像配對至其原始時序。影像變體呈現印刷、掃描、手機拍攝等實際偽影；著重數位化基準。
- **Reported findings and limitations / 原文結果與限制** · Multiple images can share a parent waveform. Release is useful for testing device/format robustness with matched signal references. The PTB-XL source component can overlap a thesis source cohort. / 多張影像可源於同一波形。可用配對波形檢驗設備與格式穩健性；其中 PTB-XL 部分可能與論文來源重疊。
- **Use in this thesis / 論文用途** · Use for an image shift plan and split by parent ECG and patient before data augmentation. It cannot by itself validate physiological colors. / 適用於影像偏移規劃；增強前依來源 ECG 與病人切分。生理著色有效性仍需另外檢驗。

### C04

**Controlled input-resolution study in ECG images**
Sau A, Zeidaabadi B, Patlatzoglou K, Pastika L, Ribeiro AH, Sabino E, Peters NS, Ribeiro ALP, Kramer DB, Waks JW, Ng FS. A comparison of artificial intelligence–enhanced electrocardiography approaches for the prediction of time to mortality using electrocardiogram images. *European Heart Journal – Digital Health*. 2025;6(2):180–189.

- **Type and verification / 類型與查核** · Primary empirical or technical article, peer reviewed / 一手實證或技術論文，同儕審查. Full text / 全文. [Official record / 正式紀錄](https://academic.oup.com/ehjdh/article/6/2/180/7903004) · [DOI 10.1093/ehjdh/ztae090](https://doi.org/10.1093/ehjdh/ztae090) · [Verification source / 查核來源](https://pmc.ncbi.nlm.nih.gov/articles/PMC11914724/).
- **Cohort, inputs, outcome and evaluation / 群體、輸入、終點與評估** · Compared native and digitized 1D ECGs and 2D PDF-derived images for time to mortality using a BIDMC cohort (1,163,401 ECGs; 189,539 people) and two external Brazilian cohorts. Trained image CNNs at different pixel dimensions; tested grid and signal format effects. / 以 BIDMC 群體（189,539 人、1,163,401 筆 ECG）及兩個巴西外部群體，比較原生與數位化一維 ECG 及 PDF 衍生二維影像預測死亡時間；以不同像素尺寸訓練影像 CNN，並評估格線及訊號格式。
- **Reported findings and limitations / 原文結果與限制** · Image performance gradually declined as resolution was reduced, with a larger drop below 27 × 76 pixels in their analysis. Several native/digitized/image systems had similar discrimination for this outcome. Resolution interacts with lead layout and the survival target. / 影像解析度降低時效能逐漸下降，該分析在 27 × 76 像素以下下降較明顯。數個原生／數位化／影像系統對此結局的判別表現接近。解析度影響與導程配置及存活分析終點相關。
- **Use in this thesis / 論文用途** · A direct resolution sensitivity precedent. It cannot establish that N16's raster size or amplitude range is optimal for five-label classification. / 是解析度敏感度的直接先例；無法據此判定 N16 的柵格尺寸或振幅範圍對五標籤分類最佳。

## D. Color encoding and pseudocoloring / 色彩編碼與偽彩色

### D01

**PTB-XL demographic and derived-feature coloring**
Chen WW, Tseng CC, Huang CC, Lu HHS. Improving deep-learning electrocardiogram classification with an effective coloring method. *Artificial Intelligence in Medicine*. 2024;149:102809.

- **Type and verification / 類型與查核** · Primary empirical or technical article, peer reviewed / 一手實證或技術論文，同儕審查. Full text, author-supplied PDF / 全文，作者提供的 PDF. [Official record / 正式紀錄](https://www.sciencedirect.com/science/article/pii/S0933365724000514) · [DOI 10.1016/j.artmed.2024.102809](https://doi.org/10.1016/j.artmed.2024.102809) · [Verification source / 查核來源](https://pubmed.ncbi.nlm.nih.gov/38462295/).
- **Cohort, inputs, outcome and evaluation / 群體、輸入、終點與評估** · Selected 14,967 PTB-XL ECGs from 13,555 patients, with 10,476/2,246/2,245 ECGs for internal training/validation/test. Evaluated binary, 5-class and 15-class tasks using trace-level coloring. Its 12-feature setting incorporated four patient measurements and eight ECG-derived features assigned to leads by importance. Comparators included uncolored, single-color, reverse feature-to-lead ranking and a numerical dual-input model. Separately tested age/sex coloring for binary MI on PTB Diagnostic ECG Database. / 由 13,555 名病人選取 14,967 筆 PTB-XL ECG，內部訓練／驗證／測試各 10,476／2,246／2,245 筆。使用整條導程波形配色評估二元、5 類及 15 類任務。12 特徵設定以重要度將四項病人測量及八項 ECG 衍生特徵分配至導程。比較未著色、單色、反向特徵與導程排序及數值雙輸入；另在 PTB Diagnostic 用年齡與性別著色作二元 MI 評估。
- **Reported findings and limitations / 原文結果與限制** · Reported approximate AUROC gains of 1%–6% across its tasks. The direction and effect depend on backbone, palette and comparator. The dual-input architecture uses a different path, and the reverse rank control changes feature assignment across leads. Availability and outcome relationships of the ECG-derived features matter. / 作者報告各任務約 1%–6% AUROC 提升；方向及幅度依骨幹、調色盤與對照而異。雙輸入採不同處理路徑，反向排序改變特徵與導程的搭配；應留意 ECG 衍生特徵的可用性及與目標的關係。
- **Use in this thesis / 論文用途** · Closest precedent for lead-level feature coloring, a numerical comparison and a pairing perturbation. Keep its task-specific findings separate from D1 morphology-aligned, nonexclusive labels and within-lead displacement. / 是導程層級特徵著色、數值對照及配對擾動的直接先例；任務結果應與 D1 的形態位置對齊、可共存標籤與導程內移位分開。

### D02

**QT pseudocolor for human readers**
Alahmadi A, Davies A, Vigo M, Jay C. Pseudo-colouring an ECG enables lay people to detect QT-interval prolongation regardless of heart rate. *PLOS ONE*. 2020;15(8):e0237854.

- **Type and verification / 類型與查核** · Primary empirical or technical article, peer reviewed / 一手實證或技術論文，同儕審查. Full text / 全文. [Official record / 正式紀錄](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0237854) · [DOI 10.1371/journal.pone.0237854](https://doi.org/10.1371/journal.pone.0237854) · [Verification source / 查核來源](https://pmc.ncbi.nlm.nih.gov/articles/PMC7451551/pdf/).
- **Cohort, inputs, outcome and evaluation / 群體、輸入、終點與評估** · Reader experiment with 43 lay participants and 40 selected ECGs from 17 people. The pseudocolor follows a heart-rate-dependent QT nomogram. Participants categorized normal/abnormal QT across display conditions, heart rates and T-wave morphologies. / 43 位非專業讀者判讀從 17 人選出的 40 筆 ECG。偽彩色依心率調整的 QT 列線圖；讀者在不同顯示、心率及 T 波形態條件下判讀 QT 正常／異常。
- **Reported findings and limitations / 原文結果與限制** · Participants identified prolonged QT more accurately with color in this task. Labels are nomogram-defined. The selected, enriched stimuli and lay-reader design address visual perception rather than clinical accuracy or model performance. / 在此任務下加色可提高讀者辨識延長 QT 的準確度。標籤由列線圖定義，經篩選且富集的案例及非專業讀者設計主要反映視覺判讀。
- **Use in this thesis / 論文用途** · Peer-reviewed prior art for mapping physiological timing to color. Cite it ahead of any statement about the origin of physiology-informed color. / 將生理時序映射至色彩的同儕審查先例；若討論生理導向著色的研究脈絡應優先引述。

### D03

**Rule-based personalized QT pseudocolor**
Alahmadi A, Davies A, Vigo M, Jay C. Personalized, intuitive & visual QT-prolongation monitoring using patient-specific QTc threshold with pseudo-coloring and explainable AI. *Journal of Electrocardiology*. 2023;81:218–223.

- **Type and verification / 類型與查核** · Primary empirical or technical article, peer reviewed / 一手實證或技術論文，同儕審查. Abstract and citation metadata / 摘要及書目中繼資料. [Official record / 正式紀錄](https://www.sciencedirect.com/science/article/pii/S0022073623002224) · [DOI 10.1016/j.jelectrocard.2023.09.012](https://doi.org/10.1016/j.jelectrocard.2023.09.012) · [Verification source / 查核來源](https://pubmed.ncbi.nlm.nih.gov/37837739/).
- **Cohort, inputs, outcome and evaluation / 群體、輸入、終點與評估** · 5,050 ECGs from healthy volunteers in a QT-prolonging drug/placebo trial. Evaluated rule-based ECG pseudocoloring against personalized QTc cutoff examples and compared the approach with the earlier nomogram-based method. / 使用健康受試者接受延長 QT 藥物或安慰劑試驗的 5,050 筆 ECG。評估以個別 QTc 界值示範的規則式偽彩色，與較早的列線圖方法比較。
- **Reported findings and limitations / 原文結果與限制** · For the examples of ΔQTc >60 ms and QTc >500 ms, the abstract reports sensitivity of 0.95 and 0.79 and specificity of 0.95 and 0.98, respectively. The cutoffs define the evaluated QT endpoint; selected drug-trial ECGs and derived QT labels limit inference about real-world arrhythmia outcomes. / 以 ΔQTc >60 毫秒與 QTc >500 毫秒兩種範例，摘要報告敏感度分別為 0.95、0.79，特異度為 0.95、0.98。各界值定義評估終點；受控藥物試驗與衍生 QT 標籤限制對實際心律不整結局的推論。
- **Use in this thesis / 論文用途** · Supports rule-based clinical feature coloring as prior art. The method and target differ from a five-label CNN with fiducial-aligned trace colors. / 可支持規則式臨床特徵著色的先例；方法及目標有別於按特徵點著色的五標籤 CNN。

### D04

**Few-shot QT pseudocolor preprint**
Alahmadi A, Hasan M. Human-like visual computing advances explainability and few-shot learning in deep neural networks for complex physiological data. *arXiv*. 2025;2512.22349v1.

- **Type and verification / 類型與查核** · Primary preprint, journal peer review unverified / 一手預印本，尚未查實期刊同儕審查. Full text / 全文. [Official record / 正式紀錄](https://arxiv.org/abs/2512.22349) · [DOI 10.48550/arXiv.2512.22349](https://doi.org/10.48550/arXiv.2512.22349) · [Verification source / 查核來源](https://arxiv.org/html/2512.22349v1).
- **Cohort, inputs, outcome and evaluation / 群體、輸入、終點與評估** · Evaluated prototypical-network/ResNet-18 learning on monochrome and QT-colored images of single beats and full 10-second lead-II traces. It uses 5,050 ECGRDVQ ECGs from 22 trial participants. Target is binary QT–heart rate nomogram risk. / 以原型網路與 ResNet-18 比較單一心搏與完整 10 秒第二導程的灰階與 QT 偽彩色圖。來自 ECGRDVQ 22 名試驗受試者、5,050 筆 ECG，目標為 QT－心率列線圖二元風險。
- **Reported findings and limitations / 原文結果與限制** · Authors report improved few-shot classification and example explanation localization with color. The risk rule is related to the encoding, and repeated observations from a small trial cohort limit extrapolation. / 作者報告著色下少樣本分類及示例解釋定位較佳。風險規則與編碼相關，小型試驗群體的重複紀錄限制外推。
- **Use in this thesis / 論文用途** · A directly relevant precedent for physiology-derived color fed into deep models. The DOI identifies the arXiv deposit, whose peer review remains unverified. / 生理衍生色彩作為深度模型輸入的直接先例。DOI 指向 arXiv 存檔，同儕審查出版尚未查實。

### D05

**QT pseudocolor external-validation preprint**
Hutchinson L, Nkgari M, Alahmadi A. Clinically Informed Colour Encoding Improves the Localisation and Stability of Explanations in Deep Learning ECG Models: External Validation in a UK Biobank Epilepsy Cohort. *arXiv*. 2026;2611.09971v1.

- **Type and verification / 類型與查核** · Primary preprint, journal peer review unverified / 一手預印本，尚未查實期刊同儕審查. Full text, accessible copy of the preprint / 全文，預印本副本. [Official record / 正式紀錄](https://arxiv.org/abs/2611.09971) · [Verification source / 查核來源](https://borowiecki.dev/pdf/2611.09971).
- **Cohort, inputs, outcome and evaluation / 群體、輸入、終點與評估** · Matched residual models used monochrome or QT-area pseudocolor single-beat images. Training used ECGRDVQ (22 participants). External application without tuning used 873 and 168 participants at two UK Biobank visits in an epilepsy cohort. Target was derived QT-nomogram risk. Eight attribution methods were compared. / 配對殘差模型用單心搏灰階或 QT 區域偽彩影像。訓練採 ECGRDVQ（22 人），無調參外部應用在 UK Biobank 癲癇群體兩次訪視（873、168 人）。目標是 QT 列線圖衍生風險，並比較八種歸因方法。
- **Reported findings and limitations / 原文結果與限制** · Reported visit-specific beat AUROCs of 0.903/0.914 for color and 0.719/0.720 for monochrome, with generally better localization and stability. Color encodes a rule used to create the label. Small positive participant counts and a proxy target limit clinical inference. Visits can include repeated participants. / 報告兩次訪視心搏層級 AUROC 為彩色 0.903／0.914、灰階 0.719／0.720，定位與穩定性整體較佳。配色包含建構標籤所用規則；陽性人數少、終點為替代指標，且兩訪視可有重複病人。
- **Use in this thesis / 論文用途** · Cite as a close ML attribution precedent with a different endpoint and representation. The arXiv mirror displayed a pending DOI; cite the arXiv ID until registration is verified. / 可引為相近的機器學習歸因先例，並交代其不同終點與表示方式。鏡像顯示 DOI 待註冊，查實前使用 arXiv 識別碼。

### D06

**Clinical-variable coloring critical review**
Chen WW, Wu JCH, Lu HHS. Color-Encoded Electrocardiography for Deep Learning: Clinical-Variable Encoding, Multimodal Comparators, and Atrial Fibrillation Evidence. *Kaohsiung Journal of Medical Sciences*. 2026. Online ahead of issue assignment; e70335.

- **Type and verification / 類型與查核** · Secondary review, peer-reviewed journal / 二手回顧，同儕審查期刊. Full text / 全文. [Official record / 正式紀錄](https://onlinelibrary.wiley.com/doi/10.1002/kjm2.70335) · [DOI 10.1002/kjm2.70335](https://doi.org/10.1002/kjm2.70335) · [Verification source / 查核來源](https://pmc.ncbi.nlm.nih.gov/articles/PMC13885746/).
- **Cohort, inputs, outcome and evaluation / 群體、輸入、終點與評估** · Focused critical review of clinical-variable ECG trace coloring, numerical multimodal ECG comparators and AF-related status in sinus rhythm, drawing on searches across three bibliographic sources. Two 2024 primary anchors include D01 and E01. / 以三個書目來源檢索，聚焦臨床變數導程著色、數值多模態 ECG 對照及竇性心律期間的 AF 相關狀態。2024 年兩篇核心一手研究為 D01 與 E01。
- **Reported findings and limitations / 原文結果與限制** · Concludes feasibility while matched-input superiority and prospective effectiveness remain unestablished. Its focused selection and scope concern patient-variable encoding. It supplies no independent effect estimate. / 結論支持可行性；同等輸入下的優勢及前瞻性效益仍未建立。選文與範圍聚焦病人變數編碼，未提供獨立效應估計。
- **Use in this thesis / 論文用途** · Use as a secondary synthesis and for matched comparator design. Cite the primary studies for all numeric claims and QT sources for physiological pseudocolor. / 用於二手整合及設計配對對照。數值主張使用一手研究，生理偽彩引 QT 一手來源。

### D07

**Fixed lead-to-RGB encoding for QRS duration**
Abdel-Rahman S, Antiperovitch P, Tang A, Daoud MI, Parsa V, Lacefield JC. Faster R-CNN approach for estimating global QRS duration in electrocardiograms with a limited quantity of annotated data. *Computers in Biology and Medicine*. 2025;192(Pt A):110200.

- **Type and verification / 類型與查核** · Primary empirical or technical article, peer reviewed / 一手實證或技術論文，同儕審查. Abstract and citation metadata / 摘要及書目中繼資料. [Official record / 正式紀錄](https://www.sciencedirect.com/science/article/pii/S0010482525005517) · [DOI 10.1016/j.compbiomed.2025.110200](https://doi.org/10.1016/j.compbiomed.2025.110200) · [Verification source / 查核來源](https://pubmed.ncbi.nlm.nih.gov/40286493/).
- **Cohort, inputs, outcome and evaluation / 群體、輸入、終點與評估** · 258 10-second 12-lead ECGs from 140 heart-failure outpatients. Compared binary per-lead beat images and RGB images mapping fixed lead triplets to channels for global QRS duration. Five-fold cross-validation plus an independent public dataset. / 使用 140 名心衰竭門診病人的 258 筆 10 秒十二導程 ECG；比較單導程二值心搏圖與將固定三導程分配至 RGB 通道的影像，估計整體 QRS 時間。採五折交叉驗證及一個獨立公開資料集。
- **Reported findings and limitations / 原文結果與限制** · The abstract reports best results with VGG-19 using RGB images. The comparison changes lead grouping and representation. QRS duration estimation is a different target from disease classification. / 摘要報告 VGG-19 配 RGB 影像表現最佳。比較同時改變導程組合及表示方式，QRS 時間估計有別於疾病分類。
- **Use in this thesis / 論文用途** · Direct evidence that prior research used fixed lead-identity color channels. Distinguish those channels from N16's time-local component labels. / 證實已有以固定導程作色彩通道的研究；應與 N16 沿時間局部標示波形構件區分。

## E. Demographic information and multimodal fusion / 人口學資訊與多模態融合

### E01

**Age-colored ECG plus numerical fusion for AF-associated status**
Chen WW, Liu CM, Tseng CC, Huang CC, Wu IC, Chen PF, Chang SL, Lin YJ, Lo LW, Chung FP, Chao TF, Tuan TC, Liao JN, Lin CY, Chang TY, Kuo L, Wu CI, Liu SH, Wu JCH, Hu YF, Chen SA, Lu HHS. Identifying the presence of atrial fibrillation during sinus rhythm using a dual-input mixed neural network with ECG coloring technology. *BMC Medical Research Methodology*. 2024;24:318.

- **Type and verification / 類型與查核** · Primary empirical or technical article, peer reviewed / 一手實證或技術論文，同儕審查. Full text / 全文. [Official record / 正式紀錄](https://link.springer.com/article/10.1186/s12874-024-02421-0) · [DOI 10.1186/s12874-024-02421-0](https://doi.org/10.1186/s12874-024-02421-0).
- **Cohort, inputs, outcome and evaluation / 群體、輸入、終點與評估** · Single-center Taipei Veterans General Hospital cohort of 38,871 sinus-rhythm 12-lead ECGs from 13,930 patients. Dual-input model combined age-colored trace images with numerical demographics. Outcome was AF-associated status inferred from documented ECGs/records. Patient-grouped split and separate 2018 cohort. / 台北榮民總醫院單中心 13,930 名病人、38,871 筆十二導程竇性心律 ECG。雙輸入結合年齡著色影像與數值人口學資料，目標為有紀錄支持的 AF 相關狀態。採病人分組並另取 2018 年群體。
- **Reported findings and limitations / 原文結果與限制** · On the separate evaluation, AUROC was 0.834 for the combined model and 0.758 for the signal CNN. Input data and network differed. The retrospective target and hospital cohort limit inference about incident AF screening. / 在獨立時間資料上，合併模型 AUROC 0.834，訊號 CNN 0.758。輸入資訊及架構均有差異；回溯性目標及單一醫院群體限制對新發 AF 篩檢的推論。
- **Use in this thesis / 論文用途** · Supports demographic multimodal feasibility and illustrates why an age-color arm and demographic fusion arm need an information-matched design. / 支持人口學多模態可行性，也說明比較年齡著色及人口學融合時為何應使資訊等量。

### E02

**P–QRS–T as engineered numerical features**
Nayyab R, Waris A, Zaheer I, Khan MJ, Hazzazi F, Ijaz MA, Ashraf H, Gilani SO. Enhancing ECG disease detection accuracy through deep learning models and P-QRS-T waveform features. *PLOS ONE*. 2025;20(6):e0325358.

- **Type and verification / 類型與查核** · Primary empirical or technical article, peer reviewed / 一手實證或技術論文，同儕審查. Full text / 全文. [Official record / 正式紀錄](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0325358) · [DOI 10.1371/journal.pone.0325358](https://doi.org/10.1371/journal.pone.0325358) · [Verification source / 查核來源](https://pmc.ncbi.nlm.nih.gov/articles/PMC12151347/).
- **Cohort, inputs, outcome and evaluation / 群體、輸入、終點與評估** · Selected 100-Hz PTB-XL recordings. Extracted P–QRS–T morphology, interval and amplitude features and evaluated CNN and DNN multi-class classifiers with SMOTE-NC and five-fold cross-validation. / 使用選取的 100 Hz PTB-XL 紀錄，擷取 P–QRS–T 形態、間期及振幅特徵，以 SMOTE-NC 與五折交叉驗證評估 CNN 及 DNN 多類別分類。
- **Reported findings and limitations / 原文結果與限制** · Reports gains for underrepresented MI and HYP classes with its balancing approach. The estimates depend on diagnosis selection, feature availability, resampling and its multiclass evaluation protocol. / 作者報告其平衡方法下較少數的 MI 及 HYP 類別表現提升。估計值依診斷篩選、特徵可用性、重抽樣與多類別評估流程而異。
- **Use in this thesis / 論文用途** · Cite as prior work for feature-based morphology input. Its inputs differ from D1 masks and D2 fixed-slot colors. / 可引用為形態特徵輸入先例，並交代與 D1 位置遮罩及 D2 固定區段著色的差異。

### E03

**Informative missingness in clinical ML**
Che Z, Purushotham S, Cho K, Sontag D, Liu Y. Recurrent Neural Networks for Multivariate Time Series with Missing Values. *Scientific Reports*. 2018;8:6085.

- **Type and verification / 類型與查核** · Primary empirical or technical article, peer reviewed / 一手實證或技術論文，同儕審查. Full text / 全文. [Official record / 正式紀錄](https://www.nature.com/articles/s41598-018-24271-9) · [DOI 10.1038/s41598-018-24271-9](https://doi.org/10.1038/s41598-018-24271-9) · [Verification source / 查核來源](https://pmc.ncbi.nlm.nih.gov/articles/PMC5904216/pdf/).
- **Cohort, inputs, outcome and evaluation / 群體、輸入、終點與評估** · GRU-D uses the values, observation masks and elapsed times of multivariate series. Evaluations include PhysioNet 2012 and MIMIC-III ICU data for tasks such as inpatient mortality; compares handling of missing values. / GRU-D 用於多變量時序，輸入包含數值、觀測遮罩及經過時間；在 PhysioNet 2012、MIMIC-III 重症資料評估住院死亡等任務，比較缺失處理。
- **Reported findings and limitations / 原文結果與限制** · Observation patterns can improve prediction in those settings. The source of ICU measurement missingness can differ from ECG delineator rejection, and model use or failure modes depend on context. / 在該等情境中，觀測模式可增加可預測資訊。加護檢驗缺失來源可能不同於 ECG 分段拒絕；模型利用方式及失效機制須依場景判斷。
- **Use in this thesis / 論文用途** · Establishes a related principle for explicit missing codes and audit-only controls. N16S is the direct source for local associations. / 支持明確編碼缺失並設對照查核的原則；本專案關聯以 N16S 為直接來源。

## F. Physiological delineation and ECGDeli / 生理分段及 ECGDeli

### F01

**ECGDeli toolbox**
Pilia N, Nagel C, Lenis G, Becker S, Dössel O, Loewe A. ECGdeli – An open source ECG delineation toolbox for MATLAB. *SoftwareX*. 2021;13:100639.

- **Type and verification / 類型與查核** · Primary empirical or technical article, peer reviewed / 一手實證或技術論文，同儕審查. Full text / 全文. [Official record / 正式紀錄](https://www.sciencedirect.com/science/article/pii/S2352711020303526) · [DOI 10.1016/j.softx.2020.100639](https://doi.org/10.1016/j.softx.2020.100639) · [Verification source / 查核來源](https://publikationen.bibliothek.kit.edu/en/1000128293).
- **Cohort, inputs, outcome and evaluation / 群體、輸入、終點與評估** · Filtered ECG waveforms yield P/QRS/T onsets, peaks and offsets. It benchmarks timing agreement against clinician fiducials in the 105-signal QT Database and compares open delineation methods. / 由濾波 ECG 波形產生 P／QRS／T 的起點、峰值與終點，以 QT Database 105 筆訊號的臨床特徵點評估時間一致性，並比較開源分段方法。
- **Reported findings and limitations / 原文結果與限制** · Authors report median timing differences under four samples (16 ms) for P and QRS markers and 5, 2, 7 samples for T onset, peak and offset. There were boundary outliers. P/T searches conditioned on QRS can mark an atypical or absent component; results depend on the reference and beat selection. / 作者報告 P 與 QRS 特徵點時間差中位數小於四點（16 毫秒），T 起點、峰值、終點各為 5、2、7 點，並可見邊界離群差異。依 QRS 搜尋 P／T 時可能標出非典型或缺如構件；結果依參考資料與心搏選取而變。
- **Use in this thesis / 論文用途** · Name the algorithm for N16 fiducials. Explain the separate project rules for beat matching, conflict neutrality and the inferred ST interval. / 註明 N16 特徵點演算法，並另述專案的心搏配對、衝突中立化及 ST 推定規則。

### F02

**Independent ECG delineation reference dataset**
Kalyakulina AI, Yusipov II, Moskalenko VA, Nikolskiy AV, Kosonogov KA, Osipov GV, Zolotykh NYu, Ivanchenko MV. LUDB: A New Open-Access Validation Tool for Electrocardiogram Delineation Algorithms. *IEEE Access*. 2020;8:186181–186190.

- **Type and verification / 類型與查核** · Primary data descriptor, peer reviewed / 一手資料論文，同儕審查. Official release or resource documentation / 官方版本或資源文件. [Official record / 正式紀錄](https://doi.org/10.1109/ACCESS.2020.3029211) · [DOI 10.1109/ACCESS.2020.3029211](https://doi.org/10.1109/ACCESS.2020.3029211) · [Verification source / 查核來源](https://physionet.org/content/ludb/1.0.1/).
- **Cohort, inputs, outcome and evaluation / 群體、輸入、終點與評估** · The accompanying official resource documents 200 ten-second, 500-Hz 12-lead recordings with lead-by-lead cardiologist P/QRS/T boundaries and peaks. It includes healthy volunteers and patients with several cardiac conditions. / 官方伴隨資源說明 200 筆 10 秒、500 Hz 十二導程紀錄，含心臟科醫師逐導程標註 P／QRS／T 邊界與峰值。包含健康志願者及多種心臟疾病病人。
- **Reported findings and limitations / 原文結果與限制** · Provides annotation reference data for a delineator benchmark. The cohort is limited in size and acquisition settings, and has no expert boundaries for the N16 recordings. Here the release documentation and linked journal citation were checked. / 提供分段基準參考；族群規模及設備有限，未提供 N16 紀錄的專家邊界。此處核對官方版本說明與其期刊引用。
- **Use in this thesis / 論文用途** · Useful independent benchmark before a separate, blinded sample of N16 cases is adjudicated. / 可作為獨立分段基準，另需對 N16 抽樣案例進行盲性判讀。

### F03

**AHA ECG acquisition and waveform technology**
Kligfield P, Gettes LS, Bailey JJ, Childers R, Deal BJ, Hancock EW, van Herpen G, Kors JA, Macfarlane P, Mirvis DM, Pahlm O, Rautaharju P, Wagner GS. Recommendations for the standardization and interpretation of the electrocardiogram: part I: the electrocardiogram and its technology. *Circulation*. 2007;115(10):1306–1324.

- **Type and verification / 類型與查核** · Society guideline or expert consensus, published in journal / 學會指引或專家共識，刊於期刊. Full text / 全文. [Official record / 正式紀錄](https://www.ahajournals.org/doi/10.1161/CIRCULATIONAHA.106.180200) · [DOI 10.1161/CIRCULATIONAHA.106.180200](https://doi.org/10.1161/CIRCULATIONAHA.106.180200) · [Verification source / 查核來源](https://www.ahajournals.org/doi/pdf/10.1161/CIRCULATIONAHA.106.180200).
- **Cohort, inputs, outcome and evaluation / 群體、輸入、終點與評估** · AHA/ACCF/HRS scientific statement covering ECG technology, leads, electrode placement, sampling, signal processing and display. Recommendations draw on evidence and expert standards. No model cohort or classifier endpoint. / AHA／ACCF／HRS 科學聲明，涵蓋 ECG 技術、導程、電極放置、取樣、訊號處理與顯示。依證據與專家標準編製，無模型群體或分類終點。
- **Reported findings and limitations / 原文結果與限制** · Documents how acquisition, filtering and waveform presentation affect measurements. The standard does not audit the project's voltage scaling or particular renderer. / 說明擷取、濾波及波形呈現如何影響量測；專案的電壓校正與繪圖程式須另行查核。
- **Use in this thesis / 論文用途** · Use for ECG signal integrity and physical unit documentation. Evaluate the project transfer function and clipping using its own traces, gain and baseline records. / 用於 ECG 訊號完整性與物理單位說明。以專案自身波形、增益及基線紀錄評估轉換及截斷。

### F04

**AHA ST, T, U and QT interpretation**
Rautaharju PM, Surawicz B, Gettes LS. AHA/ACCF/HRS recommendations for the standardization and interpretation of the electrocardiogram: part IV: the ST segment, T and U waves, and the QT interval. *Circulation*. 2009;119(10):e241–e250.

- **Type and verification / 類型與查核** · Society guideline or expert consensus, published in journal / 學會指引或專家共識，刊於期刊. Full text / 全文. [Official record / 正式紀錄](https://www.ahajournals.org/doi/10.1161/CIRCULATIONAHA.108.191096) · [DOI 10.1161/CIRCULATIONAHA.108.191096](https://doi.org/10.1161/CIRCULATIONAHA.108.191096) · [Verification source / 查核來源](https://www.ahajournals.org/doi/pdf/10.1161/CIRCULATIONAHA.108.191096).
- **Cohort, inputs, outcome and evaluation / 群體、輸入、終點與評估** · AHA/ACCF/HRS scientific statement summarizing ECG measurement and interpretation of ventricular repolarization, including QT correction and U-wave distinctions. No new training/test cohort or model prediction target. / AHA／ACCF／HRS 科學聲明，整合心室再極化量測與判讀，包括 QT 校正及 U 波區辨。無新增訓練／測試群體或模型目標。
- **Reported findings and limitations / 原文結果與限制** · Emphasizes lead-dependent measurement, waveform context and limits of automated QT assessment. A clinically interpreted ST segment depends on baseline and precise timing. / 強調導程相依量測、波形脈絡及自動 QT 評估局限。臨床 ST 判讀需基線與明確量測點。
- **Use in this thesis / 論文用途** · Anchor for wording on the J point, ST–T physiology and potassium-associated T/U changes. N16's inferred ST ink region is a derived annotation. / 用於 J 點、ST–T 生理與血鉀相關 T／U 波變化。N16 推定 ST 墨跡區域屬衍生標記。

## G. Grad-CAM and attribution faithfulness / Grad-CAM 與歸因忠實度

### G01

**Grad-CAM**
Selvaraju RR, Cogswell M, Das A, Vedantam R, Parikh D, Batra D. Grad-CAM: Visual Explanations from Deep Networks via Gradient-Based Localization. In: *2017 IEEE International Conference on Computer Vision*. 2017:618–626.

- **Type and verification / 類型與查核** · Primary conference paper, peer reviewed / 一手會議論文，同儕審查. Full text / 全文. [Official record / 正式紀錄](https://ieeexplore.ieee.org/document/8237336) · [DOI 10.1109/ICCV.2017.74](https://doi.org/10.1109/ICCV.2017.74) · [Verification source / 查核來源](https://openaccess.thecvf.com/content_ICCV_2017/html/Selvaraju_Grad-CAM_Visual_Explanations_ICCV_2017_paper.html).
- **Cohort, inputs, outcome and evaluation / 群體、輸入、終點與評估** · Vision research using convolutional feature maps and gradients of a target output. Tested coarse localization and explanatory displays for natural-image classification and related tasks. / 以卷積特徵圖與目標輸出梯度產生解釋；在自然影像分類及相關任務測試粗略定位與視覺顯示。
- **Reported findings and limitations / 原文結果與限制** · Provides a class-conditioned coarse map without retraining. Spatial resolution is limited by the selected layer. Results on natural images provide no ECG-specific validation. / 無須重新訓練即可產生類別條件化粗略圖；空間解析度取決於所選層，自然影像結果不提供 ECG 特定驗證。
- **Use in this thesis / 論文用途** · Cite for N14 algorithm, target logit, layer and upsampling. Test faithfulness and clinical concordance independently of visualization. / 用於 N14 歸因方法、目標 logit、選層與上採樣；另行檢驗忠實度及臨床一致性。

### G02

**Saliency randomization checks**
Adebayo J, Gilmer J, Muelly M, Goodfellow I, Hardt M, Kim B. Sanity Checks for Saliency Maps. *Advances in Neural Information Processing Systems*. 2018;31.

- **Type and verification / 類型與查核** · Primary conference paper, peer reviewed / 一手會議論文，同儕審查. Full text / 全文. [Official record / 正式紀錄](https://proceedings.neurips.cc/paper_files/paper/2018/hash/294a8ed24b1ad22ec2e7efea049b8737-Abstract.html) · [Verification source / 查核來源](https://proceedings.neurips.cc/paper_files/paper/2018/file/294a8ed24b1ad22ec2e7efea049b8737-Paper.pdf).
- **Cohort, inputs, outcome and evaluation / 群體、輸入、終點與評估** · Natural-image classification explainers were compared after changes to model parameters and training labels. Tasks assess dependence of the explanation on trained weights and the learned label relationship. / 在自然影像分類中改變模型權重與訓練標籤，觀察各歸因法對所學權重及標籤關係的依賴。
- **Reported findings and limitations / 原文結果與限制** · Some visually plausible maps were insensitive to these manipulations. Randomization probes necessary properties and is insufficient on its own to establish useful or clinically correct explanations. / 某些看似合理的圖對這些擾動不敏感。隨機化可檢查必要性質，仍需其他證據判定解釋是否有用或臨床正確。
- **Use in this thesis / 論文用途** · Use for N14's parameter-dependence check and for prospective reporting of repeatability, map similarity and sample counts. / 用於 N14 權重依賴檢查，以及後續預先規定重現性、熱圖相似度及樣本數。

### G03

**Feature removal and retraining benchmark**
Hooker S, Erhan D, Kindermans PJ, Kim B. A Benchmark for Interpretability Methods in Deep Neural Networks. *Advances in Neural Information Processing Systems*. 2019;32.

- **Type and verification / 類型與查核** · Primary conference paper, peer reviewed / 一手會議論文，同儕審查. Full text / 全文. [Official record / 正式紀錄](https://proceedings.neurips.cc/paper_files/paper/2019/hash/fe4b8556000d0f0cae99daa5c5c5a410-Abstract.html) · [Verification source / 查核來源](https://proceedings.neurips.cc/paper/2019/file/fe4b8556000d0f0cae99daa5c5c5a410-Paper.pdf).
- **Cohort, inputs, outcome and evaluation / 群體、輸入、終點與評估** · Natural-image benchmarks compare explanations by removing ranked features, then retraining and measuring classification deterioration relative to reference removal methods. / 在自然影像基準移除歸因排序的特徵，重新訓練後與參考移除方法比較分類效能下降。
- **Reported findings and limitations / 原文結果與限制** · Demonstrates that the evaluation procedure changes which explanations appear informative. Retraining and frozen-model occlusion address different questions. Occlusion artifacts can affect scores. / 說明評估流程可影響哪些解釋顯得有資訊。重新訓練與凍結模型遮蔽回答不同問題，遮蔽偽影可改變分數。
- **Use in this thesis / 論文用途** · Motivates matched perturbation controls and explicit discussion of out-of-distribution inputs. N14 evaluated frozen checkpoints. / 可支持配對擾動對照及資料分布外輸入的討論；N14 使用凍結檢查點。

### G04

**Clinically interpretable ECG image attribution**
Gliner V, Levy I, Tsutsui K, Rav Acha M, Schliamser J, Schuster A, Yaniv Y. Clinically meaningful interpretability of an AI model for ECG classification. *npj Digital Medicine*. 2025;8:109.

- **Type and verification / 類型與查核** · Primary empirical or technical article, peer reviewed / 一手實證或技術論文，同儕審查. Full text / 全文. [Official record / 正式紀錄](https://www.nature.com/articles/s41746-025-01467-8) · [DOI 10.1038/s41746-025-01467-8](https://doi.org/10.1038/s41746-025-01467-8) · [Verification source / 查核來源](https://www.nature.com/articles/s41746-025-01467-8.pdf).
- **Cohort, inputs, outcome and evaluation / 群體、輸入、終點與評估** · Evaluated pixel-Jacobian sensitivity visualizations for morphological and arrhythmogenic findings in digitized 12-lead ECGs, using 79,226 labelled scanned images and mobile-camera cohorts including labelled and unlabelled ECGs. / 以像素 Jacobian 敏感度呈現數位化十二導程 ECG 的形態與心律異常，包括 79,226 張有標籤掃描影像及有／無標籤手機拍攝群體。
- **Reported findings and limitations / 原文結果與限制** · Demonstrates feasibility of explanations expressed as ECG features amenable to clinical interpretation. It evaluates a different attribution algorithm and data/target setup; visual concordance does not prove faithfulness or impact on decisions. / 示範將解釋表達為臨床可判讀的 ECG 特徵。其歸因演算法、資料及目標有別；視覺一致性不足以證實忠實度或對決策的影響。
- **Use in this thesis / 論文用途** · Cite as an ECG-specific clinical review example, with relevance to a blinded review design for the thesis. / 可引為 ECG 歸因臨床複核的案例，供本論文盲性審閱設計參考。

## H. Posterior MI and genuine V7–V9 / 後壁心肌梗塞與實測 V7–V9

### H01

**ESC acute coronary syndrome guidance**
Byrne RA, Rossello X, Coughlan JJ, et al.; ESC Scientific Document Group. 2023 ESC Guidelines for the management of acute coronary syndromes. *European Heart Journal*. 2023;44(38):3720–3826.

- **Type and verification / 類型與查核** · Society guideline or expert consensus, published in journal / 學會指引或專家共識，刊於期刊. Full text / 全文. [Official record / 正式紀錄](https://academic.oup.com/eurheartj/article/44/38/3720/7243210) · [DOI 10.1093/eurheartj/ehad191](https://doi.org/10.1093/eurheartj/ehad191).
- **Cohort, inputs, outcome and evaluation / 群體、輸入、終點與評估** · Society guideline based on a clinical evidence synthesis for acute coronary syndromes. Section 3 addresses ECG evidence, additional leads and diagnostic context. No single ML cohort or prediction performance estimate. / 整合急性冠心症臨床證據之學會指引；第 3 節涵蓋心電圖、附加導程及診斷脈絡，無單一機器學習群體或效能估計。
- **Reported findings and limitations / 原文結果與限制** · Treats posterior ST elevation in V7–V9 and selected reciprocal V1–V3 patterns as suggestive of posterior coronary occlusion in context. The guideline addresses clinical acquisition and interpretation. / 將 V7–V9 後壁 ST 上升及特定 V1–V3 互反變化視為脈絡相符時的後壁冠狀動脈阻塞線索；指引針對臨床量測與判讀。
- **Use in this thesis / 論文用途** · Cite for the clinical role of genuine posterior leads. Adjudicated disease endpoints and waveform fidelity are separate validation questions. / 用於實測後壁導程的臨床角色；疾病終點判定與波形忠實度須分別驗證。

### H02

**Measured posterior leads and acute infarction**
Matetzky S, Freimark D, Feinberg MS, Novikov I, Rath S, Rabinowitz B, Kaplinsky E, Hod H. Acute myocardial infarction with isolated ST-segment elevation in posterior chest leads V7-9: “hidden” ST-segment elevations revealing acute posterior infarction. *Journal of the American College of Cardiology*. 1999;34(3):748–753.

- **Type and verification / 類型與查核** · Primary empirical or technical article, peer reviewed / 一手實證或技術論文，同儕審查. Abstract and citation metadata / 摘要及書目中繼資料. [Official record / 正式紀錄](https://www.jacc.org/doi/10.1016/S0735-1097%2899%2900249-1) · [DOI 10.1016/S0735-1097(99)00249-1](https://doi.org/10.1016/S0735-1097(99)00249-1) · [Verification source / 查核來源](https://pubmed.ncbi.nlm.nih.gov/10483956/).
- **Cohort, inputs, outcome and evaluation / 群體、輸入、終點與評估** · 33 consecutive selected patients with ischemic chest pain and ST elevation confined to genuine V7–V9, without standard-lead ST elevation. Included enzyme confirmation, early echocardiography and coronary angiography in 20. / 連續納入 33 名經篩選的缺血性胸痛病人，ST 上升限於實測 V7–V9；標準導程無 ST 上升。以酵素、早期超音波和其中 20 人的冠狀動脈攝影評估。
- **Reported findings and limitations / 原文結果與限制** · Enzymatic MI was confirmed in all selected cases. Selection on posterior positivity and lack of an unselected comparison cohort limit estimation of sensitivity or screening performance. / 所有被選入病例皆有酵素支持 MI。依後壁導程陽性選入且缺乏未經篩選的比較群體，因此敏感度與篩檢效能仍無法由此估計。
- **Use in this thesis / 論文用途** · Primary clinical precedent for collecting real posterior leads and independent clinical reference evidence. / 是採集真實後壁導程與獨立臨床參考證據的一手先例。

### H03

**Synthesized and measured posterior lead agreement**
Setoguchi T, Matsumoto N, Matsunaga Y, Iwata R, Otsuka N, Monden M, Fujito H, Yagi T, Matsumoto M, Suzuki Y, Washio T, Fukamachi D, Yokoyama K, Okumura Y, Yamauchi T. Comparison between measured and synthesized posterior lead electrocardiograms during percutaneous coronary intervention-induced myocardial ischemia. *Journal of Electrocardiology*. 2026;98:154419.

- **Type and verification / 類型與查核** · Primary empirical or technical article, peer reviewed / 一手實證或技術論文，同儕審查. Full text / 全文. [Official record / 正式紀錄](https://www.sciencedirect.com/science/article/pii/S0022073626002360) · [DOI 10.1016/j.jelectrocard.2026.154419](https://doi.org/10.1016/j.jelectrocard.2026.154419).
- **Cohort, inputs, outcome and evaluation / 群體、輸入、終點與評估** · Prospective cohort of 26 PCI patients with simultaneous standard ECG and genuinely measured V7–V9 during balloon-induced ischemia. Evaluates one inverse-Dower-based synthesis approach with patient-specific correction, agreement at defined ST time points and a patient-level ROC analysis. / 前瞻性納入 26 名 PCI 病人，球囊誘發缺血時同步量測標準 ECG 與真實 V7–V9。評估一種以逆 Dower 轉換及個體校正為基礎的合成方法，作指定 ST 時點一致性及病人層級 ROC 分析。
- **Reported findings and limitations / 原文結果與限制** · Reported ST-deviation correlations V7/V8/V9 of 0.89/0.86/0.83 and used Bland–Altman analysis. The small interventional cohort, specific algorithm and controlled temporal reference limit generalization to emergency presentation or the thesis transform. / 報告 V7／V8／V9 的 ST 偏移相關係數為 0.89／0.86／0.83，並作 Bland–Altman 分析。小型介入群體、特定演算法與受控同步參考限制外推至急診病例或論文轉換。
- **Use in this thesis / 論文用途** · Use its synchronous measurement and agreement design as precedent. The reported correlations belong to that study's system and population. / 以同步量測及一致性設計作為先例；相關係數僅適用於該研究系統與群體。

### H04

**PTB Diagnostic Database lead inventory**
Bousseljot RD. *PTB Diagnostic ECG Database*. Version 1.0.0. PhysioNet; 2004.

- **Type and verification / 類型與查核** · Official dataset release, repository record / 官方資料版本，資料庫紀錄. Official release or resource documentation / 官方版本或資源文件. [Official record / 正式紀錄](https://physionet.org/content/ptbdb/1.0.0/) · [DOI 10.13026/C28C71](https://doi.org/10.13026/C28C71).
- **Cohort, inputs, outcome and evaluation / 群體、輸入、終點與評估** · Official page enumerates 549 recordings with 15 simultaneous signals: the standard 12 and three Frank orthogonal signals. Includes clinical summaries and a mix of ECG conditions. / 官方頁面列出 549 筆紀錄，每筆 15 個同步訊號為標準 12 導程加三個 Frank 正交訊號。含臨床摘要及多種 ECG 狀況。
- **Reported findings and limitations / 原文結果與限制** · The lead inventory answers which channels are available. The descriptor's main text and release notice differ in patient count; neither lists V7–V9 as measured channels. / 導程清單說明可用通道。資料說明正文與發布公告的受試人數不同，兩處均未列 V7–V9 實測訊號。
- **Use in this thesis / 論文用途** · Can support a standard-waveform or Frank XYZ study. A measured-posterior validation requires a source that captures posterior electrode leads. / 可用於標準波形或 Frank XYZ 研究。後壁導程驗證須另找含後壁電極實測的資料。

## I. External validation and distribution shift / 外部驗證與資料分布偏移

### I01

**Multicenter ECG classification challenge**
Perez Alday EA, Gu A, Shah AJ, Robichaux C, Wong AKI, Liu C, Liu F, Rad AB, Elola A, Seyedi S, Li Q, Sharma A, Clifford GD, Reyna MA. Classification of 12-lead ECGs: the PhysioNet/Computing in Cardiology Challenge 2020. *Physiological Measurement*. 2020;41(12):124003.

- **Type and verification / 類型與查核** · Primary empirical or technical article, peer reviewed / 一手實證或技術論文，同儕審查. Full text / 全文. [Official record / 正式紀錄](https://iopscience.iop.org/article/10.1088/1361-6579/abc960) · [DOI 10.1088/1361-6579/abc960](https://doi.org/10.1088/1361-6579/abc960) · [Verification source / 查核來源](https://pmc.ncbi.nlm.nih.gov/articles/PMC8015789/).
- **Cohort, inputs, outcome and evaluation / 群體、輸入、終點與評估** · Multi-source 12-lead waveform challenge with multi-label rhythm and morphology diagnoses, common scoring and hidden test institutions. Source cohorts include Georgia, PTB-XL and distinct institutional collections. / 多來源十二導程波形挑戰賽，評估多標籤節律與形態診斷，採統一計分及隱藏測試機構。來源含 Georgia、PTB-XL 及不同機構資料。
- **Reported findings and limitations / 原文結果與限制** · Strong submissions lost performance on hidden data. The scoring weights, endpoints, sample structure and clinical label generation are specific to the challenge. / 優秀模型在隱藏資料表現下降；計分權重、終點、樣本結構及臨床標籤生成皆有挑戰賽特定條件。
- **Use in this thesis / 論文用途** · Cite for heterogeneous cross-source performance and challenge context. Use I02 for the actual Georgia release and document a separate mapping. / 用於來源異質性及挑戰賽脈絡；Georgia 實際資料版本引 I02，另記錄專案標籤映射。

### I02

**Challenge 2021 exact release with G12EC**
Reyna M, Sadr N, Gu A, Perez Alday EA, Liu C, Seyedi S, Shah A, Clifford G. *Will Two Do? Varying Dimensions in Electrocardiography: The PhysioNet/Computing in Cardiology Challenge 2021*. Version 1.0.3. PhysioNet; 2022.

- **Type and verification / 類型與查核** · Official dataset release, repository record / 官方資料版本，資料庫紀錄. Official release or resource documentation / 官方版本或資源文件. [Official record / 正式紀錄](https://physionet.org/content/challenge-2021/1.0.3/) · [DOI 10.13026/34va-7q14](https://doi.org/10.13026/34va-7q14).
- **Cohort, inputs, outcome and evaluation / 群體、輸入、終點與評估** · Versioned waveform and header distribution from six sources including Georgia G12EC. Labels are supplied as diagnostic codes. This record documents the release and challenge context rather than the thesis endpoint. / 含六個來源（包括 Georgia G12EC）的版本化波形與標頭；標籤為診斷代碼。記錄資料發布及挑戰賽脈絡，非論文自身終點。
- **Reported findings and limitations / 原文結果與限制** · Official headers, acquisition settings, sources and code lists support an audit. Exact label compatibility, patient grouping and clinical disease reference require dedicated assessment. / 官方標頭、擷取設定、來源及代碼清單可供稽核；標籤相容性、病人分組及疾病參考仍須專門評估。
- **Use in this thesis / 論文用途** · Cite alongside N13-C for the verified release. Archive the mapping version and treat undocumented negatives as unresolved until reviewed. / 應與 N13-C 併引以說明已確認版本。封存映射版本；無明確紀錄的陰性在複核前保留未定。

### I03

**Source-only transport of ECG features**
Aydın F, Usta S, Aydemir O. Source-Only Transportability of Engineered ECG Features for Healthy-Versus-Myocardial Infarction Classification. *Diagnostics*. 2026;16(13):2061.

- **Type and verification / 類型與查核** · Primary empirical or technical article, peer reviewed / 一手實證或技術論文，同儕審查. Full text / 全文. [Official record / 正式紀錄](https://www.mdpi.com/2075-4418/16/13/2061) · [DOI 10.3390/diagnostics16132061](https://doi.org/10.3390/diagnostics16132061).
- **Cohort, inputs, outcome and evaluation / 群體、輸入、終點與評估** · Feature families from 12-lead ECGs tested in a cardiologist-annotated Turkish hospital cohort (1,749 ECGs from 1,434 patients after exclusions) and a selected PTB-XL subset. Binary healthy-versus-MI task with source-trained models evaluated in both transfer directions without target tuning. / 在土耳其心臟科標註醫院群體（排除後 1,434 人、1,749 筆 ECG）及篩選的 PTB-XL 子集中測試十二導程特徵。採健康對 MI 二元任務，雙向評估來源訓練且不使用目標端調參的移轉。
- **Reported findings and limitations / 原文結果與限制** · The paper reports a drop in transfer relative to within-source evaluation. The endpoint is binary and the recorded clinical spectra differ by cohort. / 論文報告移轉表現比來源內評估下降。終點為二元，且兩群體的臨床病例光譜不同。
- **Use in this thesis / 論文用途** · Supports reporting the direction of transfer, label definitions, calibration and target-data use rather than treating internal fold splits as external evidence. / 可支持應報告移轉方向、標籤定義、校準及使用目標端資料情形，並將內部切分與外部證據分列。

## J. Demographic sensitivity and fairness / 人口學敏感度與公平性

### J01

**Age/sex and directional discordance in 12SL**
Du K, Luo X, Zhou Q. Directional discordance between a deployed commercial 12-lead ECG interpretation algorithm and expert cardiologists, and its distribution by sex and age: a post-deployment audit using PTB-XL. *Physiological Measurement*. 2026. Advance online publication.

- **Type and verification / 類型與查核** · Primary empirical or technical article, peer reviewed / 一手實證或技術論文，同儕審查. Abstract and citation metadata / 摘要及書目中繼資料. [Official record / 正式紀錄](https://iopscience.iop.org/article/10.1088/1361-6579/aeb3c7) · [DOI 10.1088/1361-6579/aeb3c7](https://doi.org/10.1088/1361-6579/aeb3c7) · [Verification source / 查核來源](https://pubmed.ncbi.nlm.nih.gov/42869075/).
- **Cohort, inputs, outcome and evaluation / 群體、輸入、終點與評估** · Retrospective audit of 14,885 ECGs from 13,480 patients using PTB-XL/PTB-XL+. Compared 12SL v23 statements with expert labels for MI, conduction disturbance and LVH, using paired disagreements and age-by-sex models. / 回溯性稽核 PTB-XL／PTB-XL+ 中 13,480 人、14,885 筆 ECG。比較 12SL v23 與專家標註的 MI、傳導異常、左心室肥厚，評估成對不一致及年齡與性別交互作用。
- **Reported findings and limitations / 原文結果與限制** · The indexed abstract describes diagnosis-dependent directional disagreement and age/sex associations; LVH direction depended on which statements qualified. Expert ECG reports were the reference, without independent clinical gold standards. / 索引摘要顯示不同診斷存在方向不一的判讀分歧及年齡／性別關聯；左室肥厚的結果方向依納入的敘述而變。參考為專家 ECG 報告，缺乏獨立臨床金標準。
- **Use in this thesis / 論文用途** · Justifies stratified reporting and freezing positive/negative semantics. The citation follows the indexed title; the IOP accepted PDF heading says PTB-XL+. / 支持分層報告及預先界定陽性／陰性語義。此處依索引標題引用，IOP 接受版 PDF 標題寫 PTB-XL+。

### J02

**ECG MI discrimination and sex-specific operating points**
da Costa GCFO, Valero Rodriguez JG, da Costa GFO, do Nascimento EA. Why blinding sex is not enough: equitable discrimination, unequal operation in machine-learning detection of myocardial infarction from the ECG. *Journal of Electrocardiology*. 2026;99:154458.

- **Type and verification / 類型與查核** · Primary empirical or technical article, peer reviewed / 一手實證或技術論文，同儕審查. Abstract and citation metadata / 摘要及書目中繼資料. [Official record / 正式紀錄](https://doi.org/10.1016/j.jelectrocard.2026.154458) · [DOI 10.1016/j.jelectrocard.2026.154458](https://doi.org/10.1016/j.jelectrocard.2026.154458) · [Verification source / 查核來源](https://pubmed.ncbi.nlm.nih.gov/42777309/).
- **Cohort, inputs, outcome and evaluation / 群體、輸入、終點與評估** · PTB-XL MI-versus-normal subset of 14,437 ECGs from 12,940 patients. Compared engineered-feature classifiers with and without age/sex, plus waveform CNNs with different normalization, on a frozen patient-grouped split with patient-level resampling. / PTB-XL 的 MI 對正常子集有 12,940 名病人、14,437 筆 ECG。於凍結病人分組切分及病人層級重抽樣下，比較有／無年齡與性別的工程特徵模型及不同正規化的波形 CNN。
- **Reported findings and limitations / 原文結果與限制** · Authors report similar AUROC by sex but lower recall in women at default threshold 0.5. The younger subgroup result was exploratory. Binary retrospective benchmark and threshold choice limit transport. / 作者報告不同性別的 AUROC 相近，但在預設 0.5 閾值女性召回較低；較年輕子群結果屬探索性。二元回溯基準與所選閾值限制移轉。
- **Use in this thesis / 論文用途** · Illustrates the importance of reporting operating-point errors, prevalence and uncertainty in addition to overall discrimination or demographic input removal. / 說明整體判別力或移除人口學輸入之外，還須報告操作閾值錯誤率、盛行率與不確定性。

### J03

**Matching and covariate balance diagnostics**
Austin PC. Balance diagnostics for comparing the distribution of baseline covariates between treatment groups in propensity-score matched samples. *Statistics in Medicine*. 2009;28(25):3083–3107.

- **Type and verification / 類型與查核** · Primary methodological article, peer reviewed / 一手方法論文，同儕審查. Full text / 全文. [Official record / 正式紀錄](https://onlinelibrary.wiley.com/doi/10.1002/sim.3697) · [DOI 10.1002/sim.3697](https://doi.org/10.1002/sim.3697) · [Verification source / 查核來源](https://pmc.ncbi.nlm.nih.gov/articles/PMC3472075/).
- **Cohort, inputs, outcome and evaluation / 群體、輸入、終點與評估** · Methods work on balance diagnostics using observational matched samples and simulations. Compares distributions and standardized differences rather than a disease model. / 以觀察性配對樣本及模擬研究平衡診斷；比較變數分布與標準化差異，未建立疾病模型。
- **Reported findings and limitations / 原文結果與限制** · Shows why a single balance summary can miss distributional imbalance. Matching applies to measured covariates in included participants. / 說明單一平衡摘要可能忽略分布不平衡。配對範圍為納入個案的已測量共變數。
- **Use in this thesis / 論文用途** · Cite for the meaning of standardized mean difference and supplement it with pair coverage. The thesis age/sex match is a sensitivity analysis with its own algorithm and case mix. / 可說明標準化平均差之意義並搭配配對覆蓋率。論文年齡／性別配對為具其方法及病例組成的敏感度分析。

## K. ECG-based serum potassium prediction / 以 ECG 預測血清鉀

### K01

**ECG regression and uncertainty for laboratory biomarkers**
von Bachmann P, Gedon D, Gustafsson FK, Ribeiro AH, Lampa E, Gustafsson S, Sundström J, Schön TB. Evaluating regression and probabilistic methods for ECG-based electrolyte prediction. *Scientific Reports*. 2024;14:15273.

- **Type and verification / 類型與查核** · Primary empirical or technical article, peer reviewed / 一手實證或技術論文，同儕審查. Full text / 全文. [Official record / 正式紀錄](https://www.nature.com/articles/s41598-024-65223-w) · [DOI 10.1038/s41598-024-65223-w](https://doi.org/10.1038/s41598-024-65223-w) · [Verification source / 查核來源](https://www.nature.com/articles/s41598-024-65223-w.pdf).
- **Cohort, inputs, outcome and evaluation / 群體、輸入、終點與評估** · Adults at six Stockholm emergency departments. 290,889 potassium-linked ECGs from 165,508 patients; ECG and blood measurement within ±60 minutes. Used eight independent leads from 12-lead ECGs, temporal and non-temporal patient-disjoint tests, and direct/probabilistic regression and classification including potassium, calcium, sodium and creatinine. / 瑞典 Stockholm 六間急診成年病人，血鉀部分為 165,508 人、290,889 筆配對 ECG，心電圖與血液量測限定於 ±60 分鐘。採十二導程的八個獨立導程，使用時間及隨機病人分離測試，評估血鉀、鈣、鈉、肌酸酐的直接／機率迴歸與分類。
- **Reported findings and limitations / 原文結果與限制** · Neural regressors outperformed conventional comparators overall, with biomarker-dependent performance and imperfect uncertainty calibration. Measurement windows and cohort ascertainment affect label quality and external transport. / 整體而言神經網路迴歸優於傳統對照，但效能依生物標記而異，不確定性校準仍有偏差。配對時窗與群體納入方式影響標籤品質及移轉。
- **Use in this thesis / 論文用途** · Direct design precedent for a separately labelled potassium study and temporally paired analysis. The 60-minute window is a study choice. / 可用於另設血鉀標籤之研究及時間配對設計；60 分鐘為該研究的設計選擇。

### K02

**Reduced-lead hyperkalemia screening**
Galloway CD, Valys AV, Schreibati JB, Treiman DL, Petterson FL, Gundotra VP, Albert DE, Attia ZI, Carter RE, Asirvatham SJ, Ackerman MJ, Noseworthy PA, Dillon JJ, Friedman PA. Development and Validation of a Deep-Learning Model to Screen for Hyperkalemia From the Electrocardiogram. *JAMA Cardiology*. 2019;4(5):428–436.

- **Type and verification / 類型與查核** · Primary empirical or technical article, peer reviewed / 一手實證或技術論文，同儕審查. Full text / 全文. [Official record / 正式紀錄](https://jamanetwork.com/journals/jamacardiology/fullarticle/2729582) · [DOI 10.1001/jamacardio.2019.0640](https://doi.org/10.1001/jamacardio.2019.0640).
- **Cohort, inputs, outcome and evaluation / 群體、輸入、終點與評估** · CNN using two or four leads. Developed on Mayo data paired to blood draws and validated on geographic cohorts of patients with stage 3 or worse chronic kidney disease. Validation used serum draws within four hours after ECG and excluded serum results close to the binary cutoff. / 用兩導程或四導程 CNN。以 Mayo 心電圖與採血配對資料開發，於不同地區的第 3 期以上慢性腎臟病人群體評估。驗證使用 ECG 後四小時內採血，排除接近二元界值的血清結果。
- **Reported findings and limitations / 原文結果與限制** · Reported validation AUROCs of 0.853–0.901 across cohorts. CKD enrichment, exclusion of borderline potassium and retrospective selection limit generalization to all-comers or continuous concentration. / 不同驗證群體 AUROC 為 0.853–0.901。慢性腎病富集、排除臨界值及回溯選樣限制外推至一般群體或連續濃度估計。
- **Use in this thesis / 論文用途** · Cite as a binary screen conditional on population and cutoff, separately from K01 continuous prediction and the thesis's five ECG labels. / 可引為依群體與閾值而定的二元篩檢例證，須與 K01 連續值估計及本論文五項 ECG 標籤區分。

### K03

**KDIGO clinical review of acute hyperkalemia**
Lindner G, Burdmann EA, Clase CM, Hemmelgarn BR, Herzog CA, Małyszko J, Nagahama M, Pecoits-Filho R, Rafique Z, Rossignol P, Singer AJ. Acute hyperkalemia in the emergency department: a summary from a Kidney Disease: Improving Global Outcomes conference. *European Journal of Emergency Medicine*. 2020;27(5):329–337.

- **Type and verification / 類型與查核** · Society guideline or expert consensus, published in journal / 學會指引或專家共識，刊於期刊. Full text / 全文. [Official record / 正式紀錄](https://doi.org/10.1097/MEJ.0000000000000691) · [DOI 10.1097/MEJ.0000000000000691](https://doi.org/10.1097/MEJ.0000000000000691) · [Verification source / 查核來源](https://kdigo.org/wp-content/uploads/2018/04/KDIGO-Acute-Hyperkalemia-conf-report-FINAL.pdf).
- **Cohort, inputs, outcome and evaluation / 群體、輸入、終點與評估** · Expert conference summary for emergency hyperkalemia. Synthesizes specimen interpretation and ECG patterns, sources of pseudohyperkalemia and risk context; no original model-validation cohort. / 急診高血鉀專家會議摘要。整合檢體解讀、ECG 形態、假性高血鉀來源及風險脈絡；無原始模型驗證群體。
- **Reported findings and limitations / 原文結果與限制** · Recognizes peaked T waves, P-wave changes, PR or QRS prolongation and variable ECG sensitivity. Hemolysis can spuriously elevate measured potassium. / 說明尖高 T 波、P 波變化、PR 或 QRS 延長及 ECG 敏感度可變；溶血可使測得的血鉀假性上升。
- **Use in this thesis / 論文用途** · Clinical reference for interpreting patterns and documenting specimen quality. It does not supply a numerical ECG–lab pairing cutoff for the thesis. / 用於理解波形與紀錄檢體品質；論文 ECG–檢驗時間界值需依研究目的另訂。

### K04

**Clinical review of hypo- and hyperkalemia**
Kim MJ, Valerio C, Knobloch GK. Potassium Disorders: Hypokalemia and Hyperkalemia. *American Family Physician*. 2023;107(1):59–70.

- **Type and verification / 類型與查核** · Secondary review, peer-reviewed journal / 二手回顧，同儕審查期刊. Full text / 全文. [Official record / 正式紀錄](https://www.aafp.org/afp/2023/0100/potassium-disorders-hypokalemia-hyperkalemia).
- **Cohort, inputs, outcome and evaluation / 群體、輸入、終點與評估** · Clinical review of potassium disorders, including ECG patterns by concentration and the consequences of specimen issues and comorbidities. No original prediction cohort or outcome model. / 血鉀異常臨床回顧，涵蓋濃度相關 ECG 型態、檢體問題及共病；無原始預測群體或模型。
- **Reported findings and limitations / 原文結果與限制** · Describes T-wave flattening/inversion, ST depression and prominent U waves with hypokalemia, and cautions that ECG manifestations of dyskalemia are variable. / 描述低血鉀可伴 T 波變平或倒置、ST 壓低及 U 波明顯，並指出血鉀異常的 ECG 表現可變。
- **Use in this thesis / 論文用途** · Use as a secondary clinical source and pair with K01/K02 for original model evidence. Publisher and PubMed records did not list a DOI. / 用於二手臨床背景，與 K01／K02 一手模型證據搭配。出版社及 PubMed 紀錄未列 DOI。

### K05

**MIMIC-IV-ECG linked waveform release**
Gow B, Pollard T, Nathanson LA, Johnson A, Moody B, Fernandes C, Greenbaum N, Waks JW, Eslami P, Carbonati T, Chaudhari A, Herbst E, Moukheiber D, Berkowitz S, Mark R, Horng S. *MIMIC-IV-ECG: Diagnostic Electrocardiogram Matched Subset*. Version 1.0. PhysioNet; 2023.

- **Type and verification / 類型與查核** · Official dataset release, repository record / 官方資料版本，資料庫紀錄. Official release or resource documentation / 官方版本或資源文件. [Official record / 正式紀錄](https://physionet.org/content/mimic-iv-ecg/1.0/) · [DOI 10.13026/4nqg-sb35](https://doi.org/10.13026/4nqg-sb35).
- **Cohort, inputs, outcome and evaluation / 群體、輸入、終點與評估** · Open ECG module describes approximately 800,000 ten-second, 500-Hz 12-lead ECGs from about 160,000 people. Contains linkable subject/study metadata and reported measurements. Laboratory values require the linked clinical database. / 公開 ECG 模組約有 16 萬人、80 萬筆 10 秒、500 Hz 十二導程 ECG。提供可連結的個人／檢查中繼資料及量測；檢驗值須來自連結臨床資料庫。
- **Reported findings and limitations / 原文結果與限制** · Provides a waveform/linkage resource. Actual analysable pair counts, time semantics and completeness require inspection under the clinical data access terms. / 提供波形及連結資源。可分析配對數、時間欄位語義及完整性須在符合臨床資料取用條件下查驗。
- **Use in this thesis / 論文用途** · Candidate source for a future potassium study. Cite both release records when linkage is actually used and keep restricted records in approved storage. / 是未來血鉀研究候選來源。若實際連結，應引兩份版本紀錄，受限資料須留在核准儲存處。

### K06

**MIMIC-IV clinical data release**
Johnson A, Bulgarelli L, Pollard T, Gow B, Moody B, Horng S, Celi LA, Mark R. *MIMIC-IV*. Version 3.1. PhysioNet; 2024.

- **Type and verification / 類型與查核** · Official dataset release, repository record / 官方資料版本，資料庫紀錄. Official release or resource documentation / 官方版本或資源文件. [Official record / 正式紀錄](https://physionet.org/content/mimiciv/3.1/) · [DOI 10.13026/kpb9-mt58](https://doi.org/10.13026/kpb9-mt58) · [Verification source / 查核來源](https://mimic.mit.edu/docs/iv/modules/hosp/labevents.html).
- **Cohort, inputs, outcome and evaluation / 群體、輸入、終點與評估** · Credentialed single-center clinical database containing inpatient/ED-related hospital tables and ICU data, including laboratory records. No ECG potassium model or specified linked pair count in this release record. / 單中心臨床資料需資格認證，含住院／急診相關醫院資料表及加護資料，其中包括檢驗紀錄。本版本紀錄未提供 ECG 血鉀模型或指定配對數。
- **Reported findings and limitations / 原文結果與限制** · Supports linkage under use terms. The labevents dictionary distinguishes clinical event time and storage/report availability. Local lab item, specimen type, units and duplicate records need verification. / 可依使用條件連結。labevents 字典區分臨床事件時間及結果存入／發布可用時間；在地檢驗項目、檢體、單位及重複紀錄需核對。
- **Use in this thesis / 論文用途** · Use the documented specimen/measurement time where appropriate and verify timestamp semantics in the intended extract. The ECG module alone is insufficient for laboratory validation. / 適用時使用有定義的檢體／量測時間，並在預定擷取資料確認時間欄語義；僅 ECG 模組不足以作檢驗驗證。

## L. Research ethics and reproducible medical AI / 研究倫理與可重現醫療人工智慧

### L01

**Prediction-model reporting guidance**
Collins GS, Moons KGM, Dhiman P, Riley RD, Beam AL, Van Calster B, Ghassemi M, Liu X, Reitsma JB, van Smeden M, Boulesteix AL, Camaradou JC, Celi LA, Denaxas S, Denniston AK, Glocker B, Golub RM, Harvey H, Heinze G, Hoffman MM, Kengne AP, Lam E, Lee N, Loder EW, Maier-Hein L, Mateen BA, McCradden MD, Oakden-Rayner L, Ordish J, Parnell R, Rose S, Singh K, Wynants L, Logullo P. TRIPOD+AI statement: updated guidance for reporting clinical prediction models that use regression or machine learning methods. *BMJ*. 2024;385:e078378.

- **Type and verification / 類型與查核** · Methodological reporting or appraisal guidance, peer-reviewed journal / 方法報告或評讀指引，同儕審查期刊. Full text / 全文. [Official record / 正式紀錄](https://www.bmj.com/content/385/bmj-2023-078378) · [DOI 10.1136/bmj-2023-078378](https://doi.org/10.1136/bmj-2023-078378) · [Verification source / 查核來源](https://www.bmj.com/content/bmj/385/bmj-2023-078378.full.pdf).
- **Cohort, inputs, outcome and evaluation / 群體、輸入、終點與評估** · Consensus reporting guidance for diagnostic and prognostic prediction model research using regression or machine learning. No single dataset, classifier or performance estimate. / 用於迴歸或機器學習診斷及預後預測模型的共識報告指引，無單一資料集、分類器或效能估計。
- **Reported findings and limitations / 原文結果與限制** · Provides reporting items for study design, data and model handling, evaluation, patient participation, fairness and open science. Complete reporting and low risk of bias require distinct assessments. / 提供研究設計、資料及模型處理、評估、病人參與、公平性與開放科學等報告項目。報告完整與偏倚風險低須分開評估。
- **Use in this thesis / 論文用途** · Use to structure methods, results, artifact availability, subgroup reporting and intended use. / 用於安排方法、結果、產物取用、分層報告與預定用途。

### L02

**Prediction-model risk-of-bias assessment**
Moons KGM, Damen JAA, Kaul T, Hooft L, Andaur Navarro C, Dhiman P, Beam AL, Van Calster B, Celi LA, Denaxas S, Denniston AK, Ghassemi M, Heinze G, Kengne AP, Maier-Hein L, Liu X, Logullo P, McCradden MD, Liu N, Oakden-Rayner L, Singh K, Ting DS, Wynants L, Yang B, Reitsma JB, Riley RD, Collins GS, van Smeden M. PROBAST+AI: an updated quality, risk of bias, and applicability assessment tool for prediction models using regression or artificial intelligence methods. *BMJ*. 2025;388:e082505.

- **Type and verification / 類型與查核** · Methodological reporting or appraisal guidance, peer-reviewed journal / 方法報告或評讀指引，同儕審查期刊. Full text / 全文. [Official record / 正式紀錄](https://www.bmj.com/content/388/bmj-2024-082505) · [DOI 10.1136/bmj-2024-082505](https://doi.org/10.1136/bmj-2024-082505).
- **Cohort, inputs, outcome and evaluation / 群體、輸入、終點與評估** · Methodological tool for appraising model development and performance evaluation for a specified population, outcome, timing, setting and intended use. Domains address participants/data, predictors, outcome and analysis. / 依指定族群、終點、時間、情境及用途，評讀模型開發與表現評估之方法工具。面向包括受試者／資料、預測因子、終點及分析。
- **Reported findings and limitations / 原文結果與限制** · Distinguishes development quality and evaluation risk of bias and applicability. Requires study information and reviewer judgment. It supplies no direct ECG effect estimate or approval for deployment. / 區分開發品質、評估偏倚與適用性，需有研究資料且由審閱者判斷。未提供 ECG 直接效應估計或部署許可。
- **Use in this thesis / 論文用途** · Use to appraise source studies consistently. Link each concern to the actual stage and available evidence of the thesis experiment. / 用於一致評讀來源研究；每項疑慮應連結至論文實驗的實際階段及可得證據。

### L03

**Research ethics for human participants and data**
World Medical Association. World Medical Association Declaration of Helsinki: Ethical Principles for Medical Research Involving Human Participants. *JAMA*. 2025;333(1):71–74. 2024 revision.

- **Type and verification / 類型與查核** · WMA-adopted ethics declaration, journal publication / 世界醫師會通過之倫理宣言，刊於期刊. Full text / 全文. [Official record / 正式紀錄](https://jamanetwork.com/journals/jama/fullarticle/2825290) · [DOI 10.1001/jama.2024.21972](https://doi.org/10.1001/jama.2024.21972) · [Verification source / 查核來源](https://www.wma.net/policies-post/wma-declaration-of-helsinki/).
- **Cohort, inputs, outcome and evaluation / 群體、輸入、終點與評估** · WMA ethics declaration adopted in 2024 and reproduced in JAMA. Includes research involving identifiable material or data. No empirical cohort, inputs or predictive outcome. / 世界醫師會 2024 年通過的倫理宣言，刊於 JAMA，範圍涵蓋可識別的人體材料及資料研究。無實證群體、模型輸入或預測終點。
- **Reported findings and limitations / 原文結果與限制** · Provides principles for independent ethics review, privacy, protocols, transparency and participant protection. Institutional review determinations and permissions remain specific to each project and dataset. / 提供獨立倫理審查、隱私、研究計畫、透明度與受試者保護原則。各專案及資料集仍依其實際機構審查結果與權限辦理。
- **Use in this thesis / 論文用途** · Cite for ethics principles and use the actual KMU determination and data-use terms for procedural or access claims. / 可引用倫理原則；作程序或取用主張則依 KMU 實際審查文件及資料使用條件。

### L04

**Clinical prediction-model calibration**
Van Calster B, McLernon DJ, van Smeden M, Wynants L, Steyerberg EW; STRATOS Topic Group Evaluating diagnostic tests and prediction models. Calibration: the Achilles heel of predictive analytics. *BMC Medicine*. 2019;17:230.

- **Type and verification / 類型與查核** · Secondary methodological opinion, journal publication / 二手方法觀點，刊於期刊. Full text / 全文. [Official record / 正式紀錄](https://link.springer.com/article/10.1186/s12916-019-1466-7) · [DOI 10.1186/s12916-019-1466-7](https://doi.org/10.1186/s12916-019-1466-7).
- **Cohort, inputs, outcome and evaluation / 群體、輸入、終點與評估** · Methodological opinion with clinical examples of calibration at different levels, using predicted risks and observed outcomes. The endpoint is agreement between estimated and observed event probability in a specified setting. / 以臨床案例說明數種校準層級之方法觀點文章，使用預測風險及觀測結局；評估指定情境之預測與實際事件機率一致性。
- **Reported findings and limitations / 原文結果與限制** · Shows why ranking ability can coexist with poor calibration and describes curves, intercept and slope. Calibration depends on the evaluation population and uncertainty. / 說明排名能力佳仍可能有校準不佳，並介紹校準曲線、截距與斜率；校準受評估群體與不確定性影響。
- **Use in this thesis / 論文用途** · Use to distinguish N16's Brier probability error from evidence about calibration. For models with thresholded output, document the calibration and evaluation cohorts and transformations separately. / 用於區分 N16 的 Brier 機率誤差與校準證據。模型若用閾值，應另記錄校準與評估群體及轉換方式。
