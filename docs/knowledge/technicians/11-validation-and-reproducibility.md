# 11. Validation and reproducibility / 驗證與可重現性

[Chapter 10 / 第十章](10-ecg-and-potassium.md) · [Technical contents / 技術目錄](README.md) · [Chapter 12 / 第十二章](12-literature-reading-guide.md)

## Match each claim to its own reference / 每一項主張都要有相應的參考證據

| Claim / 主張 | Evidence and unit / 證據及單位 |
|---|---|
| Artifact identity / 產物身分 | Confirm file size, version and content digest for each artifact. / 核對每件產物的檔案大小、版本及內容雜湊值。 |
| Signal-processing implementation / 訊號處理實作 | Compare physical mV, timestamps, filtering response, morphology and QC decisions on matched waveform segments. / 於配對波形片段比較物理 mV、時間戳、濾波響應、形態與品管判定。 |
| Internal classification / 內部分類 | Evaluate the locked model against frozen targets on patient-disjoint internal data. / 於病人獨立的內部資料上，將鎖定模型與凍結目標比較。 |
| External validation / 外部驗證 | Evaluate a frozen pipeline on independently acquired patients with defined compatible targets and units. / 以獨立收集的病人資料測試凍結流程，並明定可對應的目標與單位。 |
| Reconstructed-signal fidelity / 波形重建忠實度 | Compare synchronized measured and estimated waveforms using paired time, amplitude and morphology metrics. / 用成對的時序、振幅及形態指標，比較同步的實測與估計波形。 |
| Diagnostic or workflow benefit / 診斷或流程效益 | Use adjudicated clinical outcomes and a workflow study appropriate to the intended decision, including errors and harms. / 依預定決策設計流程研究，採經審定的臨床結果，並納入錯誤與傷害。 |
| Explanation evidence / 解釋證據 | Combine model-based perturbation and stability tests with separately defined clinical morphology review. / 結合以模型為基礎的擾動與穩定性測試，以及另行定義的臨床波形複核。 |

Table sources / 表格來源 [1–6].

## A defensible external validation workflow / 可稽核的外部驗證流程

```mermaid
flowchart TD
    P["Specify intended task / 界定預定任務"] --> D["Audit source and labels / 審核來源及標籤"]
    D --> A{"Compatible positives and negatives? / 可定義相容的陽性與陰性？"}
    A -->|"Unresolved / 待解決"| F["Feasibility evidence / 可行性證據"]
    A -->|"Defined / 已定義"| W["Freeze waveform and scoring contract / 凍結波形與計分規格"]
    W --> V["Run on independent patients / 評估獨立病人"]
    V --> R["Report discrimination, loss, coverage / 報告判別、損失及涵蓋率"]
```

*Figure 1. The external question determines eligibility, reference labels and evaluation. [1,3–4]*  
*圖 1。外部驗證所欲回答的問題決定納入資格、參考標籤及評估方法。[1,3–4]*

Record device, lead name/order, sample rate, physical units, duration, repeat-record linkage and exclusions before scoring. The diagnosis crosswalk must specify how original labels and combinations produce each target. A positive, a confirmed negative and an unknown label have distinct meanings. If test input includes missing or unavailable leads, define when the model abstains and retain those cases in coverage reporting. A change in site prevalence, waveform settings or coding can affect discrimination and calibration differently. [1–3]  
計分前先記錄設備、導程名稱與順序、取樣率、物理單位、時間長度、重複紀錄連結及排除條件。診斷對照表應說明原始標籤及其組合如何形成各個目標。陽性、確定陰性及狀態未知有不同意義。若測試輸入缺少或無法取得導程，應定義模型何時拒絕輸出，並把這些個案納入涵蓋率統計。場域陽性比例、波形設定或編碼制度的變化，對判別度與校準的影響可能不同。[1–3]

A source-only analysis freezes preprocessing, weights, probability calibration and thresholds before inspecting outcomes in the external cohort. If the goal is local adaptation, create target development and clean target test partitions at patient level, record what changed, and label the result as adapted. Recalibration may improve probabilities even when ranking stays similar. Independently assess high-stakes decisions with reference adjudication and clinically relevant operating points. [1–4]  
僅來源資料的移轉分析需在檢視外部結果前，凍結前處理、權重、機率校準與閾值。若研究目標是場域適配，應依病人分成目標開發集與獨立目標測試集，記錄變更並標明該結果經適配。重新校準可在排序相近時改善機率。攸關臨床決策的用途，應另以參考判定及臨床相關操作點獨立評估。[1–4]

In Notebook 13, the Georgia branch recorded feasibility work. The archived documentation reports 10,344 recordings and a provisional diagnosis crosswalk, with confirmed-negative definitions unresolved. The public source is part of the PhysioNet 2020 Challenge. The project's external performance estimates remain pending. Another study's Ningbo or Georgia crosswalk provides methodological context and requires separate compatibility assessment for this project. [4,7–8]  
第 13 號筆記本記錄 Georgia 分支的可行性工作。封存文件記載 10,344 筆記錄及暫定診斷對照表，確定陰性的定義仍待釐清。公開來源為 PhysioNet 2020 挑戰賽的一部分。目前本專案仍待完成外部效能估計。其他研究的寧波或 Georgia 對照可提供方法背景，但本專案仍須獨立核對相容性。[4,7–8]

## Reproducibility ladder / 可重現性的層次

| Level / 層次 | Minimum evidence / 最低證據 |
|---|---|
| Aggregate regeneration / 彙總重建 | Versioned reported results and plotting code. Verify units, sign, precision and matching row labels. / 有版本的已報告結果與繪圖程式；核對單位、差值方向、精度及列標籤。 |
| Saved-score recomputation / 封存分數重算 | Original prediction bytes, frozen targets, row joins, versions, metric definitions and resampling configuration. / 原始預測檔、凍結標籤、資料列連接、版本、指標定義及重抽樣設定。 |
| Forward-pass parity / 前向推論一致性 | Checkpoints, precisely identified waveform and renderer/cache inputs, environment, preprocessing and numerical tolerance for logits or probabilities. / 模型檢查點、可識別版本的波形及渲染或快取輸入、執行環境、前處理及 logit 或機率的數值容許誤差。 |
| Training reproduction / 訓練重現 | Source provenance plus starting weights, data order, exact training/cache specification, optimizer, schedule, seeds, early stopping, logs and hardware/runtime context. / 來源追溯、初始權重、資料順序、確切訓練與快取規格、最佳化器、學習率排程、種子、提前停止、日誌及硬體與執行環境。 |

Table sources / 表格來源 [5–6,9].

For an auditable computing run, retain the exact source version, code commit, input sizes and SHA-256 digests, dependency versions, output schema and key statistics. Separate historical exported bytes from any regenerated artifacts, and record their relationship in manifests. Validate key-to-waveform joins and candidate outputs before declaring parity. Document deliberate tolerances and compare the largest error, a high quantile and per-target failures. [5–6,9]  
若要讓運算可稽核，應保留精確來源版本、程式提交、輸入大小和 SHA-256 雜湊、相依套件版本、輸出規格及關鍵統計量。歷史匯出檔與任何重建產物應分別識別，並在清單中記載兩者關係。判定重現一致前需核對識別鍵到波形的連接及待驗輸出。記錄有意制定的容許誤差，比較最大誤差、高百分位誤差及各目標失敗情況。[5–6,9]

**Worked uncertainty check / 不確定性檢核算例.** If a score-recomputation script reproduces all published metrics, it confirms archived scoring under the tested definitions. To extend the claim to forward-pass parity, fetch the identified input and checkpoint, run the exact evaluation path and compare per-record scores. To extend it to clinical usefulness, collect a separate clinical reference and assess the model in the intended workflow. [1,5–6,9]  
若重算程式重現全部公開指標，表示在已測試的定義下，封存分數的計算獲得確認。若要進一步聲稱前向推論一致，就須取得可識別版本的輸入與模型檢查點，跑完確切評估流程並逐筆比較分數。若要證明臨床效益，則須取得獨立的臨床參考證據，並在預定使用流程中評估模型。[1,5–6,9]

### Hands-on exercise with the public CPU example / 使用公開 CPU 範例練習

From the repository root, use Python 3.12 with the pinned CPU dependencies. The demo represents 10 invented subjects and 40 requested paired draws. In the terminal output, locate the four metrics, the six rows per metric (five labels and macro), the signed gray-minus-color difference, and the valid-draw count. Explain aloud why repeating a patient repeats all their recordings in both arms. [4–5,11]  
在儲存庫根目錄使用 Python 3.12 與固定版本的 CPU 套件。此範例含 10 位虛構受試者，要求進行 40 次成對重抽樣。從終端輸出找出四項指標、每項六列（五個標籤及一列宏平均）、有方向的灰階減彩色差值與有效抽樣次數。試著說明為什麼病人被重複抽中時，兩組都會重複納入該病人的全部紀錄。[4–5,11]

```bash
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements-qc.txt
.venv/bin/python -m unittest discover -s tests -v
.venv/bin/python -m src.candidate_c.evaluate demo
```

For a final check, identify the source field indicating fabricated input. Compare the demo's scoring structure with the published historical table. The archived test predictions, clinical waveforms and model checkpoints are unnecessary for this teaching exercise. [5,11]  
最後，找出標示虛構輸入的來源欄，並比較範例的計分結構與已公布的歷史表格。此教學練習可直接以公開範例完成。[5,11]

## Public documentation and clinical data governance / 公開文件與臨床資料治理

The repository policy permits reviewed code, configurations, public-source links and permitted aggregate outputs. Source-level patient data or restricted inputs are handled within their approved data environment. Use data-use terms, institutional review and permitted sharing scope before moving data, logs or model outputs outside that environment. This handbook's new trace illustrations are synthetic. Existing project plots are linked at their public GitHub sources. [1,5,10]  
儲存庫政策允許公開已審閱的程式碼、組態、公開來源連結及可分享的彙總結果。逐筆病人資料或受限輸入應留在核准環境內處理。將資料、日誌或模型輸出移出前，須核對資料使用條款、機構審查及允許分享的範圍。本教材新增的波形圖為合成示意，既有專案圖則連結至其公開 GitHub 來源。[1,5,10]

## References / 參考資料

1. Collins et al. TRIPOD+AI clinical prediction model reporting. / 臨床預測模型研究報告指引。[DOI 10.1136/bmj-2023-078378](https://doi.org/10.1136/bmj-2023-078378)
2. Van Calster et al. Calibration and transport context. / 機率校準及移轉情境。[DOI 10.1186/s12916-019-1466-7](https://doi.org/10.1186/s12916-019-1466-7)
3. Vasey et al. DECIDE-AI early-stage clinical evaluation. / DECIDE-AI 早期臨床評估指引。[DOI 10.1038/s41591-022-01772-9](https://doi.org/10.1038/s41591-022-01772-9)
4. Notebook 15. Georgia feasibility and verification boundaries. / Georgia 可行性與驗證界線。[Evidence synthesis / 證據整合](../../notebook15_evidence.md)
5. Project reproduction and release policy. / 專案重現指南與公開政策。[Reproduction / 重現](../../reproduction.md) · [Data provenance / 資料來源](../../data_provenance.md)
6. Peng. Reproducible research in computational science. / 計算科學的可重現研究。[DOI 10.1126/science.1213847](https://doi.org/10.1126/science.1213847)
7. PhysioNet Challenge 2020 v1.0.2, including Georgia. / PhysioNet 2020 挑戰賽第 1.0.2 版，包含 Georgia。[DOI 10.13026/dvyd-kd57](https://doi.org/10.13026/dvyd-kd57)
8. Tassaddiq et al. ECG classification with an external validation cohort. / 心電圖分類的外部驗證群體研究。[DOI 10.3390/diagnostics16172781](https://doi.org/10.3390/diagnostics16172781)
9. Notebook 14 inference parity and Notebook 12 preprocessing-path descriptions. / 第 14 號筆記本的推論一致性及第 12 號筆記本的不同訊號流程。[Notebook 14 / 第 14 號筆記本](../../notebook14_xai.md) · [Notebook 12 / 第 12 號筆記本](../../notebook12_qc.md)
10. FDA and IMDRF. Good machine learning practice for medical device development. / 醫療器材開發之優良機器學習作業原則。[Guidance / 指引](https://www.fda.gov/medical-devices/super-intelligence-enabled-medical-devices/good-machine-learning-practice-medical-device-development-guiding-principles)
11. Project public CPU exercise and dependencies. / 專案公開 CPU 練習與相依套件。[Candidate C QC / Candidate C 品管](../../candidate_c_qc.md) · [Pinned requirements / 固定版本套件](../../../requirements-qc.txt)
