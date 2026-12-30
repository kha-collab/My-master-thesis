# ECG thesis literature and clinical knowledge / 心電圖論文文獻與臨床知識

[Illustrated ECG knowledge section / 心電圖圖解知識專區](../README.md) · [Thesis overview / 論文總覽](../../../README.md)

**Evidence review dated 30 December 2026 (Taipei) / 證據查核日期：2026 年 12 月 30 日（台北）**

This collection supports the KMU thesis on waveform, spatial and color-coded representations for multi-label ECG classification. It records 50 selected sources, with 46 verified DOI records. The [earlier 50-study reading guide / 既有五十篇文獻閱讀指引](../technicians/12-literature-reading-guide.md) remains the starting screen. The curated set also draws on the original sources it cites and adds close or methodologically necessary references. IDs are local citation keys. Use the official bibliographic record when inserting references in the manuscript.

本專區支援高醫多標籤心電圖波形、空間及著色表示法論文。共納入 50 筆選讀來源，46 筆有已核對的 DOI。以既有五十篇閱讀指引為初篩，再查其一手來源，並補納入與研究問題接近或方法必要的文獻。各編號為本專區索引，論文正式引用請使用正式書目。

| Document / 文件 | Contents / 內容 |
|---|---|
| [Bilingual annotated bibliography / 雙語註解書目](annotated-bibliography.md) | Cohorts, input representations, targets, evaluation, results, limits and intended use. / 群體、輸入、目標、評估、結果、限制及用途。 |
| [DOI-verified register / DOI 查核登錄](citation-register.md) | Versioned identifiers, official links and depth of verification. / 版本識別碼、正式連結與查核層級。 |
| [Literature comparison tables / 文獻比較表](comparison-tables.md) | Compare study design and claims across representations and validation tasks. / 比較表示法和各驗證任務的研究設計及可支持主張。 |
| [N16 research-gap matrix / N16 研究缺口矩陣](n16-research-gaps.md) | Seven questions, exact prior precedents, what N16 tested, and evidence still needed. / 七項問題、既有研究先例、N16 已測項目及待補證據。 |
| [Clinical knowledge foundation / 臨床知識基礎](clinical-foundation.md) | P–QRS–ST–T interpretation, delineation, posterior measurements and potassium pairing. / P–QRS–ST–T 判讀、分段、後壁量測及血鉀配對。 |
| [Scientific terminology glossary / 科學術語表](glossary.md) | English and Traditional Chinese terms for the manuscript and clinical review. / 供論文及臨床審閱使用的英繁術語。 |
| [Manuscript citation locations / 論文建議引用位置](manuscript-citation-map.md) | Section-level placement, source keys and suggested wording. / 章節位置、來源編號及建議寫法。 |
| [Handoff for QC GPT / 交接品質審閱](qc-handoff.md) | Claim-level source gaps and review assignments. / 逐項主張的來源缺口及審閱分工。 |

## Research collections / 文獻主題分類

| Research area / 研究主題 | Evidence focus / 證據重點 | Start with / 優先閱讀 |
|---|---|---|
| 1. PTB-XL and PTB-XL+ benchmarks / PTB-XL 與 PTB-XL+ 基準資料集 | dataset-descriptor and versioned release citations / 資料論文及指定版本引用 | [A01](annotated-bibliography.md#a01) · [A03](annotated-bibliography.md#a03) · [A04](annotated-bibliography.md#a04) |
| 2. Deep learning for multi-label ECG classification / 深度學習多標籤心電圖分類 | benchmark target construction, waveform/image classifiers and external testing / 基準標籤建構、波形與影像模型及外部測試 | [B01](annotated-bibliography.md#b01) · [B03](annotated-bibliography.md#b03) · [B04](annotated-bibliography.md#b04) |
| 3. Waveform and image-based representations / 波形與影像式表示 | layout, signal recovery, rendering and resolution / 版型、訊號還原、轉繪與解析度 | [C01](annotated-bibliography.md#c01) · [C03](annotated-bibliography.md#c03) · [C04](annotated-bibliography.md#c04) |
| 4. Color encoding and pseudocoloring / 色彩編碼與偽彩色 | patient-variable encoding, lead-identity RGB and physiological color precedents / 病人變數編碼、導程識別 RGB 與生理著色先例 | [D01](annotated-bibliography.md#d01) · [D02](annotated-bibliography.md#d02) · [D05](annotated-bibliography.md#d05) · [D07](annotated-bibliography.md#d07) |
| 5. Demographic information and multimodal fusion / 人口學資訊與多模態融合 | numerical branches, engineered information and informative missingness / 數值分支、工程特徵資訊與具資訊性的缺失 | [E01](annotated-bibliography.md#e01) · [D01](annotated-bibliography.md#d01) · [E03](annotated-bibliography.md#e03) |
| 6. Physiological delineation and ECGDeli / 生理分段及 ECGDeli | fiducial accuracy, ECG technology and clinical interpretation / 特徵點準確度、心電圖技術與臨床判讀 | [F01](annotated-bibliography.md#f01) · [F02](annotated-bibliography.md#f02) · [F04](annotated-bibliography.md#f04) |
| 7. Grad-CAM and attribution faithfulness / Grad-CAM 與歸因忠實度 | localization, model dependence and perturbation controls / 定位、模型依賴及擾動對照 | [G01](annotated-bibliography.md#g01) · [G02](annotated-bibliography.md#g02) · [G04](annotated-bibliography.md#g04) |
| 8. Posterior MI and genuine V7–V9 / 後壁心肌梗塞與實測 V7–V9 | clinical evidence, lead inventory and waveform agreement design / 臨床證據、導程清單及波形一致性設計 | [H01](annotated-bibliography.md#h01) · [H02](annotated-bibliography.md#h02) · [H03](annotated-bibliography.md#h03) |
| 9. External validation and distribution shift / 外部驗證與資料分布偏移 | source-only transfer, ECG-device variation and label crosswalks / 僅用來源資料的移轉、設備差異及標籤對照 | [I01](annotated-bibliography.md#i01) · [I02](annotated-bibliography.md#i02) · [I03](annotated-bibliography.md#i03) |
| 10. Demographic sensitivity and fairness / 人口學敏感度與公平性 | subgroup error, threshold behavior and matching diagnostics / 子群錯誤、閾值表現及配對診斷 | [J01](annotated-bibliography.md#j01) · [J02](annotated-bibliography.md#j02) · [J03](annotated-bibliography.md#j03) |
| 11. ECG-based serum potassium prediction / 以 ECG 預測血清鉀 | clinical manifestations, blood-test reference and temporal pairing / 臨床表現、檢驗參考與時間配對 | [K01](annotated-bibliography.md#k01) · [K02](annotated-bibliography.md#k02) · [K03](annotated-bibliography.md#k03) · [K05](annotated-bibliography.md#k05) |
| 12. Research ethics and reproducible medical AI / 研究倫理與可重現醫療人工智慧 | reporting, quality and bias, ethics and calibration / 報告、品質與偏倚、倫理及校準 | [L01](annotated-bibliography.md#l01) · [L02](annotated-bibliography.md#l02) · [L03](annotated-bibliography.md#l03) · [L04](annotated-bibliography.md#l04) |

## Source review and scope / 來源審閱與範圍

1. Read the [existing bibliography](../technicians/12-literature-reading-guide.md), its supporting screening table, the [thesis comparisons](../../thesis_comparisons.md), [clinical validation plan](../../clinical_validation_plan.md), and [N13](../../notebook13_validation.md), [N14](../../notebook14_xai.md), [N15](../../notebook15_evidence.md), [N16](../../notebook16_physiological_coloring.md) and [N16S](../../notebook16_supplementary_post_qc_audit.md) at the reviewed [repository revision](https://github.com/kha-collab/My-master-thesis/tree/93e6d9a3d3eb74762fa9eb90cead1ac2bc8e6f63). Consulted the synthesis and XAI handoffs to match current roles and evidence stages.  
   查閱既有書目及其篩選表、論文比較、臨床驗證規劃與 N13–N16、N16S；並參考整合及 XAI 交接，對齊分工與證據階段。
2. Verify close studies first using indexed literature, publisher records, PubMed/PMC, PhysioNet and arXiv. Follow relevant citations backward from the color review and QT preprint. Read the author-supplied full text for the 2024 PTB-XL color study and 2021 waveform benchmark. The [citation register](citation-register.md) records the verification depth.  
   先透過索引文獻、出版社、PubMed／PMC、PhysioNet 及 arXiv 查最近似研究，再由著色回顧及 QT 預印本追查一手引用。2024 年著色研究及 2021 年波形基準使用作者提供的全文查核，深度見引用登錄。
3. Use a focused, date-stamped search to identify precedents and gaps relevant to N16. The [search trail](n16-research-gaps.md#search-trail--檢索紀錄) documents the questions and query families. The coverage supports bounded statements about the sources reviewed. A systematic review or priority claim would require a separately documented search protocol and screening process.  
   以載明日期的聚焦檢索確認與 N16 有關的先例及缺口，並記錄問題與檢索字組。結論適用於本次查核範圍；若欲作系統性回顧或宣稱優先權，需另有檢索及篩選流程。

Reference anchors / 代表來源 · [A01](annotated-bibliography.md#a01) · [D01](annotated-bibliography.md#d01) · [D02](annotated-bibliography.md#d02) · [F01](annotated-bibliography.md#f01) · [L01](annotated-bibliography.md#l01)
