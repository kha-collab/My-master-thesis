# 10. ECG and potassium / 心電圖與血鉀

[Chapter 9 / 第九章](09-posterior-lead-reconstruction.md) · [Technical contents / 技術目錄](README.md) · [Chapter 11 / 第十一章](11-validation-and-reproducibility.md)

## Physiology and clinical counterparts / 生理機轉與臨床對應

Extracellular potassium affects the potassium equilibrium potential and the excitability of cardiac cells. For example, the Nernst relation at approximately 37 °C gives $E_K\approx61.5\log_{10}([K^+]_\mathrm{out}/[K^+]_\mathrm{in})$ mV for a monovalent potassium ion. Holding intracellular potassium at an illustrative 140 mmol/L, changing extracellular concentration from 4 to 6 mmol/L shifts $E_K$ from about −95 to −84 mV. This calculation isolates the equilibrium potential of one ion. Whole-cell membrane potential, repolarization and conduction depend on multiple ions and channels. The ECG also depends on activation sequence, medications and comorbidities, so laboratory concentration remains the reference. [1–3]  
細胞外鉀會影響鉀的平衡電位與心肌細胞的興奮性。舉例而言，在約 37 °C 時，單價鉀離子的能斯特關係式為 $E_K\approx61.5\log_{10}([K^+]_\mathrm{out}/[K^+]_\mathrm{in})$ mV。若把教學用細胞內鉀濃度固定為 140 mmol/L，細胞外濃度從 4 增至 6 mmol/L，$E_K$ 約由 −95 變為 −84 mV。此算例單獨計算一種離子的平衡電位；整個細胞的膜電位、復極與傳導取決於多種離子及通道。心電圖也受活化順序、藥物與共病影響，因此實驗室濃度仍是參考量測。[1–3]

Peaked T waves or slowed conduction may appear with hyperkalemia. ECG changes vary with concentration, rate of change, underlying conduction and other conditions. A clinically concerning potassium result requires interpretation of specimen quality and the overall clinical setting. Hemolysis can spuriously elevate a measurement, and the relationship between ECG appearance and potassium is imperfect even in clinically important states. Standard ECG-based classification labels, including HYP, refer to a separate task. [2–4]  
高血鉀可能伴隨尖峰 T 波或傳導變慢。心電圖變化會受濃度、變化速率、原有傳導狀況及其他因素影響。臨床上需注意的血鉀結果，應結合檢體品質與整體情境判讀。溶血可造成檢驗值假性偏高，即使在臨床重要的狀態，心電圖表現與血鉀的關係也不完全一致。標準 ECG 分類的標籤（包括 HYP）屬於另一項任務。[2–4]

## Define the reference and the use case / 定義參考量測及用途

Select the endpoint before model development. Continuous potassium estimation uses measured mmol/L as the target. A high-potassium flag uses a protocol-defined concentration threshold and specimen definition. A request for a confirmatory lab test is a clinical workflow decision with its own costs, time requirements and false-negative tolerances. Define serum or plasma, specimen method, assay handling, timing, hemolysis policy and which laboratory results are available at the intended prediction time. [2–3,5]  
在模型開發前先選定終點。連續血鉀估測以實測 mmol/L 為目標；高血鉀標記使用流程預定的濃度界值及檢體定義。觸發確認性抽血是臨床流程決策，有其成本、時間需求及可容忍的偽陰性。應定義血清或血漿、採檢方法、檢驗處理、時間、溶血政策及預定推論時點可取得哪些檢驗結果。[2–3,5]

```mermaid
flowchart TD
    W["Timed ECG waveforms / 有時間的心電圖波形"] --> J["Same patient and episode / 同一病人及就醫事件"]
    L["Potassium specimen and collection time / 血鉀檢體與採血時間"] --> J
    J --> T["Window, quality and treatment checks / 時窗、品管及治療核對"]
    T --> R["Deterministic pair selection / 可重現的配對選擇"]
    R --> S["Patient-separated split and audit / 病人分離切分及稽核"]
```

*Figure 1. A research design for ECG–lab pairing. Freeze the inclusion logic before estimating performance. [2–3,5]*  
*圖 1。ECG 與實驗室配對的研究設計。估計效能前應先凍結納入邏輯。[2–3,5]*

Use the ECG acquisition time and the lab specimen collection time when reliable, and distinguish them from result posting and report-signing times. Document a directional window for the scientific question and a deterministic tie rule. Restrict plausible links to the same patient and relevant encounter or episode. Handle result corrections, repeat ECGs and multiple eligible labs explicitly. Review events between the paired measurements, such as dialysis or acute electrolyte treatment, because a biologically important change can occur over a short interval. Report timing distributions and run sensitivity analyses across windows specified in advance. [2–3,5]  
當時間欄位可靠時，應使用 ECG 擷取時間與檢體採集時間，並區分結果登錄時間及報告簽署時間。按研究問題記錄有方向性的配對時窗及固定的平手規則。只連結同一病人且屬相關就醫事件的資料；明確處理更正檢驗值、重複 ECG 及多筆合格檢驗。須複核兩項量測之間的透析或急性電解質治療等事件，因為短時間內也可能發生重要生理變化。報告時間差分布，並針對預先指定的時窗做敏感度分析。[2–3,5]

**Worked example / 算例.** An ECG acquired at 10:00 has candidate potassium specimens at 09:42 and 10:07. If a prespecified retrospective protocol uses the nearest sample within ±30 minutes and both specimens meet quality criteria, the seven-minute pair is selected. A protocol about information already available at 10:00 needs collection and result availability rules of its own. If a potassium-altering intervention occurred at 10:04, the 10:07 specimen should be handled according to the prespecified treatment rule. [2–3,5]  
假設 10:00 擷取 ECG，候選血鉀檢體分別於 09:42 與 10:07 採集。若預定的回溯流程採前後 30 分鐘內最近的樣本，且兩件檢體均符合品管，會選擇相差七分鐘的一組。若研究重點為 10:00 當下已經可用的資訊，需另訂採檢及檢驗結果可用性的規則。若 10:04 施行改變血鉀的處置，則依預設治療規則處理 10:07 的檢體。[2–3,5]

## Data sources and what they can support / 資料來源與可支持的用途

| Source / 來源 | Available fields / 可取得欄位 | Role / 用途 |
|---|---|---|
| PTB-XL v1.0.3 / PTB-XL 第 1.0.3 版 | Standard ECG signals and diagnostic/research metadata. / 標準心電圖訊號與診斷及研究中繼資料。 | Signal methods demonstrations. Paired laboratory potassium labels are unavailable in the release. / 訊號方法示範；此版本沒有配對的實驗室血鉀標籤。 |
| ECG-ViEW II | Numeric ECG parameters and selected electrolyte values, including potassium. / 數值型 ECG 參數及含血鉀在內的部分電解質數值。 | Candidate for parameter-based work. Its published data description provides no waveforms. / 可考慮用於參數式研究；依發表的資料說明，未提供波形。 |
| MIMIC-IV-ECG and MIMIC-IV clinical tables / MIMIC-IV-ECG 與 MIMIC-IV 臨床表 | ECG waveforms from the matched subset plus clinical labs from credentialed MIMIC-IV. / 配對子集的 ECG 波形與須經認證取得的 MIMIC-IV 臨床檢驗表。 | Candidate for a waveform–laboratory linkage study after authorized access, cohort verification and time validation. / 取得授權並核實群體與時間後，可考慮進行波形–檢驗連結研究。 |
| Swedish multicenter retrospective study / 瑞典多中心回溯研究 | von Bachmann et al. linked adult emergency ECGs and blood results within ±60 minutes and used patient-separated random and temporal test sets. / von Bachmann 等人將成人急診 ECG 與前後 60 分鐘內的檢驗結果連結，並用病人分離的隨機及時間測試集。 | Published methodological comparator with its own pairing and split decisions. / 作為已發表的方法比較；其配對與切分遵循該研究自身定義。 |

Table sources / 表格來源 [3–8].

## Modeling, controls and reporting / 建模、對照及報告

Begin with an interpretable baseline such as the training-set median or an approved clinical-covariate-only model. Compare with an ECG-only and, if the intended use supports it, an ECG plus covariate model on the same patients. Time ordering is part of leakage control: later laboratory values, documented treatment decisions and downstream diagnoses can inadvertently encode the outcome if included as predictors. Patient-wise separation should precede any data-dependent fit. An external or temporal test helps quantify transport to different clinical periods, devices or hospitals. [3,5,7–8]  
先使用可理解的基準，例如訓練集的中位數或獲准使用的僅臨床共變數模型。用相同病人與僅 ECG 模型比較，若符合預定用途，可再比較 ECG 加共變數模型。時間順序是避免資料洩漏的一部分：若把事後檢驗值、已記錄的治療決策或後續診斷納為預測因子，可能無意間將結果編入輸入。所有資料驅動擬合都應在依病人切分之後。外部或時間切分測試有助於評估轉移至不同臨床時期、設備或醫院時的表現。[3,5,7–8]

For continuous predictions report MAE, RMSE and error by concentration range, signed bias, interval coverage and interval width if probabilistic intervals are estimated. At a prespecified event threshold also report sensitivity, specificity, predictive values and calibration with patient-cluster uncertainty. Pay special attention to extreme potassium values, missing data, renal function, care setting and gap between ECG and collection time. The thesis currently treats this as exploratory future validation with synthetic demonstrations as setup work. Use and storage of credentialed data follow the approved environment, data-use terms and applicable institutional review. [2–3,5,7–9]  
對連續值應報告 MAE、RMSE、各濃度範圍的誤差及有方向的偏差。若估計機率式區間，另報告區間涵蓋率與寬度。針對預設事件閾值，還應報告敏感度、特異度、預測值與校準，並估計以病人為群集的不確定性。特別留意極端血鉀、缺失資料、腎功能、照護場域及 ECG 與採血的時間差。論文目前將此定位為待驗證的探索性分支，先以合成示範建立流程。憑證資料的使用及保存須遵守核准環境、資料使用條款與適用的機構審查。[2–3,5,7–9]

## References / 參考資料

1. OpenStax. Cardiac muscle ion currents and electrical activity. / 心肌離子電流及電活動。[Anatomy and Physiology 2e / 解剖生理學](https://openstax.org/books/anatomy-and-physiology-2e/pages/19-2-cardiac-muscle-and-electrical-activity)
2. Lindner et al. KDIGO conference summary on acute hyperkalemia. / KDIGO 急性高血鉀會議摘要。[DOI 10.1097/MEJ.0000000000000691](https://doi.org/10.1097/MEJ.0000000000000691)
3. von Bachmann et al. ECG electrolyte estimation in a timed-linkage cohort. / 時間連結群體中的 ECG 電解質估測。[DOI 10.1038/s41598-024-65223-w](https://doi.org/10.1038/s41598-024-65223-w)
4. Wagner et al. PTB-XL v1.0.3 labels and data. / PTB-XL 第 1.0.3 版標籤及資料。[DOI 10.13026/kfzx-aw45](https://doi.org/10.13026/kfzx-aw45)
5. Collins et al. TRIPOD+AI reporting guidance. / TRIPOD+AI 報告指引。[DOI 10.1136/bmj-2023-078378](https://doi.org/10.1136/bmj-2023-078378)
6. Kim et al. ECG-ViEW II, ECG-parameter database. / ECG-ViEW II 心電圖參數資料庫。[DOI 10.1371/journal.pone.0176222](https://doi.org/10.1371/journal.pone.0176222)
7. Gow et al. MIMIC-IV-ECG matched subset, and Johnson et al. MIMIC-IV v3.1. / MIMIC-IV-ECG 配對子集及 MIMIC-IV 3.1。[ECG subset DOI 10.13026/4nqg-sb35](https://doi.org/10.13026/4nqg-sb35) · [Clinical tables DOI 10.13026/kpb9-mt58](https://doi.org/10.13026/kpb9-mt58)
8. Van Calster et al. Calibration assessment. / 校準評估。[DOI 10.1186/s12916-019-1466-7](https://doi.org/10.1186/s12916-019-1466-7)
9. Thesis branch and public-data policy. / 論文分支及公開資料政策。[Research branches / 研究分支](../../../README.md) · [Data provenance / 資料來源追溯](../../data_provenance.md)
