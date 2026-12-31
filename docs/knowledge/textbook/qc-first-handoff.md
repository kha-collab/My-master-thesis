# First textbook handoff for QC GPT / 提供 QC GPT 的首批教材交接

**31 December 2026 (Taipei) / 2026 年 12 月 31 日（台北）**

[Textbook index / 教材索引](README.md) · [Curriculum and review tracker / 課程及審閱進度](curriculum.md) · [Notebook map / 筆記本對照](notebook-map.md) · [Source register / 來源登錄](references.md)

## Existing knowledge-section audit / 現有知識專區稽核

The reviewed repository revision has six general-reader chapters, 13 technical chapters and the curated literature collection. The 19 chapters give good entry points by audience. Their length and lesson structure leave room for guided derivations, bilingual worked examples and staged practice. Keep the concise tracks as entry points and link them to the new textbook.  
已查核版本有六篇一般讀者章、十三篇技術章及選讀文獻專區，十九篇知識章已具不同讀者的入門用途。篇幅及章節安排仍可補逐步推導、雙語計算及分級練習。簡明路線保留為入門，並連到新教材。 [Reviewed repository revision / 已審閱版本](https://github.com/kha-collab/My-master-thesis/tree/aa8cf980076b7479c66dd45e68adaf686c2cb293/docs/knowledge)

| Reviewed area / 審閱領域 | What exists / 既有內容 | Gap addressed or scheduled / 已補或規劃缺口 |
|---|---|---|
| Heart and clinical fundamentals / 心臟及臨床基礎 | The general primer, lead and interpretation chapters, and clinical literature foundation already define the waves and common label meanings. / 一般導讀、導程與判讀章、臨床文獻已定義波形及常見標籤。 | I.1 connects chamber flow, cellular ion currents, activation and contraction to P–QRS–ST–T. Coronary territories and disease cases are later chapters. / I.1 串連血流、細胞離子、活化及收縮至 P–QRS–ST–T；冠狀供血及疾病案例在續章。 |
| Medical physics and signal processing / 醫學物理及訊號處理 | Acquisition, filter specifications and examples exist in the technical track. / 技術路線已有擷取與濾波規格及範例。 | V.1 adds step-by-step counts-to-volts and aliasing calculations, two teaching charts, and a scope-aware explanation of N13H. Fuller amplifier circuit and lead vectors are scheduled in Volume II. / V.1 增加逐步計數換算、混疊計算、兩張圖及 N13H 的範圍解讀；放大器電路及導程向量列於第二冊。 |
| Models and architectures / 模型與架構 | Model descriptions and study comparisons existed, including N06, N08 and N11. / 既有模型導讀及 N06、N08、N11 比較。 | VIII.1 starts at hand convolution, derives shape, receptive field, counts and BCE, then distinguishes architecture history from recorded runs. Individual architecture chapters follow. / VIII.1 由手算入門，推導形狀、感受野、參數量及 BCE，再區分架構演進與已記錄執行；後續分架構深化。 |
| Statistics and explanation / 統計及解釋 | Technical metric and XAI introduction pages are available. / 已有技術指標及 XAI 入門頁。 | Next priority is worked paired cluster resampling, operating thresholds, calibration and Grad-CAM with careful N14 pilot limits. / 下一批優先成對群集重抽樣、操作閾值、校準及 Grad-CAM，並保留 N14 先導界線。 |
| Reproducibility and integrity / 重現與完整性 | Project reproduction rules, QC notes and data governance are spread across research pages. / 重現規則、品管及治理散見研究文件。 | XI.1 introduces checks and errors with a runnable digest example plus N13H and Micro-QC case boundaries. / XI.1 用可執行摘要範例介紹核對與誤差，並對照 N13H 及微型品管範圍。 |
| Literacy and navigation / 讀者分級及導覽 | The original tracks target different audiences. / 原有路線對應不同讀者。 | All four chapters pair English and Traditional Chinese, use the same 15 sections, and identify four levels. Learning paths, glossary, exercises, notebook map and source register are linked from the textbook index. / 四章均以英繁緊鄰呈現，採同樣 15 段與四級標記；首頁連到學習路線、術語、練習、筆記本索引及來源。 |

## First batch and release scope / 首批及發布範圍

Four complete chapters cover physiology, signal processing and calibration, CNN architectures, and integrity and reproducibility. The [curriculum](curriculum.md) lists thirteen volumes and 43 lessons, the priority of each and the estimated editorial and reviewer hours. The [practice set](exercises/first-batch-practice.md), [runnable teaching script](examples/learning_lab.py) and [figure notes](figures/README.md) accompany this release. The [release history](https://github.com/kha-collab/My-master-thesis/commits/main/docs/knowledge/textbook) records the documentation commit.  
四篇完整章涵蓋生理、訊號處理與校準、CNN 架構以及完整性與重現性。課程頁列十三冊四十三章、各優先次序及編寫與複核時間。練習、可執行範例及圖源說明隨首批提供，文件提交見發布紀錄。

Author verification covered the worked outputs, two original synthetic plots, 15 sections per chapter and internal references. The source register labels each of 24 source entries, including 15 DOI records. Reviewed project evidence includes the December 31 Micro-QC, voltage dependency matrix, N13H gate register, public N14–N16 documentation and the N16S synthesis boundary. The illustrations include the previously released Candidate C training comparison with provenance.  
編寫端核對計算輸出、兩張原創合成圖、各章 15 段及內部連結。來源登錄逐項標記 24 個來源，其中 15 筆有 DOI。專案證據核對包括 12 月 31 日微型品管、電壓相依矩陣、N13H 放行登錄、N14–N16 公開文件及 N16S 整合界線。圖例包含有來源記錄的既有公開 Candidate C 訓練配對圖。

## Claim boundaries and requested review / 主張界線與審閱項目

| Reviewer focus / 審閱面向 | Boundary for the educator / 教材表述界線 |
|---|---|
| Physical calibration and reproduction / 實體校準與重現 | Fivefold is the sampled N13H comparison with 40 records. The 16-record exact N03 match supports the tested pathway. Full historical array/cache identity and physical scale remain qualified. / 五倍係 N13H 40 筆抽樣的幅度比較。16 筆 N03 結果支持受檢路徑。完整歷史陣列／快取身分與實體尺度仍需限定。 |
| Measured versus synthesized posterior leads / 實測與合成後壁導程 | Teach linear synthesis and numerical agreement. Direct paired posterior recordings are needed for physical waveform validation. / 教學涵蓋線性合成與數值一致性；實體波形驗證需有成對實測後壁導程。 |
| N06/N08 and N11 / 主比較與 Candidate C | Hold the system/pathway boundaries. Original N11 training-cache identity remains unresolved, and equivalence is not established by intervals including zero. / 維持系統及路徑比較界線。N11 原訓練快取身分仍未查實，區間含零無法證明等效。 |
| N14, N16, and N16S / 可解釋性、著色與補充稽核 | N14 is a selected pilot pending clinical adjudication. N16 reports fold-9 development-validation. N16S supports supplementary engineering observations including sampled numerical recovery. / N14 屬選例先導，待臨床審定；N16 為第 9 折開發驗證；N16S 支持補充工程觀察與抽樣數值復原。 |
| Demographics and Georgia / 人口學及 Georgia | Historical demographic matching is exploratory with an unrecovered ordered ledger. Georgia inference and clinical recruitment retain their documented gates. / 歷史人口學配對屬探索性，原有序清單未取得；Georgia 推論及臨床招募依既記錄之放行條件。 |

The chapters are published for educational reading. Technical and clinical review of their explanations is pending, as recorded in the tracker. Per-notebook findings for N01 and N04 were documented only at grouped scope in the reviewed public inventory. The next editorial batch prioritizes paired statistics and explainability, with engineering and disease-specific chapters tracked separately.  
各章已供教學閱讀。說明的技術及臨床複核仍待安排，見進度表。已審公開總覽中，N01 與 N04 僅能確認群組範圍。下批編寫優先成對統計及解釋性；工程與疾病章分別追蹤。

[Latest Micro-QC / 最新微型品管](../../micro_qc_20261231.md) · [Voltage provenance and Georgia gates / 電壓來源及放行條件](../../calibration_provenance_qc.md) · [Existing research literature / 既有研究文獻](../literature/README.md)
