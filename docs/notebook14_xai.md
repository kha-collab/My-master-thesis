# Notebook 14 — Candidate C fold-9 XAI pilot / 第 14 號筆記本：Candidate C 第 9 折 XAI 先導分析

> **Micro-QC 05:** 390/390 aggregate rows and 30/30 case–arm contrasts reproduced from archived case effects (12 random masks averaged within each ECG–arm–target group), and 108 CAM checksum entries matched. All 15 grayscale edits changed zero pixels. The V2/V4 local notebook copies lack saved output; historical parity is reported, not newly reverified. Clinical morphology and V4 figure-region confirmation remain pending. [Closeout](micro_qc_20261231.md).  
> **Micro-QC 05：** 封存個案效果重現 390/390 彙總列及 30/30 個案–組別對比（每 ECG–模型–目標組先平均 12 個隨機遮罩），108 筆 CAM 校驗碼相符。15 筆灰階介入均無像素變更。本機 V2/V4 筆記本無保存輸出；歷史機率一致性為回報結果，非本次重新核實。臨床形態及 V4 圖區域確認仍待完成。[結案](micro_qc_20261231.md)。

> **31 December 2026 — calibration QC:** Fold-9 probability parity and exploratory XAI findings are unchanged. Candidate C adaptive rendering and historical waveform/cache provenance limit physical amplitude interpretation; clinical morphology adjudication remains pending. [Scope and dependency matrix](calibration_provenance_qc.md).  
> **2026 年 12 月 31 日 — 校準品管：** 第 9 折機率一致性及探索性 XAI 結果不變。Candidate C 自適應繪圖及歷史波形／快取來源限制實體振幅解讀；臨床形態審定仍待完成。 [範圍與相依性矩陣](calibration_provenance_qc.md)。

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

The grayscale identity edit changed zero pixels across 15 cases. The maximum residual absolute differences were 0.00390625 logit and 0.00016677 probability. Median Spearman correlations against randomized-weight native maps were 0.135 for color and 0.388 for grayscale, from three defined pairs per arm. The score residual has an unresolved source, and the randomization check had no prespecified correlation threshold.  
15 筆灰階恆等對照的像素皆完全相同。最大殘餘絕對差為 0.00390625 logit 與 0.00016677 機率。原生熱圖與權重隨機化熱圖的 Spearman 相關中位數分別為彩色 0.135 與灰階 0.388，每組均有三筆可計算結果。分數殘差的來源尚未確認，權重隨機化檢查未預設相關係數門檻。

## Waveform and Grad-CAM gallery / 波形與 Grad-CAM 圖集

![Paired ECG traces and Grad-CAM overlays for three fold-9 illustrations / 第 9 折三組圖例的配對心電圖與 Grad-CAM 疊圖](figures/n14-waveform-gradcam.webp)

**Waveforms with overlays.** From left to right, each row shows color ECG, color overlay, grayscale ECG, and grayscale overlay. Rows show the NORM-only example, the NORM high-baseline-disagreement example, and the STTC chroma-intervention example.  
**波形與疊圖。** 每列由左至右依序為彩色心電圖、彩色疊圖、灰階心電圖及灰階疊圖。三列分別為僅有 NORM 標籤、NORM 基準分數差異較大，以及 STTC 色度介入的圖例。

![Paired heatmap-only Grad-CAM views for the same three illustrations / 同三組圖例的配對 Grad-CAM 純熱圖](figures/n14-paired-gradcam-heatmaps.webp)

**Heatmap-only view.** The left column is color and the right column is grayscale. The titles report baseline target probability and the signed change in target logit after chroma removal, expressed as original minus edited. Each map is scaled separately for display. These three illustrations were selected separately from the 15 quantitative pairs.  
**純熱圖。** 左欄為彩色組，右欄為灰階組。標題標示基準目標機率及移除色度後的有號 logit 降幅，方向為原始值減去編輯後數值。各熱圖各自縮放以利顯示。三組圖例與 15 組量化配對分開選取。

Source waveforms adapted from Wagner, Strodthoff, Bousseljot, Samek, and Schaeffter, [PTB-XL v1.0.3](https://doi.org/10.13026/kfzx-aw45), PhysioNet, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). This project applies per-lead display scaling, color or luminance-grayscale rendering, and model-derived attribution overlays. The web images were resized and converted to WebP.  
波形改編自 Wagner、Strodthoff、Bousseljot、Samek 與 Schaeffter 於 PhysioNet 發布的 [PTB-XL v1.0.3](https://doi.org/10.13026/kfzx-aw45)，採 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 授權。本研究對各導程進行顯示縮放，繪製彩色或亮度灰階影像，並加入模型歸因疊圖。網頁影像經縮放並轉為 WebP。

## Version 4 rerun / 第 4 版重跑

The Version 4 export records a fresh full-parity pass with the same displayed worst-case differences as Version 1. It reports 3.8 minutes for parity, then 21.02 seconds for 18 paired pilot attempts and 1.07 seconds for rendering. The pilot summaries above reproduced to their displayed precision. The projected 43.9 minutes covers one target per ECG across fold 9.  
第 4 版匯出檔記錄完整一致性檢查再次通過，顯示的最差差異與第 1 版相同。一致性檢查耗時 3.8 分鐘，18 組先導配對分析耗時 21.02 秒，繪圖耗時 1.07 秒。上列彙總結果在顯示精度下重現。43.9 分鐘為第 9 折每筆心電圖分析一個目標類別的推估時間。

The packaging cell reports a verified pilot ZIP containing 36 native CAM files. The export also shows the corrected waveform-plus-CAM figure and records the panel-QC CSV. The Version 4 panel CSV carries forward earlier observations and marks them for confirmation against the rebuilt figure.  
封裝儲存格記錄已驗證的先導分析 ZIP，內含 36 個原生 CAM 檔。匯出檔亦顯示修正後的波形與 CAM 疊圖，並記錄逐圖品管 CSV。第 4 版逐圖 CSV 沿用前次觀察，並標記為待與本次重繪圖例核對。

![Two bar charts showing class-wise masking effects and color-arm chroma sensitivity / 各類別遮罩效果與彩色模型色度敏感度的兩張長條圖](figures/n14-fold9-pilot.svg)

Panel A shows mean top-mask logit drop minus mean matched-random drop. Panel B shows mean edited-minus-original probability for the color model in percentage points. Each class contains three quantitative pairs.  
A 圖顯示高歸因遮罩的平均 logit 降幅減去配對隨機遮罩的平均降幅。B 圖顯示彩色模型移除色度後的平均機率變化，以百分點表示。每個類別包含三組量化配對。

[Aggregate source CSV / 彙總來源 CSV](../results/candidate_c/n14_fold9_pilot_6dp.csv) · [Figure generation code / 圖表重現程式](../scripts/plot_n14_pilot.py)

The CSV was transcribed from the displayed six-decimal pilot outputs. Run the following from the repository root with Matplotlib and a Traditional Chinese font such as Noto Sans CJK TC.  
CSV 取自先導分析所顯示的六位小數結果。安裝 Matplotlib 及 Noto Sans CJK TC 等繁體中文字型後，可從儲存庫根目錄執行下列指令。

```bash
python scripts/plot_n14_pilot.py
```

## Interpretation and status / 解讀與進度

These are descriptive pilot estimates based on three ECGs per class. Frozen decision thresholds were unavailable, so no decision flips were evaluated. The original three-illustration visual QC was completed. The CPU rebuild blended archived native CAMs onto re-rendered ECGs, with the two original waveforms shown alongside their respective overlays. Row 2 was selected for high baseline score disagreement. Lead and time locations are approximate, and clinical morphology adjudication remains pending.  
以上為每類三筆心電圖的描述性先導估計。未取得原始決策閾值，因此未評估判定翻轉。原始三組圖例的視覺品管已完成。以 CPU 將封存的原生 CAM 疊加至重新繪製的心電圖，並將兩組原始波形並列於各自的疊圖旁。第 2 列圖例依基準分數差異較大選取。導程與時間位置為近似判讀，臨床波形形態仍待審閱。

The conclusion applies to the frozen models on the selected fold-9 cases under the specified rendering interventions. Fold 10 was outside the XAI analysis. The native CAM files and record-level exports are held in the research archive.  
結論適用於所選第 9 折樣本、已凍結模型及指定的影像介入。第 10 折未納入 XAI 分析。原生 CAM 檔案及逐筆匯出資料保存在研究封存中。

