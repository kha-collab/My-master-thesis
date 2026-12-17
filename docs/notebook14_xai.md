# Notebook 14 — Candidate C fold-9 XAI pilot / 第 14 號筆記本：Candidate C 第 9 折 XAI 先導分析

## Scope / 範圍

Notebook 14 completed a paired exploratory XAI pilot for the frozen N11 Candidate C color and luminance-grayscale models on PTB-XL fold 9.  
第 14 號筆記本已完成 PTB-XL 第 9 折的探索性配對 XAI 先導分析，評估已凍結的 N11 Candidate C 彩色與亮度灰階模型。

Candidate C assigns a fixed color to each ECG lead. The grayscale representation uses the same rendering geometry and replicates the PIL L plane across three channels.  
Candidate C 為每個心電圖導程指定固定配色。灰階表示沿用相同繪圖幾何，並將 PIL L 平面複製至三個通道。

The 32-ECG preflight and full parity checks passed for both arms and all five classes. The full check included 2,146 ECGs from 1,917 patients. The worst class-level P99 absolute probability difference was 0.000190202 and the maximum individual difference was 0.000352695, below the prespecified limits of 0.0005 and 0.001.  
32 筆心電圖的前置檢查及完整一致性檢查均通過，涵蓋兩個模型與五個類別。完整檢查包含 1,917 位病人的 2,146 筆心電圖。各類別機率絕對差的最高第 99 百分位數為 0.000190202，單筆最大值為 0.000352695，均低於預設門檻 0.0005 與 0.001。

## Paired analysis / 配對分析

We selected 15 quantitative ECG–target pairs, three per class, using a frozen sampling rule. Three separate illustration pairs were reserved. All 18 paired attempts completed and no quantitative maps were flagged by the preset ambiguity checks.  
依固定抽樣規則選取 15 組量化心電圖與目標類別配對，每類三組，另保留三組圖例。18 組配對皆完成，預設歧義檢查未標記任何量化熱圖。

```mermaid
flowchart TD
    F["Frozen fold-9 ECG and target<br/>凍結第 9 折心電圖與目標類別"]
    C["Fixed lead-color model<br/>固定導程配色模型"]
    G["Luminance-grayscale model<br/>亮度灰階模型"]
    M["Target-logit Grad-CAM<br/>目標 logit Grad-CAM"]
    O["Top vs matched random masks<br/>高歸因與配對隨機遮罩"]
    H["PIL-L-preserving chroma edit<br/>維持 PIL L 值的色度介入"]
    R["Paired class summaries<br/>各類別配對摘要"]
    F --> C & G
    C & G --> M & H
    M --> O
    O & H --> R
```

Grad-CAM used the target logit and the last spatial convolution, `conv4.pointwise`. The 12 seeded random masks per case matched the top mask's area, lead coverage and time-bin distribution. Chroma removal preserved the integer PIL L plane and foreground pixel support. White occlusion can remove traces and rendering elements and introduce contrast boundaries.  
Grad-CAM 使用目標 logit 與最後一個空間卷積層 `conv4.pointwise`。每筆心電圖的 12 個固定亂數種子隨機遮罩，與高歸因遮罩具有相同面積、導程範圍及時間區段分布。移除色度時保留 PIL L 整數值與前景像素範圍。白色遮罩可能移除波形與繪圖元素，也可能產生對比邊界。

## Pilot results / 先導分析結果

| Target / 目標類別 | Color logit advantage / 彩色 logit 優勢 | Grayscale logit advantage / 灰階 logit 優勢 | Positive cases, color / 彩色正值筆數 | Positive cases, grayscale / 灰階正值筆數 | Color probability change after chroma removal / 移除色度後彩色組機率變化 |
|---|---:|---:|---:|---:|---:|
| NORM | −0.029378 | +0.036363 | 0/3 | 2/3 | +3.24 pp |
| MI | +0.109565 | +0.055271 | 3/3 | 2/3 | +2.05 pp |
| STTC | −0.068115 | +0.052850 | 1/3 | 2/3 | −11.69 pp |
| CD | +0.142904 | +0.213487 | 3/3 | 3/3 | +26.47 pp |
| HYP | +0.141642 | −0.007826 | 3/3 | 1/3 | −9.67 pp |

Logit advantage is the top-mask drop minus the mean matched-random drop. Chroma change is the edited probability minus the original probability, reported in percentage points (pp).  
logit 優勢為高歸因遮罩的降幅減去配對隨機遮罩的平均降幅。色度介入效果為編輯後機率減去原始機率，以百分點（pp）表示。

CD had positive logit advantages in all three cases in each arm. The same target also had the largest mean color-arm probability shift after chroma removal, an increase of 26.47 percentage points across three selected cases.  
CD 在兩個模型中各有三筆樣本的 logit 優勢皆為正值。移除色度後，CD 的彩色模型平均機率變化幅度亦為各類別最大，三筆樣本平均上升 26.47 個百分點。

The grayscale identity edit changed zero pixels across 15 cases. The maximum residual absolute differences were 0.00390625 logit and 0.00016677 probability. Median Spearman correlations against randomized-weight native maps were 0.135 for color and 0.388 for grayscale, from three defined pairs per arm.  
15 筆灰階恆等對照的像素皆完全相同。最大殘餘絕對差為 0.00390625 logit 與 0.00016677 機率。原生熱圖與權重隨機化熱圖的 Spearman 相關中位數分別為彩色 0.135 與灰階 0.388，每組均有三筆可計算結果。

## Interpretation and status / 解讀與進度

These are descriptive pilot estimates based on three ECGs per class. Frozen decision thresholds were unavailable. Clinical plausibility review of the three paired illustrations is pending.  
以上為每類三筆心電圖的描述性先導估計。未取得原始決策閾值。三組配對圖例的臨床合理性仍待審閱。

The conclusion applies to the frozen models on the selected fold-9 cases under the specified rendering interventions. Fold 10 was outside the XAI analysis. The ECG-level artifacts are held in the research archive.  
結論適用於所選第 9 折樣本、已凍結模型及指定的影像介入。第 10 折未納入 XAI 分析。個別心電圖產物保存在研究封存中。

