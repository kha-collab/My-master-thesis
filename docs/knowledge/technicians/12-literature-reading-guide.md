# 12. Literature reading guide / 文獻導讀

[Chapter 11 / 第十一章](11-validation-and-reproducibility.md) · [Technical contents / 技術目錄](README.md) · [Chapter 13 / 第十三章](13-clinical-reading.md) · [Thesis results and comparators / 論文結果與文獻比較](07-thesis-results-and-literature.md)

The table follows the 50 entries in the thesis literature screening. The supplied titles and abstracts were reviewed for all 50. The linked records identify the publications. The Library supplied full-text PDFs for entries 1, 2, 3, 6, 16, 17, 27 and 41, and for several additional core articles below. Selected additional primary methods, tables and eligibility definitions were checked where accessible. Entries supported by an abstract or publication record provide context. Use primary methods and results for numerical or clinical claims. [1–3]  
本表依循論文文獻篩讀的 50 筆紀錄，逐筆審讀提供的標題與摘要。連結指向其正式出版紀錄。已儲存的全文 PDF 包含第 1、2、3、6、16、17、27、41 筆及下列部分核心補充文章。其他研究能取得正文時，也選讀其主要方法、表格及納入條件。僅有摘要或書目可查的紀錄用作背景。要引用數值或臨床主張時，應以原始研究的方法及結果為依據。[1–3]

For each candidate comparator, write down the unit (beat, ECG or patient), the target (record annotation, measured waveform or clinical reference), and the test conditions (internal, external, or adapted). Then check available input information, splitting, uncertainty and metric definitions. This is the basis for the focused comparison in Chapter 7. [1–3]  
對每篇候選比較研究，先記下單位（心搏、心電圖或病人）、目標（記錄標註、實測波形或臨床參考）與測試條件（內部、外部或經適配），再核對可用的輸入資訊、切分、不確定性及指標定義。第七章以此為基礎進行重點比較。[1–3]

For updated evidence on the thesis questions, see the [curated bilingual bibliography and DOI register / 雙語選讀書目與 DOI 登錄](../literature/README.md).  
與論文研究問題相關的更新查核見雙語選讀書目及 DOI 登錄。

## Entries 1–17 / 第 1–17 筆

| Entry / 編號 | Topic / 主題 | Why it matters here / 在本論文中的相關性 | DOI |
|---|---|---|---|
| 1 | PTB-XL data descriptor / PTB-XL 原始資料說明 | Start here for diagnostic-code hierarchy, cohort curation and patient folds. Cite the release separately. / 先了解診斷碼階層、群體整理與依病人切分，再另引實際使用的資料版本。 | [10.1038/s41597-020-0495-6](https://doi.org/10.1038/s41597-020-0495-6) |
| 2 | Lightweight CNN–FFT / 輕量 CNN–FFT | Read the five-label results with the fold 1–8/9/10 methods. Match the metric before comparing scores. / 閱讀五標籤結果時，同時查閱正文所載的第 1–8／9／10 折分工，並核對比較指標。 | [10.1371/journal.pone.0354834](https://doi.org/10.1371/journal.pone.0354834) |
| 3 | Deep ECG benchmarks / 深度心電圖分析基準 | Use the diagnostic-superclass column. All statements and diagnostic subclasses are separate benchmark tasks. / 應採用診斷大類欄；全部敘述及診斷子類是不同的基準任務。 | [10.1109/JBHI.2020.3022989](https://doi.org/10.1109/JBHI.2020.3022989) |
| 4 | Ischemic-pattern classification with TFT–TabNet / 以 TFT–TabNet 分類缺血型態 | The outcome is derived from ECG annotations. Angiographic CAD and measured posterior leads require their own references. / 結果源自心電圖標註；若要判定血管攝影證實的冠心病或實測後壁導程，須有各自參考資料。 | [10.22266/ijies2026.1231.17](https://doi.org/10.22266/ijies2026.1231.17) |
| 5 | U-Net-inspired explanation for atrial fibrillation / 以 U-Net 為靈感的心房顫動解釋 | Observe how waveform localization is presented for a binary AF task. Inspect the localization reference before judging clinical agreement. / 觀察二元心房顫動任務如何呈現波形定位，並先核對定位參考標準再評估臨床一致性。 | [10.1016/j.cmpb.2026.109474](https://doi.org/10.1016/j.cmpb.2026.109474) |
| 6 | Source-only transport of engineered MI features / 心肌梗塞工程特徵的僅來源移轉 | Read the binary transfer results alongside operating-point changes. A target-adjusted threshold changes the experiment. / 同時閱讀二元移轉結果與操作點變化；用目標資料調整閾值會改變實驗問題。 | [10.3390/diagnostics16132061](https://doi.org/10.3390/diagnostics16132061) |
| 7 | Adaptive CNN–LSTM fusion / 自適應 CNN–LSTM 融合 | An architecture that combines local waveform features and temporal recurrence. Read the task and F1 aggregation definitions. / 以局部波形和遞迴時序特徵構成的模型；解讀時核對任務及 F1 的彙整定義。 | [10.1088/1361-6579/ae2f8a](https://doi.org/10.1088/1361-6579/ae2f8a) |
| 8 | State-space ECG denoising / 狀態空間心電圖去雜訊 | Conference supplement. Distinguish signal-fidelity outcomes from downstream classification under tested noise. / 會議增刊；應區分訊號忠實度與指定雜訊條件下的下游分類表現。 | [10.1093/eurheartj/ehag785.4333](https://doi.org/10.1093/eurheartj/ehag785.4333) |
| 9 | CNN–CBAM–GRU classification / CNN–CBAM–GRU 分類 | Review dataset-specific split unit and label handling before relating headline accuracy and F1 to this thesis. / 先複核各資料集的切分單位及標籤處理，再把整體準確率與 F1 放入論文脈絡。 | [10.1371/journal.pone.0330279](https://doi.org/10.1371/journal.pone.0330279) |
| 10 | Per-class false-negative risk control / 逐類偽陰性風險控制 | Read the specificity cost and what happens to guarantees after dataset shift. Calibration assumptions govern transfer. / 注意為提高敏感度所付出的特異度代價，以及資料偏移後的保證；移轉取決於校準假設。 | [10.1088/1361-6579/aeb3c6](https://doi.org/10.1088/1361-6579/aeb3c6) |
| 11 | Temporal fusion and lead-graph attention / 時間特徵融合與導程圖注意力 | Diagnosis-conditioned relations model cross-lead information. F1 depends on the validation threshold policy. / 依診斷條件建立關係以建模跨導程資訊；F1 受驗證閾值政策影響。 | [10.1088/1361-6579/aeb225](https://doi.org/10.1088/1361-6579/aeb225) |
| 12 | Uncertainty-guided split federated learning / 不確定性導向的分割式聯邦學習 | The systems and client heterogeneity are simulated. Read the paired seeds and client definitions. / 系統條件與用戶端異質性採模擬，解讀前應查核配對種子與用戶端定義。 | [10.3390/s26227181](https://doi.org/10.3390/s26227181) |
| 13 | Low-rank features and RR comparators / 低秩特徵與 RR 對照 | A matched design asks whether features add information beyond RR intervals. External competing rhythms change performance. / 配對設計檢驗特徵在 RR 間期之外是否提供額外資訊；不同的外部對照節律會改變表現。 | [10.1016/j.jelectrocard.2026.154475](https://doi.org/10.1016/j.jelectrocard.2026.154475) |
| 14 | Hierarchical spatiotemporal MI model / 階層式時空心肌梗塞模型 | The binary and fine-grained MI tasks use a different outcome structure from five diagnostic superclasses. / 二元及細分類心肌梗塞任務的結果結構與五大診斷標籤不同。 | [10.3778/j.issn.1673-9418.2503064](https://doi.org/10.3778/j.issn.1673-9418.2503064) |
| 15 | Dual-view XAI and external calibration / 雙視角解釋及外部校準 | Pairs Grad-CAM with lead-level integrated gradients. Separate adaptation, target calibration and final testing. / 結合 Grad-CAM 與導程層級的積分梯度；應分開看適配、目標端校準與最終測試。 | [10.2507/36th.daaam.proceedings.033](https://doi.org/10.2507/36th.daaam.proceedings.033) |
| 16 | ECG models with entropy features / 採用熵特徵的心電圖模型 | Read the binary, five-class and 20-class analyses as distinct setups, with their reported splits. / 將二元、五類及二十類分析視為不同實驗，並核對各自的切分。 | [10.3390/e23091121](https://doi.org/10.3390/e23091121) |
| 17 | Quality-adaptive preprocessing / 品質自適應前處理 | This preregistered study reports a small test contrast with a fixed filter. Read its uncertainty and robustness endpoints. / 此預先登錄研究報告自適應與固定濾波在測試中的小差異，宜閱讀其不確定性及穩健性終點。 | [10.3390/biomimetics11100744](https://doi.org/10.3390/biomimetics11100744) |

## Entries 18–34 / 第 18–34 筆

| Entry / 編號 | Topic / 主題 | Why it matters here / 在本論文中的相關性 | DOI |
|---|---|---|---|
| 18 | Wearable ECG and panic attacks / 穿戴式心電圖與恐慌發作 | A different application using wearable ECG and psychological assessments. The target is a future panic episode. / 採穿戴式心電圖與心理評估的另一項應用，目標是未來的恐慌發作。 | [10.2196/69045](https://doi.org/10.2196/69045) |
| 19 | Single-lead LVH screening pilot / 單導程左心室肥厚篩檢先導研究 | Read how demographic covariates are used. An ECG-based LVH target and imaging-confirmed LVH require separate assessment. / 查閱人口學共變數用法；ECG 標註的左心室肥厚和影像證實的左心室肥厚須分別評估。 | [10.1080/08998280.2026.2735142](https://doi.org/10.1080/08998280.2026.2735142) |
| 20 | Directional discordance of a commercial ECG algorithm / 商用 ECG 演算法的有方向判讀不一致 | Age and sex strata help describe disagreement against expert ECG readings. Check how disagreement is defined. / 年齡及性別分層可描述演算法與專家 ECG 判讀的差異，應查明所採的不一致定義。 | [10.1088/1361-6579/aeb3c7](https://doi.org/10.1088/1361-6579/aeb3c7) |
| 21 | Adaptive wavelet selection / 自適應小波基底選擇 | Time–frequency representation is a model choice. Identify the data used to learn feature selection. / 時頻表示屬模型選擇的一部分；應確認用於學習特徵選擇的資料。 | [10.1371/journal.pone.0318070](https://doi.org/10.1371/journal.pone.0318070) |
| 22 | Interpretable models with demographics / 納入人口學資訊的可解釋模型 | Signal and demographics enter separate branches. Binary and multiclass accuracy answer different questions from macro AUROC. / 訊號與人口學資訊進入不同分支；二元及多類別準確率與宏平均 AUROC 回答不同問題。 | [10.3390/diagnostics15151950](https://doi.org/10.3390/diagnostics15151950) |
| 23 | Patient-adaptive arrhythmia detection / 病人自適應心律不整偵測 | The beat, arrhythmia-burden and cross-database endpoints have different units. Identify where patient adaptation is fitted. / 心搏、疾病負荷與跨資料庫終點的單位不同；需釐清病人適配在哪些資料上擬合。 | [10.1007/s13534-026-00615-7](https://doi.org/10.1007/s13534-026-00615-7) |
| 24 | Multi-domain ECG feature fusion / 多領域心電圖特徵融合 | Morphology and feature selection complement sequence models. Check the independence of training-only feature fitting. / 波形形態與特徵篩選可補足序列模型；應檢查擬合特徵是否限定在訓練資料。 | [10.3390/bioengineering13091082](https://doi.org/10.3390/bioengineering13091082) |
| 25 | Vehicle-edge monitoring / 車載邊緣監測 | Extract the alert trade-off. A lower false-alert rate can come with more missed events. / 閱讀警示的取捨；誤報率降低可能伴隨更多漏報。 | [10.1007/s40860-026-00282-6](https://doi.org/10.1007/s40860-026-00282-6) |
| 26 | P–QRS–T features for classification / 用於分類的 P–QRS–T 特徵 | A morphology representation with its own label filter and balancing strategy. Check where oversampling occurs. / 以波形形態為表示方式，另有標籤篩選及平衡策略；應查明在哪一分組過度抽樣。 | [10.1371/journal.pone.0325358](https://doi.org/10.1371/journal.pone.0325358) |
| 27 | Stacked classifier with Ningbo evaluation / 堆疊分類器與寧波外部評估 | An example of frozen transfer with a documented external mapping. The cohort and crosswalk define the estimate. / 有外部映射紀錄的凍結移轉案例；估計值由研究群體及對照表共同界定。 | [10.3390/diagnostics16172781](https://doi.org/10.3390/diagnostics16172781) |
| 28 | Single-lead analysis using 12-lead data / 以 12 導程資料研究單導程分析 | Check which input leads, target abnormalities and device conditions are represented. / 應核對納入的輸入導程、目標異常及儀器條件。 | [10.1038/s41598-025-18910-1](https://doi.org/10.1038/s41598-025-18910-1) |
| 29 | Privacy-oriented cardiovascular prediction / 重視隱私的心血管疾病預測 | A privacy-oriented prediction study with a different model and test endpoint. Score comparisons require matching the endpoint first. / 著重隱私的預測研究，模型及測試終點不同；比較分數前應先使終點相符。 | [10.48084/etasr.17946](https://doi.org/10.48084/etasr.17946) |
| 30 | Anti-aliasing WaveUNet reconstruction / 抗混疊 WaveUNet 重建 | Withheld standard leads supply measured targets for three-to-twelve reconstruction. Measured posterior leads are a separate target. / 三至十二導程重建以保留的實測標準導程作參考；實測後壁導程是另一項目標。 | [10.1007/s11517-026-03621-0](https://doi.org/10.1007/s11517-026-03621-0) |
| 31 | Lead-sensitive abnormality representations / 考量導程敏感度的異常表示 | A lead-aware unsupervised representation. Compare the clustering or evaluation labels before interpreting gains. / 考量導程的非監督式表示；解讀增益前應比較分群或評估標籤。 | [10.3390/info17090833](https://doi.org/10.3390/info17090833) |
| 32 | Sparse temporal autoencoder / 稀疏時序自編碼器 | Anomaly detection has an abnormal-versus-normal endpoint and its own training definition. / 異常偵測採正常對異常終點，並有其自身的訓練定義。 | [10.3390/s26051589](https://doi.org/10.3390/s26051589) |
| 33 | Unsupervised domain adaptation / 非監督式領域適配 | The method uses unlabeled target-domain data during adaptation. Record that access when comparing transfer. / 適配過程使用無標籤的目標領域資料；比較移轉時應記錄此種資料使用方式。 | [10.1007/s40815-026-02302-2](https://doi.org/10.1007/s40815-026-02302-2) |
| 34 | Edge–cloud ECG and distillation / 邊緣–雲端心電圖與知識蒸餾 | Parameter and simulated runtime results describe resource use. Physical-device validation asks another question. / 參數量及模擬執行時間描述資源使用；實體裝置驗證回答的是另一項問題。 | [10.3390/s26123753](https://doi.org/10.3390/s26123753) |

## Entries 35–50 / 第 35–50 筆

| Entry / 編號 | Topic / 主題 | Why it matters here / 在本論文中的相關性 | DOI |
|---|---|---|---|
| 35 | Transformer teacher and compact student / Transformer 教師模型與精簡學生模型 | Identify the trade-off between number of leads, retained output accuracy and compute cost. / 辨識導程數、保留的預測準確度及運算成本間的取捨。 | [10.1080/03091902.2026.2713702](https://doi.org/10.1080/03091902.2026.2713702) |
| 36 | Inter-patient MI territory localization / 跨病人的心肌梗塞區域定位 | The target is a territory label. Posterior waveform fidelity would require measured V7–V9. / 此任務的目標是梗塞區域標籤；後壁波形忠實度需要實測 V7–V9。 | [10.48084/etasr.19707](https://doi.org/10.48084/etasr.19707) |
| 37 | Dual-stream clinical ECG support / 雙分支臨床心電圖輔助 | Identify what extra inputs enter the model and which outputs are compared against a commercial system. / 辨別模型引入哪些額外輸入，以及哪些輸出用於與商用系統比較。 | [10.1016/j.cmpb.2026.109613](https://doi.org/10.1016/j.cmpb.2026.109613) |
| 38 | ECG-AuxNet spatial–temporal fusion / ECG-AuxNet 時空特徵融合 | Read the four-class target list, auxiliary tasks and external cohort definitions before cross-paper comparison. / 跨論文比較前先讀四類標籤清單、輔助任務及外部群體定義。 | [10.1109/JBHI.2026.3664231](https://doi.org/10.1109/JBHI.2026.3664231) |
| 39 | Federated prototype learning / 聯邦原型學習 | Prototype explanations and simulated partitions are distinct from attributions in paired color–gray models. / 原型式解釋及模擬分組，與彩色／灰階配對模型的歸因是不同方法。 | [10.1016/j.isci.2026.115729](https://doi.org/10.1016/j.isci.2026.115729) |
| 40 | Optimized vision transformer / 最佳化視覺 Transformer | Before using headline performance, verify how records, segment duplicates and patients enter each split. / 引用整體表現前，先核對記錄、重複片段及病人在各切分的分配方法。 | [10.1007/s11042-024-20113-1](https://doi.org/10.1007/s11042-024-20113-1) |
| 41 | Two-dimensional beat-score maps / 二維心搏分數圖 | Learned two-dimensional representations and target-domain adaptation. Rhythm endpoints and fine-tuning shape conclusions. / 以學習式二維表示及目標領域適配為主；節律終點與微調方式會影響結論。 | [10.3390/app15105535](https://doi.org/10.3390/app15105535) |
| 42 | Reliability-aware multilabel ECG diagnosis / 考量可靠性的多標籤心電圖診斷 | A close topic for robustness, calibration and saliency. Indexed abstract and DOI were located. Publisher full-text access remained unresolved. / 主題與穩健性、校準及顯著圖密切相關。已找到索引摘要及 DOI，出版社全文仍無法確認可取用。 | [10.37943/wwsq922](https://doi.org/10.37943/wwsq922) |
| 43 | Offline ECG decision support framework / 離線心電圖決策輔助框架 | Read the separation between deterministic rules, waveform scores and an optional visual-language layer, and the device used for timing. / 閱讀確定性規則、波形分數與可選視覺語言層的分工，以及延遲量測所用設備。 | [10.1088/1361-6579/aeaded](https://doi.org/10.1088/1361-6579/aeaded) |
| 44 | MRAST-Net compact temporal model / MRAST-Net 精簡時序模型 | The supplied abstract and indexed record have incomplete numerical fields. Consult the primary tables before extracting numbers. / 匯出的摘要與索引紀錄有不完整數值欄，應查核正式結果表後再擷取數字。 | [10.1088/2057-1976/aec456](https://doi.org/10.1088/2057-1976/aec456) |
| 45 | SimCardioNet ECG image classification / SimCardioNet 心電圖影像分類 | Read the multiclass image task and evaluate the separation of source records across rendered images. / 閱讀多類別影像任務，並檢查由同一來源紀錄產生的影像是否跨切分。 | [10.1038/s41598-026-36932-1](https://doi.org/10.1038/s41598-026-36932-1) |
| 46 | Paper-ECG digitization and classification / 紙本心電圖數位化與分類 | Digitization and disease classification are distinct stages. Read how the hospital dataset enters retraining and evaluation. / 數位化與疾病分類為不同階段；須查明醫院資料如何用於重新訓練與評估。 | [10.1007/s12055-025-02140-1](https://doi.org/10.1007/s12055-025-02140-1) |
| 47 | Paired ECG image and waveform database / 配對心電圖影像及波形資料庫 | Multiple images can originate from the same ECG. Split at the parent record or patient level as the task demands. / 多張影像可以來自同一 ECG；依研究問題在來源紀錄或病人層級切分。 | [10.1088/1361-6579/ae85b2](https://doi.org/10.1088/1361-6579/ae85b2) |
| 48 | Masked multi-lead distillation / 遮罩式多導程知識蒸餾 | Student models, lead choices and simulated resource tests define the comparison. / 學生模型、導程選擇及模擬資源測試共同界定比較方式。 | [10.1049/htl2.70108](https://doi.org/10.1049/htl2.70108) |
| 49 | Systematic reduced-lead reconstruction benchmark / 標準導程縮減的系統性重建基準 | The study searches subsets of standard leads and validates shared tasks. V7–V9 need a measured posterior reference. / 研究搜尋標準導程子集並驗證共通任務；V7–V9 仍需實測後壁導程參考。 | [10.3389/fcvm.2026.1856211](https://doi.org/10.3389/fcvm.2026.1856211) |
| 50 | Ultra-short-window heart-rate variability / 極短時間窗的心率變異分析 | A quality-gated regression example with an RMSSD reference. Transfer depends on acquisition and the target definition. / 以 RMSSD 為參考的品質把關迴歸範例；可移轉性依擷取條件及目標定義而異。 | [10.1038/s41598-026-48463-w](https://doi.org/10.1038/s41598-026-48463-w) |

## Additional reading from the full-text and standards review / 全文與指引審讀的補充選讀

| Source / 來源 | Where to use it / 適用章節 | Reference / 參考 |
|---|---|---|
| O'Keefe, Hammill, Freed and Pogwizd, The Complete Guide to ECGs, third edition. / 第三版心電圖教科書。 | Systematic reading, morphology differentials, lead reversal and teaching cases. / 系統判讀、形態鑑別、導程接反與教學病例。 | ISBN 978-0-7637-6405-0 |
| Chen, Tseng, Huang and Lu, demographic color encoding. / 人口學配色編碼研究。 | Chapter 5, where added clinical variables and fixed colors answer distinct questions. / 第五章，加入臨床變數與固定配色所回答的不同問題。 | [DOI 10.1016/j.artmed.2024.102809](https://doi.org/10.1016/j.artmed.2024.102809) |
| Hutchinson, Nkgari and Alahmadi, QT pseudocoloring, preprint. / QT 偽彩色預印本。 | Chapter 7, close related work with an explicit clinical prior and a binary nomogram-derived label. / 第七章，將臨床先驗編入配色，且採列線圖衍生二元標籤的相關研究。 | [arXiv:2611.09971](https://arxiv.org/abs/2611.09971) |
| Lin et al., AI-enabled ECG review. / 人工智慧心電圖回顧。 | Chapter 11, where research discrimination, workflow and clinical benefit each need evidence. / 第十一章，研究判別力、流程與臨床效益所需的證據。 | [DOI 10.1038/s44321-025-00351-y](https://doi.org/10.1038/s44321-025-00351-y) |
| Selvaraju et al., Grad-CAM, and Adebayo et al., saliency sanity checks. / Grad-CAM 與顯著圖合理性檢查。 | Chapter 8, for the attribution equation and randomization controls. / 第八章，歸因公式及隨機化對照。 | [DOI 10.1109/ICCV.2017.74](https://doi.org/10.1109/ICCV.2017.74) · [NeurIPS proceedings](https://proceedings.neurips.cc/paper/2018/hash/294a8ed24b1ad22ec2e7efea049b8737-Abstract.html) |
| Gliner et al., clinically meaningful ECG model interpretability. / 具臨床意義的心電圖模型解釋。 | Chapter 8, as an example of clinical reference review for explanations. / 第八章，解釋結果納入臨床參考複核的案例。 | [DOI 10.1038/s41746-025-01467-8](https://doi.org/10.1038/s41746-025-01467-8) |
| Setoguchi et al., measured and synthesized posterior ECGs. / 實測與合成後壁導程。 | Chapter 9, for synchronous acquisition and ST agreement in a controlled setting. / 第九章，受控情境下同步量測及 ST 一致性。 | [DOI 10.1016/j.jelectrocard.2026.154419](https://doi.org/10.1016/j.jelectrocard.2026.154419) |
| von Bachmann et al., electrolyte prediction. / 電解質估測。 | Chapter 10, for ECG–lab time windows and continuous or probability targets. / 第十章，ECG 與檢驗配對時窗，以及連續值或機率目標。 | [DOI 10.1038/s41598-024-65223-w](https://doi.org/10.1038/s41598-024-65223-w) |

## References / 參考資料

1. Notebook 15 project literature synthesis and underlying experiments. / 第 15 號筆記本的論文文獻整合與相關實驗。[Evidence synthesis / 證據整合](../../notebook15_evidence.md)
2. Wagner et al. Project data release. / 專案實際使用的資料版本。[DOI 10.13026/kfzx-aw45](https://doi.org/10.13026/kfzx-aw45)
3. Collins et al. TRIPOD+AI reporting standard for prediction studies. / 預測研究報告指引。[DOI 10.1136/bmj-2023-078378](https://doi.org/10.1136/bmj-2023-078378)
