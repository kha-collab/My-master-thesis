# Curriculum, workload and review tracker / 教材課程、工作量與審閱進度

[Textbook / 教材首頁](README.md) · [QC handoff / 品管交接](qc-first-handoff.md) · [Notebook map / 筆記本對照](notebook-map.md)

This curriculum contains 13 volumes and 43 lessons. A “published” chapter has its four progressive levels, worked examples, questions and checked sources. Each forthcoming lesson below has an outcome and no empty chapter file. Technical and clinical review of the first release is recorded separately from publication.  
教材規劃 13 冊、43 章。「已發布」表示已含四級內容、計算範例、題目及核對來源。待編章有具體學習成果，無空白章檔。首批的出版與技術、臨床審閱分別登錄。

Workload is estimated editorial and review effort in hours per completed volume, including drafting, bilingual editing, source checking and verification of figures and examples. The full curriculum represents roughly 146–216 hours distributed across releases. The order reflects coverage of the thesis's principal evidence questions first.  
工作量是各冊完成所需的估計編寫及審閱小時，含初稿、雙語編輯、來源查核、圖表與程式範例驗證。全部約 146–216 小時，分批完成。次序優先處理論文主要證據問題。

| Volume / 冊次 | Estimated hours / 估計小時 | Readiness / 優先與先備 |
|---|---:|---|
| 01 Human anatomy and cardiovascular physiology / 人體解剖學與心血管生理學 | 8–12 | First batch; remaining chapters after anatomy and clinical source review / 首批；其他章待解剖與臨床來源審閱 |
| 02 Electrocardiography and medical physics / 心電圖學與醫學物理 | 10–14 | Next, joint with the signal-processing continuation / 下一批與訊號處理續章同步 |
| 03 Pathology, internal medicine and clinical cardiology / 病理學、內科學與臨床心臟學 | 13–19 | Clinical series after physiology / 生理章後的臨床系列 |
| 04 Mathematics, statistics and epidemiology / 數學、統計學與流行病學 | 12–18 | Next, with paired metrics and matching / 下一批，與成對指標及配對同步 |
| 05 Digital signal processing / 數位訊號處理 | 10–15 | First batch; deepen filter parity after Volume IV / 首批；第四冊後深化濾波一致性 |
| 06 Computer science and software engineering / 電腦科學與軟體工程 | 10–15 | Alongside foundational ML examples / 與基礎機器學習範例並行 |
| 07 Machine learning and deep learning / 機器學習與深度學習 | 10–15 | After Python/arrays and basic probability / 接續 Python、陣列與基礎機率 |
| 08 Deep neural network architectures / 深度神經網路架構 | 20–29 | First batch; ResNet and Xception lead the architecture follow-up / 首批；續章優先 ResNet 及 Xception |
| 09 Digital images and ECG color representations / 數位影像與心電圖色彩表示 | 10–15 | After clinical waveform and CNN foundations / 接續臨床波形與 CNN 基礎 |
| 10 AI evaluation and explainability / 人工智慧評估與可解釋性 | 12–18 | Next, with statistics and N14 interpretation / 下一批，與統計及 N14 解讀同步 |
| 11 Research reproducibility, data integrity and cybersecurity / 研究可重現性、資料完整性與資訊安全 | 9–13 | First batch; follow up with artifact governance and restore practice / 首批；續章為產物治理與還原練習 |
| 12 Biomedical engineering and AIoT / 生醫工程與人工智慧物聯網 | 10–15 | After acquisition and software foundations / 接續擷取與軟體基礎 |
| 13 Clinical validation and medical research ethics / 臨床驗證與醫學研究倫理 | 12–18 | After clinical terms and statistics. Maintain Georgia HOLD / 接續臨床術語及統計，維持 Georgia 暫緩 |

## Chapter plan / 逐章規劃

### 01 Human anatomy and cardiovascular physiology / 人體解剖學與心血管生理學

| Lesson / 章節 | Learning outcome / 學習成果 | Editorial status / 編寫進度 |
|---|---|---|
| 01.01 [From heart structure and ion flow to the ECG / 從心臟構造與離子流到心電圖](01_anatomy_physiology/01-heart-cells-and-ecg.md) | Explain the blood route, cell voltage, conduction, and surface P–QRS–ST–T. / 說明血流路徑、細胞電位、傳導及體表 P–QRS–ST–T。 | Published in Batch 1 / 首批已發布 |
| 01.02 Coronary circulation and territories / 冠狀循環與心肌供血區 | Connect coronary variants and local ischemia to lead views. / 連結冠狀動脈變異、局部缺血與導程視角。 | Planned / 待編 |
| 01.03 Cardiac mechanics and physiological variation / 心臟力學與生理變異 | Use pressure–volume relationships, autonomic regulation, and age/sex context. / 以壓力–容積關係理解自律神經與年齡／性別差異。 | Planned / 待編 |

### 02 Electrocardiography and medical physics / 心電圖學與醫學物理

| Lesson / 章節 | Learning outcome / 學習成果 | Editorial status / 編寫進度 |
|---|---|---|
| 02.01 Electrodes, lead construction, and vector views / 電極、導程與心電向量視角 | Derive Einthoven, Wilson, Goldberger, and the frontal and horizontal views. / 推導 Einthoven、Wilson、Goldberger 及額面／水平面視角。 | Planned / 待編 |
| 02.02 From differential voltage to a calibrated digital signal / 從差動電壓到經校準的數位訊號 | Model electrode impedance, amplifiers, common mode, quantization, and recording scales. / 建模電極阻抗、放大器、共模、量化與記錄標尺。 | Planned / 待編 |
| 02.03 Posterior and orthogonal lead systems / 後壁與正交導程系統 | Distinguish Frank XYZ, measured V7–V9, and derived projections. Compare voltage and timing agreement. / 區分 Frank XYZ、實測 V7–V9 與衍生投影，比較電壓及時序一致性。 | Planned / 待編 |

### 03 Pathology, internal medicine and clinical cardiology / 病理學、內科學與臨床心臟學

| Lesson / 章節 | Learning outcome / 學習成果 | Editorial status / 編寫進度 |
|---|---|---|
| 03.01 Ischemia, infarction, and ST–T patterns / 缺血、梗塞與 ST–T 型態 | Distinguish myocardial injury, infarction, posterior presentation, and clinical reference endpoints. / 區分心肌損傷、梗塞、後壁表現及臨床參考終點。 | Planned / 待編 |
| 03.02 Conduction and rhythm disorders / 傳導及節律異常 | Work through AV and bundle/fascicular block, pre-excitation, ectopy, and competing diagnoses. / 以案例探討房室與束支／分支阻滯、預激、異位心搏及鑑別。 | Planned / 待編 |
| 03.03 Chamber remodeling, potassium, and differential diagnosis / 心腔重塑、血鉀與鑑別診斷 | Compare voltage clues, imaging references, electrolyte presentations and the five PTB-XL labels. / 比較電壓線索、影像參考、電解質表現與 PTB-XL 五標籤。 | Planned / 待編 |

### 04 Mathematics, statistics and epidemiology / 數學、統計學與流行病學

| Lesson / 章節 | Learning outcome / 學習成果 | Editorial status / 編寫進度 |
|---|---|---|
| 04.01 Functions, tensors, and gradients / 函數、張量與梯度 | Derive a linear projection and follow the chain rule on a simple loss. / 推導線性投影並用鏈鎖律處理簡單損失。 | Planned / 待編 |
| 04.02 Probability, prevalence, and bias / 機率、盛行率與偏倚 | Build Bayes calculations and distinguish confounding, selection bias and spectrum effects. / 計算貝氏機率並區分混雜、選擇偏倚及疾病光譜效應。 | Planned / 待編 |
| 04.03 Paired patient bootstrap and demographic matching / 病人層級成對自助法與人口學配對 | Resample paired predictions, interpret SMD and coverage, and flag multiplicity. / 對成對預測重抽樣，解讀 SMD 與覆蓋率並辨識多重比較。 | Planned / 待編 |

### 05 Digital signal processing / 數位訊號處理

| Lesson / 章節 | Learning outcome / 學習成果 | Editorial status / 編寫進度 |
|---|---|---|
| 05.01 [Sampling, filtering and voltage calibration / 取樣、濾波與電壓校準](05_signal_processing/01-sampling-filters-calibration.md) | Decode counts, compute aliasing and RMS, and interpret the frozen pipeline with calibration scope. / 換算計數、計算混疊與均方根，在校準範圍內解讀凍結流程。 | Published in Batch 1 / 首批已發布 |
| 05.02 Fourier analysis and filter design / 傅立葉分析與濾波器設計 | Derive discrete convolution/DFT and inspect windowing, filter magnitude and phase. / 推導離散卷積／DFT，檢查窗函數、濾波幅度與相位。 | Planned / 待編 |
| 05.03 Parity and robust waveform measurements / 一致性與穩健的波形量測 | Compare resampling, precision, padding, per-lead scaling, and amplitude validity. / 比較重取樣、精度、邊界、逐導程尺度與振幅有效性。 | Planned / 待編 |

### 06 Computer science and software engineering / 電腦科學與軟體工程

| Lesson / 章節 | Learning outcome / 學習成果 | Editorial status / 編寫進度 |
|---|---|---|
| 06.01 First Python, arrays, and tabular data / Python 入門、陣列與表格資料 | Read fabricated ECG rows and explain shapes, types, indexing and alignment. / 讀取虛構 ECG 資料列，說明形狀、型別、索引與對齊。 | Planned / 待編 |
| 06.02 From CPU and GPU to file formats / 從 CPU、GPU 到檔案格式 | Compare tensor memory, vectorized compute, WFDB, CSV, JSON, NPY, NPZ, and checkpoints. / 比較張量記憶體、向量化運算、WFDB、CSV、JSON、NPY、NPZ 與檢查點。 | Planned / 待編 |
| 06.03 Notebooks, dependencies, and version control / 筆記本、相依套件與版本控制 | Organize clean execution, dependencies, serialized data, artifacts and Git history. / 整理乾淨執行環境、相依套件、序列化資料、產物與 Git 歷史。 | Planned / 待編 |

### 07 Machine learning and deep learning / 機器學習與深度學習

| Lesson / 章節 | Learning outcome / 學習成果 | Editorial status / 編寫進度 |
|---|---|---|
| 07.01 Learning tasks and patient-separated data / 學習任務與依病人分組資料 | Distinguish supervised, self-supervised and unsupervised learning and choose outputs by endpoint. / 區分監督式、自監督式及非監督式學習，依終點選擇輸出。 | Planned / 待編 |
| 07.02 From neuron to gradient update / 從神經元到梯度更新 | Work one forward pass, binary cross-entropy, backpropagation and an Adam step. / 計算一次前向傳播、二元交叉熵、反向傳播及 Adam 更新。 | Planned / 待編 |
| 07.03 Optimization, overfitting, and generalization / 最佳化、過度擬合與泛化 | Compare early stopping, transfer, regularization, initialization and mixed precision. / 比較提前停止、遷移、正則化、初始化及混合精度。 | Planned / 待編 |

### 08 Deep neural network architectures / 深度神經網路架構

| Lesson / 章節 | Learning outcome / 學習成果 | Editorial status / 編寫進度 |
|---|---|---|
| 08.01 [How convolutional networks read an ECG / 卷積網路如何讀取心電圖](08_deep_learning_architectures/01-convolutional-networks-for-ecg.md) | Compute a learned filter, receptive field and parameter count and map designs to actual runs. / 計算可學習濾波、感受野及參數量，並對照實際執行之架構。 | Published in Batch 1 / 首批已發布 |
| 08.02 Perceptrons and multilayer perceptrons / 感知器與多層感知器 | Trace matrix shapes and nonlinear feature mixing. / 追蹤矩陣形狀與非線性特徵融合。 | Planned / 待編 |
| 08.03 ResNet and CompactResNet1D / ResNet 與 CompactResNet1D | Explain residual optimization and distinguish the reference network from the N06 implementation. / 說明殘差最佳化並區分原始網路與 N06 實作。 | Planned / 待編 |
| 08.04 Inception and Inception-ResNet / Inception 與 Inception-ResNet | Calculate multiscale branch widths and shortcut projections. / 計算多尺度分支寬度及捷徑投影。 | Planned / 待編 |
| 08.05 Xception and depthwise separable layers / Xception 與深度可分離層 | Track RGB-to-feature channels, depthwise filters and pointwise mixing in Candidate C. / 追蹤 Candidate C 的 RGB 到特徵通道、逐通道濾波及逐點融合。 | Planned / 待編 |
| 08.06 SpatialLeadTimeCNN and fusion / SpatialLeadTimeCNN 與多模態融合 | Trace geometry planes, auxiliary features and the effect of active paths. / 追蹤幾何平面、輔助特徵與啟用路徑的效果。 | Planned / 待編 |
| 08.07 Attention and transformers / 注意力及 Transformer | Explain attention and ViT patching as related background. / 將注意力及視覺 Transformer 區塊化作為相關背景。 | Planned / 待編 |

### 09 Digital images and ECG color representations / 數位影像與心電圖色彩表示

| Lesson / 章節 | Learning outcome / 學習成果 | Editorial status / 編寫進度 |
|---|---|---|
| 09.01 Pixels, luminance, and ECG rendering / 像素、亮度與 ECG 柵格化 | Connect time and amplitude sampling to RGB, gray and loss of geometry. / 從時間與振幅取樣連到 RGB、灰階及幾何資訊損失。 | Planned / 待編 |
| 09.02 Age color and lead identity / 年齡著色與導程識別 | Compare new covariates with fixed lead palettes and luminance controls. / 比較新增共變數、固定導程色盤與亮度對照。 | Planned / 待編 |
| 09.03 Physiological regions, quantitative coding, and displacement / 生理區域、定量編碼與移位 | Trace ECGDeli boundaries, binning, fusion, missingness and N16 D0–D5. / 追蹤 ECGDeli 邊界、分箱、融合、缺失與 N16 D0–D5。 | Planned / 待編 |

### 10 AI evaluation and explainability / 人工智慧評估與可解釋性

| Lesson / 章節 | Learning outcome / 學習成果 | Editorial status / 編寫進度 |
|---|---|---|
| 10.01 Discrimination, calibration and operating points / 判別、校準與操作點 | Compute confusion matrices, ROC/PR, Brier, thresholds and macro/micro scores. / 計算混淆矩陣、ROC／PR、Brier、閾值與宏／微平均。 | Planned / 待編 |
| 10.02 Grad-CAM and gradient-based attribution / Grad-CAM 與梯度式歸因 | Derive CAM and Grad-CAM, compare integrated gradients and analyze heat-map resolution. / 推導 CAM、Grad-CAM，比較積分梯度及熱圖解析度。 | Planned / 待編 |
| 10.03 Perturbation controls and clinical review / 擾動對照與臨床審閱 | Compute matched-random contrasts and distinguish N14 response, faithfulness and adjudication. / 計算配對隨機對照，區分 N14 反應、忠實度及臨床審定。 | Planned / 待編 |

### 11 Research reproducibility, data integrity and cybersecurity / 研究可重現性、資料完整性與資訊安全

| Lesson / 章節 | Learning outcome / 學習成果 | Editorial status / 編寫進度 |
|---|---|---|
| 11.01 [File fingerprints and the reproducibility of ECG evidence / 檔案指紋與心電圖證據的可重現性](11_reproducibility_security/01-fingerprints-and-reproducibility.md) | Verify SHA-256 on synthetic data and distinguish source identity, numerical tolerance and validity. / 以合成資料驗證 SHA-256，區分來源身分、數值容許誤差與有效性。 | Published in Batch 1 / 首批已發布 |
| 11.02 Manifests, frozen runs and independent replication / 清冊、凍結執行與獨立重作 | Trace checkpoints, package hashes, workflow reconstruction and scientific replication. / 追蹤檢查點、封存雜湊、流程重建與科學重作。 | Planned / 待編 |
| 11.03 Access, privacy and restoration / 取用、隱私與還原 | Design a data-governance and backup verification workflow without private material. / 在無私人資料情況下設計資料治理與備份驗證流程。 | Planned / 待編 |

### 12 Biomedical engineering and AIoT / 生醫工程與人工智慧物聯網

| Lesson / 章節 | Learning outcome / 學習成果 | Editorial status / 編寫進度 |
|---|---|---|
| 12.01 Recording electronics and sensor safety / 記錄電子學與感測器安全 | Describe an ECG front end, baseline and interference, with standards-based safety boundaries. / 說明 ECG 前端、基線及干擾，並區分標準規範的安全界線。 | Planned / 待編 |
| 12.02 From device to edge and cloud / 由裝置到邊緣與雲端 | Model BLE/MQTT message flows, bandwidth, latency and energy budgets. / 建模 BLE／MQTT 訊息流以及頻寬、延遲與耗能。 | Planned / 待編 |
| 12.03 Remote monitoring and clinical deployment / 遠距監測與臨床部署 | Design conceptual wearables with human review, alert evaluation, and monitoring. / 設計概念穿戴流程，納入人員審查、警示評估及持續監測。 | Planned / 待編 |

### 13 Clinical validation and medical research ethics / 臨床驗證與醫學研究倫理

| Lesson / 章節 | Learning outcome / 學習成果 | Editorial status / 編寫進度 |
|---|---|---|
| 13.01 Data sources, labels, and comparator standards / 資料來源、標籤及比較組標準 | Compare PTB-XL and PTB-XL+, Georgia, MIMIC-IV and MIMIC-IV-ECG and their clinical references. / 比較 PTB-XL／PTB-XL+、Georgia、MIMIC-IV／MIMIC-IV-ECG 的資料及臨床參考。 | Planned / 待編 |
| 13.02 Crosswalks, blinding, and adjudication / 代碼對照、盲性與裁決 | Design a versioned SCP-ECG/SNOMED CT mapping and agreement review. / 設計有版本的 SCP-ECG／SNOMED CT 對應及一致性審查。 | Planned / 待編 |
| 13.03 Ethics, consent, and deployment governance / 倫理、同意與部署治理 | Integrate ethics review, data-use terms, disclosure and validation boundaries. / 整合倫理審查、資料使用條件、揭露與驗證界線。 | Planned / 待編 |

## Batch order / 分批順序

| Batch / 批次 | Write and review / 編寫及審閱工作 |
|---|---|
| 1 | I.1, V.1, VIII.1 and XI.1. Source-check, compute every worked example, and check figure and link rendering. / 完成 I.1、V.1、VIII.1、XI.1，查核來源、逐一計算範例並核對圖及連結。 |
| 2 | IV.3 and X.1–X.3 lead the next educational release. Include a toy cluster bootstrap, threshold/calibration exercises and a Grad-CAM derivation tied to the N14 pilot's denominator. Add II.1–II.2 in a separate release if editorial time is limited. / 下一批優先 IV.3、X.1–X.3，含示範群集自助法、閾值／校準練習及連結 N14 分母的 Grad-CAM 推導。若編寫時間有限，II.1–II.2 可另批。 |
| 3 | Expand architecture branches, disease/lead references and ECG rendering after reader review of Batch 1. / 首批經讀者審閱後，深化架構分支、疾病及導程參考與 ECG 繪圖。 |
| Subsequent / 後續 | Finish the remaining listed outcomes in dependency order. Track the chapter, authoring status, second reader, verified sources, and changes in QC claims. / 逐依先備關係完成餘下成果，記錄章名、編寫狀態、第二讀者、查核來源及品管主張變動。 |

## First release review tracker / 首批審閱進度

| Chapter / 章節 | Author checks / 編寫查核 | Reviewer focus / 審閱重點 |
|---|---|---|
| I.1 | Bilingual structure, teaching figure, calculation and references checked. / 已核對雙語架構、教學圖、計算與引用。 | Clinical review pending for physiology terminology and interpretive boundaries. / 生理用語及判讀範圍待臨床審閱。 |
| V.1 | Worked examples run and two original diagrams checked. / 已執行計算範例並檢視兩張原創圖。 | Validator/QC review pending for sampled versus full-corpus scale language. / 抽樣與全集尺度敘述待驗證與品管複核。 |
| VIII.1 | Worked kernel example run. Model inputs checked against public reports and registry. / 已執行卷積核例題，以公開紀錄及登錄核對模型輸入。 | Research review pending for the teaching abstractions and where architecture evidence stops. / 架構教學抽象與證據界線待研究審閱。 |
| XI.1 | Teaching digests reproduced. Case scopes checked against the current Micro-QC. / 教學摘要重現；案例範圍依最新微型品管核對。 | QC review pending for exact provenance and archive language. / 來源與封存敘述待品管審閱。 |

[Verified sources / 查核來源](references.md) · [Micro-QC evidence / 微型品管證據](../../micro_qc_20261231.md)
