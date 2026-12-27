# 4. Teaching computers to read ECGs / 教電腦讀心電圖

[Chapter 3 / 第三章](03-report-and-research-labels.md) · [General population / 一般讀者](README.md) · [Chapter 5 / 第五章](05-reading-the-thesis-results.md) · [Technical chapter / 技術章節](../technicians/05-models-and-representations.md)

## From examples to scores / 從範例到分數

A research ECG is a table of measurements over time. People who reviewed the recording assigned annotations. In supervised learning, the computer repeatedly sees training ECGs and their annotations. The model learns to give scores for each of the five groups. A separate validation set is used during development, and a held-out test set estimates performance on patients the model did not see during training. The thesis kept each patient in one split because the same person can have more than one ECG. [1–3]  
研究用心電圖是隨時間排列的一組量測值。審閱過紀錄的人員為其提供標註。監督式學習會讓電腦反覆讀取訓練用心電圖及對應標註，學習為每個類別給分。開發時會使用獨立的驗證資料；保留的測試資料用來估計模型對訓練時未見病人的表現。同一人可能有多筆心電圖，因此本論文把同一人的所有紀錄留在同一資料分組。[1–3]

```mermaid
flowchart TD
    S["Stored ECG / 已記錄心電圖"] --> W["Original-order waveform / 原導程序列波形"]
    S --> A["Lead and time view / 導程與時間視角"]
    S --> R["Rendered waveform / 渲染後的波形"]
    R --> C["Fixed color / 固定配色"]
    R --> G["Matched gray / 對應灰階"]
    W --> O["Five label scores / 五項標籤分數"]
    A --> O
    C --> O
    G --> O
```

*Figure 1. The same source measurements can be presented to different models in different ways. [2–3]*  
*圖 1。同一組來源量測值可以用不同方式呈現給不同模型。[2–3]*

## Three meanings of color / 顏色的三種意義

| Where color appears / 顏色出現的位置 | What it encodes / 編碼的資訊 |
|---|---|
| Candidate C image / Candidate C 影像 | A fixed color for each lead. Lead I keeps the same assigned color for every recording. The gray version comes from the same image, so the lines occupy the same locations. / 每個導程有固定配色。每筆心電圖的導程 I 都使用相同配色。灰階版由同一張圖轉成，線條的位置相同。 |
| Demographic coloring / 人口學著色 | Color can encode additional information such as age. Another study encoded demographic variables in red, green and blue. / 顏色可編碼年齡等額外資訊。另一項研究將人口學變數編碼於紅、綠、藍通道。 |
| Heat map over an ECG / 心電圖上的熱圖 | The display uses color to mark regions according to a model explanation method. This appears after a score is computed. / 分數算出後，解釋方法依模型結果為不同區域上色。 |

Table sources / 表格來源 [3–5].

![The same invented ECG drawn with fixed lead colors and a matched gray palette / 同一組虛構心電圖以固定導程配色與對應灰階呈現](../../figures/candidate-c-rendering.png)

*Figure 2. The thesis's teaching example uses a fabricated signal. Matching rows describe the same leads at the same times. Each row is scaled separately for display. [3]*  
*圖 2。論文教學圖採用虛構訊號。左右對應列呈現相同導程及相同時間，各列均獨立調整顯示尺度。[3]*

The same renderer was also demonstrated on recorded training ECGs. Try following the same lead across the paired images in the [notebook gallery / 筆記本圖集](../../notebook_figures.md#candidate-c-color-and-luminance-grayscale--candidate-c-彩色與亮度灰階).  
同一套繪圖方式也用於實測訓練心電圖。可在筆記本圖集中對照配對圖像裡同一個導程的波形。

**Check your understanding / 自我檢核.** Could two people with identical stored waveforms have different colors? Fixed lead colors would match. An age-based color scheme could assign different colors if their ages differ. [3–4]  
兩人的已記錄波形若完全一樣，顏色有可能不同嗎？固定導程配色下會相同；若依年齡著色，年齡不同就可能有不同顏色。[3–4]

## References / 參考資料

1. Wagner et al. PTB-XL data descriptor. / PTB-XL 資料集原始論文。[DOI 10.1038/s41597-020-0495-6](https://doi.org/10.1038/s41597-020-0495-6)
2. Strodthoff et al. PTB-XL deep-learning benchmarks. / PTB-XL 深度學習基準。[DOI 10.1109/JBHI.2020.3022989](https://doi.org/10.1109/JBHI.2020.3022989)
3. Candidate C rendering and project evidence. / Candidate C 繪圖與專案證據。[Candidate C documentation / Candidate C 文件](../../candidate_c_qc.md) · [Notebook 15 / 第 15 號筆記本](../../notebook15_evidence.md)
4. Chen, Tseng, Huang and Lu. Demographic information encoded as ECG color. / 以心電圖配色編碼人口學資訊。[DOI 10.1016/j.artmed.2024.102809](https://doi.org/10.1016/j.artmed.2024.102809)
5. Selvaraju et al. Grad-CAM. / 梯度加權類別活化圖。[DOI 10.1109/ICCV.2017.74](https://doi.org/10.1109/ICCV.2017.74)
