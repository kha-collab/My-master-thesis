# The ECG and medical AI textbook / 心電圖與醫療人工智慧教科書

This book builds from what a heart and an ECG do to how an ECG classifier learns and how a study can be audited. English paragraphs are followed by Traditional Chinese. Start at any of the four levels and use the worked examples to connect them.  
本教材從心臟與心電圖的原理出發，逐步說明 ECG 分類器如何學習，以及如何稽核一項研究。每段英文接繁體中文。可從四個程度擇一開始，再以計算範例連接其他程度。

[Thesis overview / 論文總覽](../../../README.md) · [Short reading tracks / 原有入門路線](../README.md) · [Research literature / 研究文獻](../literature/README.md)

## Read the first four chapters / 先讀首批四章

| Volume / 冊次 | Chapter / 章節 | What you can do afterward / 讀後可掌握 |
|---|---|---|
| I / 第一冊 | [From heart structure and ion flow to the ECG / 從心臟構造與離子流到心電圖](01_anatomy_physiology/01-heart-cells-and-ecg.md) | Trace blood flow and conduction. Connect the membrane voltage to P–QRS–ST–T. / 追蹤血流及傳導，連結膜電位與 P–QRS–ST–T。 |
| V / 第五冊 | [Sampling, filtering and voltage calibration / 取樣、濾波與電壓校準](05_signal_processing/01-sampling-filters-calibration.md) | Convert ADC counts, explain aliasing and filtering, and interpret the sampled fivefold discrepancy. / 換算 ADC 計數、理解混疊及濾波，並解讀抽樣的五倍差異。 |
| VIII / 第八冊 | [How convolutional networks read an ECG / 卷積網路如何讀取心電圖](08_deep_learning_architectures/01-convolutional-networks-for-ecg.md) | Hand-calculate a convolution, compare parameter counts and identify the architectures actually evaluated. / 手算卷積、比較參數個數，辨識實際評估的架構。 |
| XI / 第十一冊 | [File fingerprints and reproducibility / 檔案指紋與可重現性](11_reproducibility_security/01-fingerprints-and-reproducibility.md) | Verify a teaching checksum and interpret which kinds of evidence the thesis recovered. / 驗證教學用摘要並解讀論文復原的是哪種證據。 |

## Choose a pathway / 選擇學習路線

| Starting point / 起點 | Reading order / 建議順序 |
|---|---|
| High-school student or new to ECGs / 高中生或 ECG 初學者 | Read the foundation portion of I.1, then the figures and hand calculations in V.1 and VIII.1. Finish with the multiple-choice items. / 先讀 I.1 基礎段，再看 V.1、VIII.1 的圖及手算，最後作選擇題。 |
| Medical, nursing or clinical reader / 醫學、護理及臨床讀者 | Work through I.1 clinical context, V.1 voltage units and XI.1 evidence scopes. Continue to the [clinical foundation and references](../literature/clinical-foundation.md). / 讀 I.1 臨床脈絡、V.1 電壓單位及 XI.1 證據範圍，再查臨床知識基礎及來源。 |
| Science, software or biomedical engineering student / 理工、軟體或生醫工程學生 | Read V.1 and VIII.1 equations, run the companion examples, then trace the artifacts in XI.1. / 讀 V.1、VIII.1 方程式，執行範例，再於 XI.1 追蹤產物。 |
| Postgraduate or reviewer / 研究生或審閱者 | Start at the evidence scope in each chapter and compare the claims with the notebook map and latest Micro-QC. / 自各章證據範圍開始，對照筆記本索引及最新微型品管。 |

## Curriculum and support / 課程與配套

- [Thirteen-volume table of contents, priorities and review tracker / 十三冊目錄、優先次序與審閱進度](curriculum.md)
- [Notebook 1–16 map / 第 1–16 號筆記本對照](notebook-map.md)
- [Alphabetical bilingual glossary / 按英文字母排的雙語術語](glossary/README.md)
- [Practice set with solutions / 練習題與解答](exercises/first-batch-practice.md) and [runnable Python examples / 可執行 Python 範例](examples/README.md)
- [Illustrations and sources / 圖例與來源](figures/README.md) and [verified reference register / 已查核來源登錄](references.md)
- [QC first handoff / 首批品管交接](qc-first-handoff.md)

Read the [latest Micro-QC / 最新微型品管](../../micro_qc_20261231.md) alongside research examples. It documents what each check established, the physical voltage boundaries and the current Georgia inference HOLD. The textbook labels fabricated data, links identified public figures, and reports project results with their evaluation scope.  
閱讀研究例子時請對照最新微型品管；其中交代各項核對所建立的證據、實體電壓界線及 Georgia 推論仍暫緩。本教材標示虛構數據、連結已辨識的公開圖，並註明專案結果的評估範圍。
