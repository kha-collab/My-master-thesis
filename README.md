# Evaluating Waveform, Spatial and Color-Coded Representations for Multi-Label Electrocardiogram Classification Using Deep Learning

**A modelling- and preprocessing-focused study of waveform, demographic-coloring and spatial ECG representations.**  
**以波形、人口學著色與空間心電圖表示為核心的模型與前處理研究。**

Author: Kyaw Htin Aung (丘寶廷)  
作者：Kyaw Htin Aung（丘寶廷）

Programme: Master Program of AI Application in Health Industry, Kaohsiung Medical University  
學程：[高雄醫學大學人工智慧健康產業應用碩士學位學程](https://aihi.kmu.edu.tw/index.php/zh-tw/)

Thesis supervisor: Prof. Henry Horng-Shing Lu  
論文指導教授：Prof. Henry Horng-Shing Lu

Clinical advisor: Dr. Tsai  
臨床顧問：Dr. Tsai

Documentation updated: 1 January 2027  
文件更新日期：2027 年 1 月 1 日

> This repository includes the locked Candidate C protocol, the renderer used for evaluation, a patient-bootstrap scoring command and 24 published aggregate results.  
> 本儲存庫收錄 Candidate C 的鎖定流程、評估時使用的繪圖程式、病人群集重抽樣計分工具，以及 24 列已公布的彙總結果。

> Start with the CPU example to see how one color–gray comparison is scored. The example uses fabricated data. [Run the checks / 執行範例](docs/candidate_c_qc.md)  
> CPU 範例使用虛構資料，可查看彩色與灰階的成對計分過程。[執行範例 / Run the checks](docs/candidate_c_qc.md)

> **QC update (31 December 2026):** N13H found a fivefold local-versus-official voltage-conversion discrepancy in 40 sampled training ECGs. Historical pipeline provenance and physical calibration remain qualified; saved-prediction results are retained, synthetic posterior amplitudes are not clinically validated, and Georgia inference remains on HOLD. [Read the bilingual calibration dependency matrix](docs/calibration_provenance_qc.md).  
> **品管更新（2026 年 12 月 31 日）：** N13H 於 40 筆抽樣訓練 ECG 發現本地與官方電壓換算相差五倍。歷史流程來源及實體校準仍受限制；保留保存預測結果，合成後壁振幅未經臨床驗證，Georgia 推論仍暫緩。[閱讀雙語校準相依性矩陣](docs/calibration_provenance_qc.md)。

## Research computing environment and data preservation / 研究運算環境與資料保存

This thesis is conducted using a hybrid personal-computing and cloud-computing workflow. My primary local research workstation is an Apple Mac mini with the M2 Pro chip. I also use a 2018 11-inch iPad Pro for MATLAB-based signal-processing work and Kaggle cloud notebooks for preprocessing and NVIDIA CUDA-based deep-learning experiments.  
本論文採用結合個人運算與雲端運算的研究流程。我的主要本機研究工作站為搭載 Apple M2 Pro 晶片的 Mac mini，另使用 2018 年款 11 吋 iPad Pro 進行 MATLAB 訊號處理，並透過 Kaggle 雲端筆記本執行前處理及使用 NVIDIA CUDA 的深度學習實驗。

| Platform / 平台 | Software and environment / 軟體與環境 | Research role / 研究用途 |
|---|---|---|
| Apple Mac mini (M2 Pro) | macOS, Jupyter Notebook, Python, NumPy, SciPy | Main local workstation: ECG preprocessing (N03), data analysis, software development, QC and evidence management. / 主要本機工作站：心電圖前處理（N03）、資料分析、程式開發、品質管制及證據管理。 |
| Apple iPad Pro 11-inch (2018) | MathWorks MATLAB environment / MathWorks MATLAB 環境 | Independent ECG preprocessing implementation and cross-environment numerical validation. / 獨立心電圖前處理實作與跨環境數值驗證。 |
| Kaggle cloud notebooks / Kaggle 雲端筆記本 | Python, SciPy, PyTorch; NVIDIA CUDA GPU runtime when required / 視需要使用 NVIDIA CUDA GPU 執行環境 | Cloud-based preprocessing (N05), model training, inference, explainability and computational reproducibility experiments. / 雲端前處理（N05）、模型訓練、推論、可解釋性及運算可重現性實驗。 |
| KMU institutional Microsoft OneDrive / 高雄醫學大學機構版 Microsoft OneDrive | University-provided 1 TB storage / 校方提供 1 TB 儲存空間 | Research results, selected checkpoints, notebook outputs, evaluation tables, figures, manifests and QC archive backups. / 研究結果、已選定模型權重、筆記本輸出、評估表格、圖表、清單及品管封存備份。 |
| GitHub | Git version control / Git 版本控制 | Public research documentation, reviewed code, aggregate evidence and bilingual educational materials. / 公開研究文件、經審閱的程式碼、彙總證據及雙語教材。 |

The Mac mini uses Apple Silicon, not an NVIDIA CUDA GPU. CUDA-based experiments therefore use Kaggle's cloud GPU environment rather than native CUDA execution on the Mac or iPad. The iPad is used to access the MathWorks MATLAB environment; this does not imply that the full MATLAB computational engine runs locally on the tablet.  
Mac mini 採用 Apple Silicon，而非 NVIDIA CUDA GPU。因此，使用 CUDA 的實驗透過 Kaggle 雲端 GPU 環境執行，而非在 Mac 或 iPad 上原生執行 CUDA。iPad 用於存取 MathWorks MATLAB 環境，並不表示完整 MATLAB 運算引擎在平板本機執行。

### Three preprocessing pathways and preservation / 三種前處理途徑與保存流程

```mermaid
flowchart TD
    A["PTB-XL source / 原始資料"] --> B["Mac mini M2 Pro<br/>Jupyter + Python/SciPy"]
    A --> C["2018 iPad Pro<br/>MathWorks MATLAB"]
    A --> D["Kaggle cloud / 雲端<br/>Python/SciPy"]
    B --> E["Reference preprocessing<br/>參考前處理 N03"]
    C --> F["Independent validation<br/>獨立驗證"]
    D --> G["Cloud preprocessing<br/>雲端前處理 N05"]
    E --> H["Model development and QC<br/>模型開發及品管"]
    F --> H
    G --> H
    H --> I["Kaggle NVIDIA CUDA as required<br/>依需求使用雲端 GPU"]
    H --> J["Local research archive<br/>本機研究封存"]
    I --> J
    J --> K["KMU OneDrive 1 TB<br/>校方雲端備份"]
    H --> L["Reviewed public evidence<br/>GitHub 審閱後公開證據"]
```

The three preprocessing implementations provide complementary reference, independent validation and cloud-production pathways. They should not be interpreted as proof of full historical byte identity or identical physical calibration. The recovered evidence and remaining input-provenance qualifications are documented in the [preprocessing record](docs/preprocessing.md) and [Micro-QC closeout](docs/micro_qc_20261231.md).  
三種前處理實作分別提供參考、獨立驗證與雲端生產途徑，彼此互補；但不能視為歷史完整位元組一致或實體校準完全相同的證明。已復原證據與剩餘輸入來源限制記載於[前處理紀錄](docs/preprocessing.md)及[微型品管結案報告](docs/micro_qc_20261231.md)。

Research artifacts are backed up using the university-provided OneDrive storage alongside local copies, with SHA-256 checks where documented. The December 31 closeout verified six QC packages and three consolidation files against local and mounted OneDrive copies; remote cloud restoration and travel-device offline access remain untested. Private or restricted evidence is not made public through GitHub, and any storage of controlled-access data remains subject to applicable institutional and data-use requirements.  
研究產物除本機副本外，亦備份至校方提供的 OneDrive 儲存空間，並依紀錄執行 SHA-256 校驗。12 月 31 日結案已核對六組品管工作包及三份整合檔案的本機與掛載 OneDrive 副本；遠端雲端還原與旅行裝置離線存取尚未測試。私人或受限制的證據不透過 GitHub 公開，受管制資料的儲存須遵循適用的機構規範及資料使用要求。

## Micro-QC closeout (31 December 2026) / 微型品管結案（2026 年 12 月 31 日）

**Six bounded investigations closed; six local and mounted OneDrive evidence packages verified in the reported closeout. Conditional PASS for historical thesis consolidation, not clinical approval.**  
**六項限定調查已結案；回報結案中六組本機及掛載 OneDrive 證據包核對通過。歷史論文整合有條件通過，非臨床核准。**

| Evidence / 證據 | Latest outcome / 最新結果 |
|---|---|
| N03–N06 training sample / 訓練抽樣 | 16/16 official records, 480,000/480,000 float32 values matched / 官方紀錄及數值全數相符 |
| N05–N08 provenance / 來源追溯 | 10/10 metadata recovered; 44/44 names and sizes / 中繼資料復原、分塊名稱與大小核對 |
| N11 cache / 快取 | 144/144 recorded entries agree with completed working manifest; exact training cache still missing / 記錄相符，確切訓練快取仍缺 |
| N12–N13B | Numerical tolerance passed; conditional amplitude scenario only / 數值容許值通過；僅條件式振幅情境 |
| N14 XAI | 390/390 aggregate rows reproduced; clinical review pending / 彙總列重現；臨床審閱待辦 |
| N09 matching / 配對 | Search closed; original pairs unavailable / 搜尋結案；原始配對未取得 |

[Read the full bilingual QC report, flowchart, threshold table and verification guide / 閱讀完整雙語品管報告、流程圖、門檻表及核對指南](docs/micro_qc_20261231.md)

## Supplementary development result · Notebook 16 / 補充開發成果 · 第 16 號筆記本

[![Six matched ECG representations, absolute macro AUROC, AP and Brier with paired-patient bootstrap intervals / 六組配對心電圖表示之宏平均 AUROC、AP 與 Brier 信賴區間](docs/figures/n16-six-arm-performance.png)](docs/notebook16_physiological_coloring.md)

**Physiological coloring: +0.5921 percentage points macro AUROC over grayscale (95% CI +0.2925 to +0.8930); +0.5319 points over displaced color (+0.2238 to +0.8582).**  
**生理著色：** 相較灰階，宏平均 AUROC 提高 0.5921 個百分點（95% 信賴區間 +0.2925 至 +0.8930）；相較移位著色，提高 0.5319 個百分點（+0.2238 至 +0.8582）。

Six matched arms, 2,146 development-validation ECGs from 1,917 patients, 2,000 paired patient-cluster bootstrap replicates. **Fold 9 only; no independent test, no clinical segmentation validation, single training seed, unadjusted intervals.** [Read methods, five figures and limitations / 閱讀方法、五張圖與限制](docs/notebook16_physiological_coloring.md)  
六組配對實驗，1,917 位病人的 2,146 筆開發驗證 ECG，以及 2,000 次成對病人群集自助重抽樣。**僅第 9 折；無獨立測試、未經臨床分段驗證、單一訓練種子、未校正信賴區間。**

## Featured result · Notebook 14 / 精選成果 · 第 14 號筆記本

[![Three PTB-XL ECG examples with color and grayscale Grad-CAM overlays / 三組 PTB-XL 心電圖的彩色與灰階 Grad-CAM 疊圖](docs/figures/n14-waveform-gradcam.webp)](docs/notebook14_xai.md#waveform-and-grad-cam-gallery--波形與-grad-cam-圖集)

Each row pairs the same ECG and target across color and grayscale. The columns show each rendered ECG alongside its Grad-CAM overlay. [View both figures and pilot results.](docs/notebook14_xai.md)  
每列比較同一筆心電圖及目標類別在彩色與灰階模型中的結果，並將各組心電圖與 Grad-CAM 疊圖並列。[查看兩張圖與先導分析結果。](docs/notebook14_xai.md)

Waveforms adapted from Wagner et al., [PTB-XL v1.0.3](https://doi.org/10.13026/kfzx-aw45), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).  
波形改編自 Wagner 等人之 [PTB-XL v1.0.3](https://doi.org/10.13026/kfzx-aw45)，採 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 授權。

## Documentation / 文件導覽

- [Micro-QC consolidated closeout / 微型品管整合結案](docs/micro_qc_20261231.md) — recovered provenance, numerical checks, residual limitations and private archive fingerprints / 復原來源、數值核對、剩餘限制及私人封存指紋。

- [Calibration provenance and final QC matrix / 電壓校準來源及最終品管矩陣](docs/calibration_provenance_qc.md) — thesis claim boundaries and Georgia HOLD / 論文論述界線與 Georgia 暫緩。

- [Notebook 16 physiological coloring experiment / 第 16 號筆記本生理著色實驗](docs/notebook16_physiological_coloring.md) — six-arm development-validation evidence, five figures and private-archive provenance / 六組開發驗證實驗、五張圖及私人封存來源追溯。

- [Notebook 16 supplementary post-QC audit / 第 16 號筆記本追加品質稽核](docs/notebook16_supplementary_post_qc_audit.md) — descriptive engineering audit and completed standalone fresh-run sampled CPU recovery (480/480); five supplementary figures / 工程描述性稽核及已完成之獨立全新環境抽樣 CPU 復原（480／480）；五張補充圖。

- [Thesis results and literature comparisons / 論文結果與文獻比較](docs/thesis_comparisons.md)  
  Compare waveform, age-color, fixed lead-color and QT pseudocolor studies with their task and cohort limits.  
  對照波形、年齡著色、固定導程配色及 QT 偽彩色研究，並列出任務與族群的比較界線。
- [Clinical validation plan / 臨床驗證規劃](docs/clinical_validation_plan.md)  
  Reference standards for external ECG classification, posterior leads and serum potassium.  
  外部心電圖分類、後壁導程與血清鉀研究的參考標準。
- [Illustrated ECG knowledge section / 心電圖圖解知識專區](docs/knowledge/README.md)
- [Bilingual ECG and medical AI textbook / 心電圖與醫療人工智慧雙語教材](docs/knowledge/textbook/README.md) — four initial chapters, runnable examples and the 13-volume curriculum / 首批四章、可執行範例及十三冊課程。
- [Literature and clinical knowledge / 文獻與臨床知識](docs/knowledge/literature/README.md) — bilingual annotated sources, DOI register, N16 research gaps and manuscript citations / 雙語註解書目、DOI 登錄、N16 研究缺口及論文引用。
- [Notebook figure gallery / 筆記本圖集](docs/notebook_figures.md)  
  Recorded training ECGs in color and matched grayscale, preprocessing examples and fold-10 reliability curves.  
  實測訓練集心電圖的彩色與配對灰階圖、前處理範例及第 10 折可靠度曲線。
- [Notebook 15 evidence synthesis and reproduced comparisons / 第 15 號筆記本證據整合與重現結果](docs/notebook15_evidence.md)
- [Notebook 13 validation evidence and bilingual figures / 第 13 號筆記本驗證證據與雙語圖表](docs/notebook13_validation.md)
  - Posterior cache reproducibility and Georgia calibration, duplicate and QC findings; no external model performance yet. / 後壁快取數值重現、Georgia 校正、重複與品質稽核；尚無外部模型效能。
- [Notebook 14 XAI pilot / 第 14 號筆記本 XAI 先導分析](docs/notebook14_xai.md)
- [Candidate C results, figures and runnable examples / Candidate C 結果、圖表與可執行範例](docs/candidate_c_qc.md)
- [Notebook 12 signal paths and posterior-lead QC / 第 12 號筆記本的訊號來源與後壁導程品管](docs/notebook12_qc.md)

- [Frozen preprocessing record / 凍結前處理紀錄](docs/preprocessing.md)  
  Jupyter/SciPy reference processing, MATLAB independent validation, Kaggle/SciPy reproduction, QC and cohort reconciliation.  
  Jupyter/SciPy 參考前處理、MATLAB 獨立驗證、Kaggle/SciPy 重現、QC 與 cohort 對齊說明。
- [Model registry / 模型登錄表](docs/model_registry.csv)  
  Compact registry of recorded model entries and evidence gaps.  
  已記錄模型與證據缺口的精簡登錄表。
- [Reproduction guide / 重現指南](docs/reproduction.md)  
  Evidence-first requirements for metric recalculation, inference reproduction and training reproduction.  
  以證據為優先的指標重算、推論重現與訓練重現要求。
- [Candidate C model card / Candidate C 模型卡](docs/candidate_c_model_card.md)  
  Intended task, training settings, evaluation summary and limitations.  
  預定任務、訓練設定、評估摘要與限制。
- [Public data and provenance policy / 公開資料與來源追溯政策](docs/data_provenance.md)  
  What may be published here, what stays external, and how derived artifacts should be identified.  
  說明哪些內容可公開、哪些資料維持外部保存，以及衍生產物的識別方式。

## Research questions / 研究問題

The first three questions concern five-superclass, multilabel classification. The fourth defines the planned frozen-model explanation study.  
前三題探討五大診斷類別的多標籤分類。第四題為規劃中的凍結模型解釋研究。

1. How do learned spatial representations compare with a direct 1D waveform baseline?  
   學習式空間表示與直接 1D 波形基準相比，表現如何？
2. What does demographic-based coloring contribute, and how should it be compared with grayscale controls?  
   以人口學資訊進行著色能提供什麼額外資訊？應如何與灰階對照進行公平比較？
3. Does Candidate C color provide a measurable advantage over luminance grayscale under the documented shared architecture and training settings?  
   在已記錄的相同架構與訓練設定下，Candidate C 彩色表示是否比亮度灰階具有可量化的優勢？
4. Which input regions influence the frozen models, and are their explanations faithful and stable?  
   哪些輸入區域會影響凍結模型？這些解釋是否具有忠實性與穩定性？

Posterior-lead reconstruction and ECG-based potassium estimation are continuing branches. Classification results do not establish waveform-reconstruction accuracy or potassium-estimation validity.  
後壁導程重建與以 ECG 估測血鉀是持續進行中的研究分支。分類結果本身不能證明波形重建準確度或血鉀估測有效性。

The broader research question asks which spatial or physiological information a standard 12-lead ECG can support. Each task requires its own reference measurements.  
更廣泛的研究問題是標準 12 導程心電圖能提供哪些空間或生理資訊，各項任務皆須有相應的參考量測。

## Data and preprocessing / 資料與前處理

| Item / 項目 | Project definition / 專案定義 |
|---|---|
| Source / 資料來源 | PTB-XL v1.0.3 |
| Source records / 原始記錄 | 21,799 ECGs |
| Source patients / 原始病人 | 18,869 patients |
| Frozen source rate / 凍結前原始取樣率 | 500 Hz |
| Frozen output rate / 凍結後輸出取樣率 | 250 Hz |
| Output shape / 輸出形狀 | 2,500 × 12 |
| Intended physical unit / 預定物理單位 | mV (historical calibration qualified / 歷史校準有條件) |
| Lead order / 導程順序 | I, II, III, aVR, aVL, aVF, V1–V6 |
| Preprocessing exclusion / 前處理排除 | ECG 12722 / patient 2818, low-variance/flat V5 |
| Preprocessing-ready cohort / 前處理後可用 cohort | 21,798 ECGs; 18,868 patients |
| Supervised analytic cohort / 監督式分析 cohort | 21,387 ECGs |

The frozen signal pipeline is: high-pass 0.50 Hz Butterworth order 2 → low-pass 100 Hz Butterworth order 4 → 50 Hz notch Q=30 → resample 500→250 Hz → float32/single in the historical nominal mV convention.  
凍結訊號處理流程為：0.50 Hz 二階 Butterworth 高通 → 100 Hz 四階 Butterworth 低通 → 50 Hz notch（Q=30）→ 500→250 Hz 重取樣 → 依歷史名目 mV 慣例保存 float32/single。

The historical 250 Hz classification array was recorded in nominal mV; original training-array identity and full physical calibration remain unestablished. N06 fits its shared RMS on training data. N08 reuses the N06 RMS through a different storage pathway. N11 scales each lead for display; ideal gain cancellation is not verified pixel or prediction invariance.  
歷史 250 Hz 分類陣列以名目 mV 記錄；原始訓練陣列身分與完整實體校準尚未建立。N06 以訓練集估計共用 RMS；N08 由不同儲存途徑沿用 N06 RMS。N11 逐導程調整顯示尺度；理想增益抵銷非像素或預測不變性證明。

The 21,387-record supervised cohort is smaller than the 21,798 preprocessing-ready cohort because 411 additional records do not contain at least one mapped target class for the five-superclass modelling task.  
21,387 筆監督式分析 cohort 小於 21,798 筆前處理後可用 cohort，是因為另有 411 筆記錄在五大 superclass 模型任務中沒有至少一個可映射目標類別。

See [docs/preprocessing.md](docs/preprocessing.md) for the full cross-environment QC and reconciliation record.  
完整的跨環境 QC 與 cohort 對齊紀錄請參閱 [docs/preprocessing.md](docs/preprocessing.md)。

## Prediction task / 預測任務

| Item / 項目 | Project definition / 專案定義 |
|---|---|
| Training / 訓練 | 17,083 ECGs; folds 1–8 |
| Validation / 驗證 | 2,146 ECGs; fold 9 |
| Held-out test / 保留測試集 | 2,158 ECGs from 1,877 patients; fold 10 |
| Target order / 目標順序 | NORM, MI, STTC, CD, HYP |
| Learning task / 學習任務 | Multi-label classification with sigmoid outputs / 使用 sigmoid 輸出的多標籤分類 |

**HYP means hypertrophy/enlargement, not hyperkalemia.**  
**HYP 代表心肌肥厚／心臟擴大，而不是高血鉀。**

Targets are not mutually exclusive softmax classes.  
這些目標並不是互斥的 softmax 類別。

The five targets follow the presence of mapped SCP diagnostic codes, including codes with a likelihood value of zero (unknown in PTB-XL). The historical rule preserves overlaps with NORM and requires at least one mapped superclass for eligibility.  
五項標籤以映射後的 SCP 診斷碼是否出現為準，包含 likelihood 為 0 的代碼（PTB-XL 定義為未知）。歷史規則保留與 NORM 的重疊，一筆記錄至少需對應到一個診斷大類才納入分析。[PTB-XL v1.0.3 說明 / Dataset documentation](https://physionet.org/content/ptb-xl/1.0.3/)

Frozen split SHA-256:  
凍結資料切分 SHA-256：

```
935cbe9c3f51fcc664e816e4703062839a0bc46fc16882dc6a5049c0c43738ae
```

## Model families and experiment map / 模型家族與實驗地圖

| Notebook | Model-building role / 模型角色 | Documented status / 已記錄狀態 |
|---|---|---|
| N01–N05 | Dataset understanding, EDA and preprocessing/QC / 資料理解、EDA、前處理與 QC | Core preprocessing now documented / 核心前處理已文件化 |
| N06 | PTBXL_CompactResNet1D_v1 waveform baseline / 波形基準 | Training and internal test evaluation reported complete / 已記錄完成訓練與內部測試 |
| N07 | Age-color representation and grayscale control / 年齡著色與灰階對照 | Historical experiments; artifact reconciliation remains / 歷史實驗；仍需完成 artifact 對齊 |
| N08 | SpatialLeadTimeCNN with lead/time and view coordinates / 導程時間與視角座標空間表示 | Training and internal test evaluation reported complete / 已記錄完成訓練與內部測試 |
| N09 | Statistical and demographic-matched comparisons / 統計與人口學配對比較 | Evaluation work; not a new model / 評估工作；非新模型 |
| N10 | Original-coloring experiments and protocol / 原始 Coloring 實驗與流程 | Inventory still under source review / 實驗清單仍需來源核對 |
| N11 | Candidate C color vs luminance grayscale / Candidate C 彩色 vs 亮度灰階 | Both arms trained; comparison completed through N12 / 兩組皆已訓練；比較延續至 N12 |
| N12 | Synthetic posterior-lead exploration/QC + N11 continuation / 合成後壁導程探索/QC + N11 延續 | No measured V7–V9 validation established / 尚未建立實測 V7–V9 驗證 |
| N13 | [Validation evidence v7 / 驗證證據第 7 版](docs/notebook13_validation.md) | Posterior numerical audit completed; Georgia technical audit completed, clinical mapping and external performance pending / 後壁數值稽核及 Georgia 技術稽核完成；臨床對應及外部效能待完成 |
| N14 | Frozen-model XAI / 凍結模型 XAI | Fold-9 pilot completed, clinical morphology review pending / 第 9 折先導分析已完成，臨床波形形態待審閱 |
| N15 | Evidence synthesis and reproducibility / 證據整合與可重現性 | Both fold-10 comparisons independently recalculated; v2 writing package drafted / 已獨立重算兩項第 10 折比較，並完成 v2 寫作資料包初稿 |
| N16 | [Physiological and quantitative coloring / 生理及定量著色](docs/notebook16_physiological_coloring.md) | Six matched arms completed; fold-9 development-validation only, clinical segmentation and independent testing pending / 六組配對實驗完成；僅第 9 折開發驗證，臨床分段與獨立測試待完成 |

Notebook numbers reflect the working history. Scientific comparisons are organized by experiment and provenance rather than notebook number alone.  
Notebook 編號反映工作歷程；科學比較以實驗與來源追溯為主，而不是只依 notebook 編號整理。

### N06: waveform baseline / 波形基準

The recorded configuration uses a compact residual 1D network with global average pooling and five outputs. Signals are scaled using a shared RMS value fitted on training data only.  
已記錄設定使用精簡 residual 1D 網路、global average pooling 與五個輸出。訊號以只從訓練資料擬合的 shared RMS 進行縮放。

Training uses Adam, unweighted BCEWithLogitsLoss, validation-BCE checkpoint selection, learning-rate reduction and early stopping.  
訓練使用 Adam、未加權 BCEWithLogitsLoss、依 validation BCE 選擇 checkpoint、學習率下降與 early stopping。

### N08: spatial representation / 空間表示

SpatialLeadTimeCNN evaluates a lead/time representation incorporating view-coordinate information. Because architecture, representation and historical input pathways differ from N06, this is a **complete-pipeline comparison**, not an isolated test of architecture or color.  
SpatialLeadTimeCNN 評估結合導程／時間與視角座標資訊的表示方式。由於其架構、表示方式與歷史輸入途徑均不同於 N06，因此這是**完整建模流程比較**，非單獨評估架構或色彩的效果。

### N11: Candidate C color versus grayscale / Candidate C 彩色與灰階比較

| Component / 元件 | Recorded configuration / 已記錄設定 |
|---|---|
| Architecture / 架構 | timm legacy_xception |
| Arms / 組別 | Candidate C color and luminance grayscale / Candidate C 彩色與亮度灰階 |
| Render size / 渲染尺寸 | 384 × 512 |
| Gray derivation / 灰階來源 | PIL RGB→L from the same color render, then replicated to 3 channels / 由相同彩色渲染以 PIL RGB→L，再複製為 3 通道 |
| Normalization / 正規化 | image / 127.5 − 1.0 |
| Initialization / 初始化 | Shared recorded initial checkpoint / 共用已記錄初始 checkpoint |
| Seed | 42 |
| Optimizer / 優化器 | Adam; learning rate 0.0001; weight decay 0 |
| Batch size | 8 |
| Loss / 損失函數 | BCEWithLogitsLoss |
| Checkpoint selection / checkpoint 選擇 | Lowest validation BCE / 最低 validation BCE |
| Early stopping | patience 7 |
| Precision / 精度 | CUDA FP16 autocast with gradient scaling |

Both arms completed 10 epochs and reached their lowest validation BCE at epoch 3. The locked protocol specified macro AUROC as the primary test metric.  
兩組皆完成 10 輪訓練，第 3 輪的驗證 BCE 最低。訓練前鎖定的流程將宏平均 AUROC 指定為主要測試指標。

![Same invented signal rendered with fixed lead colors and matched grayscale / 同一組虛構訊號的固定導程配色與亮度灰階圖](docs/figures/candidate-c-rendering.png)

Each row displays ten seconds from one lead. The two versions share their geometry and lead-dependent brightness. The within-lead scaling limits comparisons of absolute amplitude across leads.  
每列顯示一個導程的十秒訊號。兩種影像保留相同的幾何配置及各導程的對應亮度。各導程分別縮放，因而限制導程間絕對振幅的比較。

## Reported internal evaluation / 已記錄的內部評估

Values below are rounded summaries. Original machine-readable outputs remain authoritative for exact calculations.  
下列數值為四捨五入摘要；精確計算仍以原始機器可讀輸出為準。

| Experiment / 實驗 | Macro AUROC ↑ | Macro AP ↑ | Macro Brier ↓ |
|---|---:|---:|---:|
| N06 waveform baseline / 波形基準 | 0.932798 | 0.835431 | 0.078989 |
| N08 spatial representation / 空間表示 | 0.926166 | 0.825882 | 0.081641 |
| N11 Candidate C color / 彩色 | 0.9127 | 0.7812 | 0.0891 |
| N11 Candidate C luminance gray / 亮度灰階 | 0.9130 | 0.7822 | 0.0892 |

These values describe the reported systems on the project test cohort. They do not isolate architecture, representation and demographic-input effects across all rows.  
這些數值描述各已記錄系統在專案測試 cohort 上的表現，但不能跨所有列單獨分離架構、表示方式與人口學輸入的個別效果。

### N06 versus N08 / N06 與 N08

The saved N09 notebook records 5,000 valid patient-cluster bootstrap draws for AUROC and AP. Brier used a separate 5,000-draw run.  
N09 封存筆記本記錄 AUROC 與 AP 共 5,000 次有效的病人群集自助重抽樣。Brier 分數另以 5,000 次重抽樣估計。 [Methods and figure / 方法與圖表](docs/notebook15_evidence.md)

| Metric / 指標 | N06 minus N08 / N06−N08 | Reported 95% interval / 已記錄 95% 區間 |
|---|---:|---|
| Macro AUROC | +0.006632 | [+0.003173, +0.010070] |
| Macro AP | +0.009549 | [+0.002117, +0.016886] |
| Macro Brier | −0.002652 | [−0.004705, −0.000576] |

The comparison favors the waveform baseline on these metrics. Demographic-matched analyses are post-hoc sensitivity analyses; the full cohort remains primary.  
這些指標的比較較有利於波形基準。人口學配對分析屬於事後敏感度分析；完整 cohort 仍為主要分析。

### Candidate C color versus grayscale / Candidate C 彩色與灰階

The paired patient-cluster bootstrap reportedly produced 2,000 valid draws.  
已記錄的成對 patient-cluster bootstrap 產生 2,000 次有效抽樣。

| Metric / 指標 | Color / 彩色 | Gray / 灰階 | Gray−color / 灰階−彩色 | Reported 95% interval / 已記錄 95% 區間 |
|---|---:|---:|---:|---|
| Macro AUROC | 0.9127 | 0.9130 | +0.0002 | [−0.0031, +0.0035] |
| Macro AP | 0.7812 | 0.7822 | +0.0010 | [−0.0062, +0.0081] |
| Macro BCE | 0.2924 | 0.2947 | +0.0022 | [−0.0038, +0.0075] |
| Macro Brier | 0.0891 | 0.0892 | +0.0000 | [−0.0017, +0.0017] |

Differences were calculated before rounding; subtraction of displayed arm values may differ from displayed differences.  
差異是在四捨五入前計算，因此直接以表中顯示值相減可能與顯示的差異略有不同。

**Interpretation:** No clear overall color advantage was detected. These intervals do not establish equivalence. Patient resampling describes uncertainty for the evaluated frozen models; it does not quantify variability across independent training seeds.  
**解讀：** 尚未觀察到明確的整體彩色優勢。這些區間不能證明兩者等效。病人層級重抽樣描述的是已評估凍結模型的不確定性，並不量化不同訓練 seed 之間的變異。

The four macro intervals and the 20 exploratory label-by-metric intervals are available together. The STTC BCE difference was +0.0105 (nominal 95% CI +0.0011 to +0.0198), indicating higher loss for gray on this label. These label-level intervals are unadjusted for multiple comparisons.  
可一併查閱四項宏平均區間與 20 項探索性類別指標區間。STTC 的 BCE 差值為 +0.0105（名目 95% 信賴區間 +0.0011 至 +0.0198），表示灰階組在此類別的損失較大。類別層級的區間未經多重比較校正。[All 24 estimates / 完整 24 列估計值](results/candidate_c/fold10_reported_4dp.csv)

## Provenance and reproducibility limitations / 來源追溯與可重現性限制

The recovered protocol matches the SHA-256 recorded by both arms. The historical image-cache manifest has its own expected digest. [Protocol and training records / 鎖定流程與訓練紀錄](docs/candidate_c_qc.md)  
所尋回的流程檔符合兩組訓練紀錄的 SHA-256。歷史訓練影像快取清單另有獨立的預期雜湊值。

Both Candidate C best-validation checkpoints were verified against recorded hashes.  
兩個 Candidate C 最佳 validation checkpoints 均已依記錄的雜湊值完成核對。

- Color / 彩色: `a89c381ef859afa2cfde00a4291566d609640d9035634d323c81b8c54e932359`
- Luminance gray / 亮度灰階: `ea690131c536f2890edb624f95ba61e99d356a5bab6f850d4ded50c69dcdce71`

The original training-cache manifest with expected SHA-256 `7e72a862fd5655c347c527dca6451a0f865cd82eac9e039c5cf3830b6a3a656a` was not recovered exactly.  
預期 SHA-256 為 `7e72a862fd5655c347c527dca6451a0f865cd82eac9e039c5cf3830b6a3a656a` 的原始 training-cache manifest 尚未被完全找回。

Evaluation completion and training-image provenance completion are separate statuses. Verified checkpoints and predictions do not prove that a rebuilt cache is identical to the historical cache.  
「評估完成」與「訓練影像來源追溯完成」是不同狀態。已驗證 checkpoints 與 predictions，並不能證明重建快取與歷史快取完全相同。

## Continuing branches / 持續研究分支

### N14: frozen-model XAI / 凍結模型 XAI

The frozen N11 Candidate C models passed fold-9 probability reproduction checks. The paired XAI pilot completed 15 quantitative and three illustrative pairs. Top-attribution masks outperformed matched random masks in all three CD pilot cases for each arm.  
凍結的 N11 Candidate C 模型已通過第 9 折機率重現檢查。XAI 先導分析完成 15 組量化配對及三組圖例配對。兩個模型各有三筆 CD 樣本在遮蔽高歸因區域後的 logit 降幅皆大於配對隨機遮罩。

[Read the pilot methods, diagram, controls and results / 閱讀先導分析方法、流程圖、對照與結果](docs/notebook14_xai.md)

Version 4 reproduced the pilot summaries to the displayed precision. The chart shows the five class-level masking and chroma effects, with three quantitative pairs per class.  
第 4 版於顯示精度下重現先導分析的彙總結果。圖中呈現五個類別的遮罩及色度介入效果，每類三組量化配對。

[![Notebook 14 aggregate bar charts / 第 14 號筆記本彙總長條圖](docs/figures/n14-fold9-pilot.svg)](docs/notebook14_xai.md#version-4-rerun--第-4-版重跑)

### Posterior-lead reconstruction / 後壁導程重建

The intended technical objective is not limited to posterior-MI classification. The broader target is estimation of virtual posterior waveforms V7–V9 from standard 12-lead ECG, with paired measured V7–V9 required for true reconstruction validation.  
預定技術目標不侷限於 posterior MI 分類，而是由標準 12 導程 ECG 估測虛擬後壁波形 V7–V9；真正的重建驗證必須使用成對的實測 V7–V9。

Synthetic or visually plausible posterior leads do not establish waveform fidelity. Posterior-MI detection is one clinically important downstream stress test, not the only purpose of reconstruction.  
合成或視覺上合理的後壁導程不能證明波形忠實度。Posterior MI 偵測是重要的下游臨床壓力測試之一，但不是重建的唯一目的。

The completed QC screen retained 38/38 reviewed records in the 21,387-ECG synthetic cache. The source plots and historical header-decoded native-signal path (physical amplitude qualified by N13H) are documented in the [Notebook 12 review / 第 12 號筆記本品管紀錄](docs/notebook12_qc.md).  
合成快取涵蓋 21,387 筆心電圖，38 筆須複核的記錄全數保留。上列品管紀錄說明原始導程的視覺複核及歷史標頭解碼流程（實體振幅受 N13H 校準限制）。

### Potassium branch / 血鉀分支

ECG–laboratory pairing feasibility comes before model development. Access, timing, specimen definition, cohort size and patient-separated evaluation must be established.  
在模型開發前，必須先確認 ECG 與實驗室血鉀的配對可行性，包括資料存取、時間間隔、檢體定義、cohort 大小與病人層級分離評估。

The intended outputs may include continuous potassium estimation, abnormal-potassium classification and uncertainty, but no potassium performance result is claimed in this repository yet.  
預定輸出可包含連續血鉀估測、異常血鉀分類與不確定性；但本儲存庫目前尚未宣稱任何血鉀模型效能結果。

## Public release boundaries / 公開發布界線

This repository will not publish restricted clinical datasets, credentialed PhysioNet data under access agreements, private institutional data, secrets, credentials or patient-identifiable data.  
本儲存庫不會發布受限制的臨床資料集、受存取協議約束的 PhysioNet credentialed data、私人機構資料、密鑰、登入憑證或可識別病人的資料。

Large public datasets should normally be obtained from their authoritative source rather than duplicated here.  
大型公開資料集原則上應由其權威來源取得，而不是在此重複上傳。

Compact manifests, schemas, checksums, configuration files, code and permitted derived outputs may be published after review.  
精簡 manifest、schema、checksum、設定檔、程式碼與允許公開的衍生輸出，可在審閱後發布。

## Research-use statement / 研究用途聲明

This is an ongoing academic research project, not a clinical diagnostic product.  
這是一項持續進行中的學術研究專案，不是臨床診斷產品。

Completed findings, exploratory work and planned extensions are distinguished throughout the documentation.  
文件中會明確區分已完成結果、探索性工作與未來規劃。

Project documentation has been prepared with AI assistance from author-supplied experiment records; original source artifacts remain authoritative for exact methods and results.  
專案文件部分內容由 AI 協助整理作者提供的實驗紀錄；精確方法與結果仍以原始來源 artifacts 為最高依據。
