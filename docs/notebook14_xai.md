# Notebook 14 — Candidate C fold-9 XAI pilot / 第 14 號筆記本：Candidate C 第 9 折 XAI 先導分析

## Scope / 範圍

Notebook 14 completed a paired exploratory XAI pilot for the frozen N11 Candidate C color and luminance-grayscale models on PTB-XL fold 9.  
第 14 號筆記本已完成 PTB-XL 第 9 折的探索性配對 XAI 先導分析，評估已凍結的 N11 Candidate C 彩色與亮度灰階模型。

Candidate C assigns a fixed color to each ECG lead. The grayscale representation uses the same rendering geometry and replicates the PIL L plane across three channels.  
Candidate C 為每個心電圖導程指定固定配色。灰階表示沿用相同繪圖幾何，並將 PIL L 平面複製至三個通道。

Notebook 14 Version 1, Cell 6, reports that the 32-ECG preflight and full fold-9 parity checks passed for both N11 Candidate C arms and all five classes. The full check included 2,146 ECGs from 1,917 patients. The worst class-level P99 absolute probability difference was 0.000190202 and the maximum individual difference was 0.000352695, below the prespecified limits of 0.0005 and 0.001.  
依第 14 號筆記本第 1 版第 6 格的執行紀錄，32 筆心電圖的前置檢查及第 9 折完整一致性檢查均通過，涵蓋 N11 Candidate C 的兩組模型與五個類別。完整檢查包含 1,917 位病人的 2,146 筆心電圖。各類別機率絕對差的最高第 99 百分位數為 0.000190202，單筆最大值為 0.000352695，均低於預設門檻 0.0005 與 0.001。

Version 1 did not record the waveform-file SHA-256. Version 2 recorded it, and the CPU figure rebuild checked the mounted waveform and split digests against Version 2. Exact waveform-file identity for Version 1 remains unverified.  
第 1 版未記錄波形檔的 SHA-256。第 2 版已記錄該值，後續以 CPU 重建圖例時，將掛載的波形檔與切分檔雜湊值與第 2 版核對。第 1 版的波形檔是否完全相同仍未獨立核實。

## Paired analysis / 配對分析

We selected 15 quantitative ECG–target pairs, three per class, using a frozen sampling rule. Three separate illustration pairs were reserved. All 18 paired attempts completed and no quantitative maps were flagged by the preset ambiguity checks.  
依固定抽樣規則選取 15 組量化心電圖與目標類別配對，每類三組，另保留三組圖例。18 組配對皆完成，預設歧義檢查未標記任何量化熱圖。

```mermaid
flowchart TD
    A["Fold-9 prediction parity / 第 9 折預測一致性"]
    B["Same ECG and target in both arms / 兩組使用相同心電圖與目標"]
    C["Class-logit Grad-CAM / 類別 logit Grad-CAM"]
    D["Chroma edit and gray identity check / 色度介入與灰階恆等查核"]
    E["Top mask and matched random masks / 高歸因遮罩與配對隨機遮罩"]
    F["Aggregate pilot results / 先導分析彙總結果"]
    G["Private illustrative overlays / 私有疊圖展示"]
    A --> B
    B --> C
    B --> D
    C --> E
    C --> G
    E --> F
    D --> F
```

Grad-CAM used the target logit and the last spatial convolution, `conv4.pointwise`. The 12 seeded random masks per case matched the top mask's area, lead coverage and time-bin distribution. Chroma removal preserved the integer PIL L plane and foreground pixel support. White occlusion can remove traces and rendering elements and introduce contrast boundaries.  
Grad-CAM 使用目標 logit 與最後一個空間卷積層 `conv4.pointwise`。每筆心電圖的 12 個固定亂數種子隨機遮罩，與高歸因遮罩具有相同面積、導程範圍及時間區段分布。移除色度時保留 PIL L 整數值與前景像素範圍。白色遮罩可能移除波形與繪圖元素，也可能產生對比邊界。

![Composition of the 18 completed pairs / 18 組已完成配對的組成](figures/n14-pilot-pair-roles.png)

The 15 quantitative pairs contribute to the class means. The three separately selected illustration pairs were used for display review.  
15 組量化配對用於計算各類別平均值。另選的三組圖例配對用於顯示品管。

## Pilot results / 先導分析結果

![Mean differences in logit drops and probability changes by target / 各類別平均 logit 降幅差與機率變化](figures/n14-pilot-effects.png)

The left panel compares target-logit drops. The right panel shows edited minus original probabilities in percentage points for the color arm. Each class has three quantitative pairs.  
左圖比較目標 logit 的降幅。右圖顯示彩色組編輯後機率減去原始機率，以百分點表示。各類別皆有三組量化配對。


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

The grayscale identity edit changed zero pixels across 15 cases. The maximum residual absolute differences were 0.00390625 logit and 0.00016677 probability. Median Spearman correlations against randomized-weight native maps were 0.135 for color and 0.388 for grayscale, from three defined pairs per arm. The score residual has an unresolved source, and the randomization check had no prespecified correlation threshold.  
15 筆灰階恆等對照的像素皆完全相同。最大殘餘絕對差為 0.00390625 logit 與 0.00016677 機率。原生熱圖與權重隨機化熱圖的 Spearman 相關中位數分別為彩色 0.135 與灰階 0.388，每組均有三筆可計算結果。分數殘差的來源尚未確認，權重隨機化檢查未預設相關係數門檻。

## Interpretation and status / 解讀與進度

These are descriptive pilot estimates based on three ECGs per class. Frozen decision thresholds were unavailable, so no decision flips were evaluated. Visual QC of the three illustrations is complete. The CPU rebuild blended archived native CAMs onto re-rendered ECGs. Row 2 was selected for high baseline score disagreement. Lead and time locations are approximate, and clinical morphology adjudication remains pending.  
以上為每類三筆心電圖的描述性先導估計。未取得原始決策閾值，因此未評估判定翻轉。三組圖例的視覺品管已完成。以 CPU 將封存的原生 CAM 疊加至重新繪製的心電圖。第 2 列圖例依基準分數差異較大選取。導程與時間位置為近似判讀，臨床波形形態仍待審閱。

The conclusion applies to the frozen models on the selected fold-9 cases under the specified rendering interventions. Fold 10 was outside the XAI analysis. The ECG-level artifacts are held in the research archive.  
結論適用於所選第 9 折樣本、已凍結模型及指定的影像介入。第 10 折未納入 XAI 分析。個別心電圖產物保存在研究封存中。


## Closeout and chart reproduction / 結案與圖表重製

| Check / 查核項目 | Reported status / 執行紀錄 |
|---|---|
| Prediction parity / 預測一致性 | 10/10 arm–class checks passed in both runs. Worst P99 was grayscale MI and maximum was grayscale STTC. The full parity run took 8.0 minutes on a Tesla T4. / 預檢與完整執行均通過 10/10 項組別與類別檢查。最高 P99 為灰階 MI，最大單筆差為灰階 STTC。完整一致性查核於 Tesla T4 耗時 8.0 分鐘。 |
| XAI rerun / XAI 重跑 | Seed 1409. All 18 pairs completed with zero failed arm–case runs. Aggregate effects matched the earlier displayed precision. / 亂數種子 1409。18 組配對均完成，無組別個案執行失敗，彙總結果於顯示精度下重現。 |
| XAI runtime / XAI 耗時 | 19.73 seconds for paired attempts and 5.15 seconds for rendering. The 49.4-minute full-cohort figure is a projection for one target per ECG. / 配對分析耗時 19.73 秒，繪圖另耗時 5.15 秒。全驗證集 49.4 分鐘為每筆心電圖分析一個目標的推估值。 |
| Figure / 圖例 | CPU rebuild used six archived native CAMs. Inference and attribution were performed in the earlier run. / CPU 重建使用六張封存的原生 CAM。推論與歸因來自先前的執行。 |
| Clinical morphology / 臨床波形形態 | Pending. The contribution of the visible row-2 trace distortion to model scores remains unresolved. / 待審閱。第 2 列圖例可見的波形失真是否影響模型分數仍未確認。 |

The parity log is from N14 Version 1, Cell 6, for N11 Candidate C. N07 age-color and grayscale validation reproducibility requires its own run evidence.  
此一致性紀錄來自 N14 第 1 版第 6 格，適用於 N11 Candidate C。N07 年齡著色與灰階模型的驗證集重現性須另有執行證據。

The figures use only the reported [aggregate CSV](../results/notebook14/pilot_aggregate.csv). The [plotting script](../scripts/plot_notebook14_pilot.py) runs on CPU with Matplotlib.  
圖表僅使用已報告的[彙總 CSV](../results/notebook14/pilot_aggregate.csv)。[繪圖程式](../scripts/plot_notebook14_pilot.py) 使用 Matplotlib，可在 CPU 上執行。

```bash
python -m pip install matplotlib
python scripts/plot_notebook14_pilot.py
```

Install Noto Sans CJK TC for bilingual plot labels, or set `N14_CJK_FONT` to a standalone font file from that family. The script falls back to English plot labels and the captions here remain bilingual.  
如需雙語圖表標籤，請安裝 Noto Sans CJK TC，或將 `N14_CJK_FONT` 指向該字型的獨立字型檔。未找到字型時，程式會使用英文圖表標籤，本頁圖說仍提供雙語。
