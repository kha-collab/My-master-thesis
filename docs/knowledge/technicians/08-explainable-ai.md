# 8. Explainable AI / 可解釋人工智慧

[Chapter 7 / 第七章](07-thesis-results-and-literature.md) · [Technical contents / 技術目錄](README.md) · [Chapter 9 / 第九章](09-posterior-lead-reconstruction.md)

## Read a heat map as a model measurement / 把熱圖視為對模型的量測

Grad-CAM weights spatial feature maps by gradients of a target score. Let $A^k_{ij}$ be the activation at location $(i,j)$ in channel $k$ of the chosen convolutional layer, and let $z_c$ be the pre-sigmoid logit for ECG label $c$. With $Z$ feature-map locations, the map is formed by the channel weights and their positive spatial combination. [1]

$$
\alpha^c_k=\frac{1}{Z}\sum_{i,j}\frac{\partial z_c}{\partial A^k_{ij}},
\qquad
M_c(i,j)=\operatorname{ReLU}\left(\sum_k\alpha^c_k A^k_{ij}\right).
$$

Grad-CAM 以目標分數的梯度加權空間特徵圖。令 $A^k_{ij}$ 為指定卷積層的第 $k$ 通道在 $(i,j)$ 的活化值，$z_c$ 為心電圖標籤 $c$ 在 sigmoid 之前的 logit，$Z$ 為特徵圖位置數量。上式先將各通道梯度取空間平均成為權重，再取加權後空間圖的正值部分。[1]

ReLU retains positive local contributions under this method. Native CAM resolution is set by the convolutional layer. Upsampling makes it easier to overlay the map but preserves that underlying localization limit. On Candidate C images, plot rows and time columns align only under the frozen renderer and its coordinate conventions. Raster padding, separator lines and background are possible model cues. A visually red area can reflect per-image normalization, so two map colors can represent different native magnitudes. [1–3]  
在此方法中，ReLU 保留局部正向貢獻。原生 CAM 解析度由卷積層決定；上採樣可方便疊圖，但定位精度仍受原生特徵圖限制。Candidate C 的影像列與時間欄需依凍結繪圖程式及座標規則對齊。點陣圖補邊、分隔線與背景都可能成為模型線索。視覺上同樣偏紅的區域可能源於各影像分開正規化，因此代表的原生強度可能不同。[1–3]

## Technical controls and what each control measures / 技術對照與各自的衡量內容

```mermaid
flowchart TD
    P["Fold-9 probability parity / 第 9 折機率一致性"] --> S["Frozen ECG–target pairs / 凍結 ECG–目標配對"]
    S --> M["Native Grad-CAM / 原生 Grad-CAM"]
    M --> O["Top and matched random masks / 高歸因與配對隨機遮罩"]
    S --> C["Chroma and identity edits / 色度與恆等介入"]
    M --> R["Weight-randomized maps / 權重隨機化熱圖"]
    O --> Q["Summaries and illustration review / 摘要與圖例複核"]
    C --> Q
    R --> Q
```

*Figure 1. Technical evidence flow used for the bounded Candidate C explanation pilot. [3]*  
*圖 1。Candidate C 有限範圍可解釋性先導分析的技術證據流程。[3]*

| Control / 對照 | Computation / 計算方式 | Inference / 可支持的解讀 |
|---|---|---|
| Inference parity / 推論一致性 | Reproduce saved fold-9 probabilities for both arms and targets before explaining. / 解釋前重現兩組各目標的第 9 折封存機率。 | Supports comparable reproduced inference under the tolerance. / 支持在容許範圍內重現推論。 |
| Top versus matched random / 高歸因對配對隨機 | Compare a top-CAM mask with 12 seeded random masks matching area, lead coverage and time-bin distribution per case. / 每筆用 12 個固定亂數種子的隨機遮罩，配對面積、導程範圍及時間區段分布，與高 CAM 遮罩比較。 | Quantifies local score sensitivity under this masking scheme. Occlusion can introduce artificial edges and remove plot elements. / 衡量此遮罩方案下的局部分數敏感度。遮蔽可能新增假邊界並移除繪圖元素。 |
| Color edit with fixed PIL L / 保持 PIL L 的色度介入 | Remove chroma while preserving the integer L plane and foreground support. / 去除色度，同時保留整數 L 平面及前景像素支撐範圍。 | Probes the color model's response to a render-only intervention. Re-scoring one edited image and comparing two trained arms are separate analyses. / 測試彩色模型對純渲染介入的反應；對單張編輯影像重計分與比較兩個已訓練模型是兩項分析。 |
| Gray identity check / 灰階恆等檢查 | Pass unchanged gray pixels through the edit path. / 讓相同灰階像素經過編輯路徑。 | Detects unexpected score residuals even when pixel identity holds. / 可在像素完全一致時找出非預期的分數殘差。 |
| Randomized weights / 權重隨機化 | Compare native attribution maps from original and randomized weights. / 比較原模型權重與隨機化權重產生的原生歸因圖。 | Assesses whether the explanation reacts to learned parameters under the chosen sanity check. / 評估歸因在指定合理性檢查下是否對學得的參數有反應。 |
| Blinded clinical review / 盲性臨床複核 | Mark relevant leads and segments against a prespecified morphology rubric and document agreement. / 按預先設定的形態判讀準則標示相關導程與波段，並記錄一致度。 | Tests clinical plausibility under human reference review. / 以專業人員的參考審查檢驗臨床合理性。 |

Table sources / 表格來源 [1–4].

The primary masking contrast is $(z_{original}-z_{top\ mask})-\operatorname{mean}(z_{original}-z_{random\ mask})$. A positive value means the top mask lowered the target logit more than an average matched random mask. For chroma change, the main reported probability convention is edited minus original. A 0.30 logit drop at starting logit 2.0 moves the probability by about 3.53 percentage points. The same drop starting at 0.10 changes it by about 7.48 points. Reporting both scales helps interpret baselines and sigmoid compression. [1,3]  
主要遮罩對比為 $(z_{original}-z_{top\ mask})-\operatorname{mean}(z_{original}-z_{random\ mask})$。正值代表高歸因遮罩使目標 logit 的降幅大於平均配對隨機遮罩。色度介入主要報告的機率差方向為編輯後減原始。logit 起點為 2.0 時，下降 0.30 約等於機率降低 3.53 個百分點；從 0.10 開始則約降低 7.48 個百分點。同時報告兩種尺度，有助於理解起始分數及 sigmoid 壓縮效應。[1,3]

## What Notebook 14 demonstrated / 第 14 號筆記本的觀察結果

Fold 9 included 2,146 ECGs from 1,917 patients in the probability parity check. The worst class-level P99 difference was 0.000190202 and maximum individual difference was 0.000352695. Both were below their 0.0005 and 0.001 thresholds. Grad-CAM used `conv4.pointwise` and targeted logits. The quantitative set had 15 ECG–target pairs, three per target, with three separate illustration pairs. These counts describe a bounded pilot. [3,5]  
第 9 折機率一致性檢查包含 1,917 位病人的 2,146 筆心電圖。最差的類別層級 P99 差異為 0.000190202，個別最大差異為 0.000352695，皆低於各自的 0.0005 及 0.001 閾值。Grad-CAM 使用 `conv4.pointwise` 並以 logit 為目標。定量組有 15 組心電圖與目標配對，每類三組，另外有三組圖例配對。這些筆數界定先導分析的範圍。[3,5]

| Target / 目標 | Color mean mask contrast / 彩色平均遮罩對比 | Gray mean mask contrast / 灰階平均遮罩對比 | Color mean chroma edit change, pp / 彩色組平均色度介入變化，百分點 |
|---|---:|---:|---:|
| NORM | −0.029378 | +0.036363 | +3.24 |
| MI | +0.109565 | +0.055271 | +2.05 |
| STTC | −0.068115 | +0.052850 | −11.69 |
| CD | +0.142904 | +0.213487 | +26.47 |
| HYP | +0.141642 | −0.007826 | −9.67 |

Table source / 表格來源 [3]. Each target has three quantitative pairs. / 每個目標有三組定量配對。

CD had positive masking contrasts in all three selected cases in both arms. The 15 gray identity edits preserved pixel values and showed a maximum residual of 0.00390625 logit and 0.00016677 probability, with its source still unresolved. Weight-randomized map comparisons had three defined pairs per arm and no prespecified correlation cutoff. Frozen decision thresholds were unavailable for this pilot. The clinical morphology review of illustration cases remains pending. [3,5]  
CD 在兩組的三個入選案例中，遮罩對比均為正值。15 個灰階恆等介入均保持像素值，觀察到的最大殘差為 0.00390625 logit 與 0.00016677 機率，來源仍待確認。每組有三對可計算的權重隨機化熱圖，未預設相關係數界值。先導分析未取得凍結決策閾值；圖例案例的臨床波形複核仍待完成。[3,5]

For a morphology review, view the original waveform and attribution in registered lead and time coordinates. Record the target, which waveform finding is present, the relevant leads and time region, reviewer confidence, and whether the signal is legible. A prespecified reviewer rubric can distinguish localization, faithfulness and clinical plausibility. The existing gallery shows how the paired waveform and CAM panels are presented. [3–4]  
進行形態複核時，將原始波形與歸因放在對齊的導程及時間座標中，記錄目標、已見波形特徵、相關導程與時段、複核信心及訊號可判讀性。預先制定的審閱準則可分別評估定位、模型忠實性與臨床合理性。既有圖集展示了配對波形及 CAM 疊圖的呈現方式。[3–4]

## References / 參考資料

1. Selvaraju et al. Grad-CAM method. / Grad-CAM 方法。[DOI 10.1109/ICCV.2017.74](https://doi.org/10.1109/ICCV.2017.74)
2. Adebayo et al. Sanity Checks for Saliency Maps. / 顯著圖的合理性檢查。[NeurIPS proceedings / 會議論文](https://proceedings.neurips.cc/paper/2018/hash/294a8ed24b1ad22ec2e7efea049b8737-Abstract.html)
3. Project fold-9 pilot, gallery and aggregate export. / 專案第 9 折先導分析、圖集及彙總匯出。[Notebook 14 / 第 14 號筆記本](../../notebook14_xai.md) · [Pilot CSV / 先導分析 CSV](../../../results/candidate_c/n14_fold9_pilot_6dp.csv)
4. Gliner et al. Clinical-assessment design for ECG model interpretability. / 心電圖模型可解釋性的臨床評估設計。[DOI 10.1038/s41746-025-01467-8](https://doi.org/10.1038/s41746-025-01467-8)
5. Notebook 15. N14 evidence status and remaining review. / N14 證據狀態及待複核項目。[Evidence synthesis / 證據整合](../../notebook15_evidence.md)
