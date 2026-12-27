# 5. Models, tensors and color / 模型、張量與色彩

[Chapter 4 / 第四章](04-ptb-xl-data-and-labels.md) · [Technical contents / 技術目錄](README.md) · [Chapter 6 / 第六章](06-evaluation-and-statistics.md)

## Learning five nonexclusive labels / 學習五個可共存的標籤

For a batch of ECGs, the classifier head returns five logits per record in frozen order NORM, MI, STTC, CD, HYP. Each logit $z$ is converted to a score by the sigmoid $\sigma(z)=1/(1+e^{-z})$. Each target uses its own binary outcome. Scores can be high for several labels on the same ECG, so their sum can exceed one. Binary cross-entropy can be computed directly from logits with `BCEWithLogitsLoss` to improve numerical stability. A classification decision applies a chosen threshold to a score, and calibration assesses whether the score behaves like a probability for the defined target. [1–2,7]  
模型對每批心電圖逐筆輸出五個 logit，凍結順序為 NORM、MI、STTC、CD、HYP。每個 logit $z$ 透過 sigmoid $\sigma(z)=1/(1+e^{-z})$ 轉成分數。各目標有各自的二元結果，同一筆心電圖可同時有多項高分，分數總和可以超過一。直接使用 `BCEWithLogitsLoss` 由 logit 算二元交叉熵，可改善數值穩定性。離散分類是將選定閾值套用到分數；校準則評估分數是否像該目標的機率。[1–2,7]

## The three main input representations / 三種主要輸入表示

| System / 系統 | Input and model / 輸入與模型 | Inductive bias or information change / 歸納偏向或資訊改變 |
|---|---|---|
| N06 waveform / 波形 | Batch × 12 leads × 2,500 time points. Compact 1D residual CNN with global average pooling. Shared training-only RMS scaling. / 批次 × 12 導程 × 2,500 時點。精簡一維殘差 CNN、全域平均池化，使用僅由訓練資料估得的共同 RMS 尺度。 | A time kernel detects local morphology across the signal channels. Pooling summarizes across time. / 時間卷積核擷取多通道的局部形態，池化再對時間做摘要。 |
| N08 spatial lead–time / 空間導程–時間 | Batch × 4 planes × 12 leads × 2,500 time points in the archived build. The four planes are amplitude and three coordinate features. SpatialLeadTimeCNN evaluates this tensor. / 封存實作為批次 × 4 個平面 × 12 導程 × 2,500 時點。四個平面分別是振幅與三個座標特徵，由 SpatialLeadTimeCNN 處理。 | Repeated lead-view coordinates encode frontal angles, ordered chest positions and a plane indicator. They supply known layout information to the model. / 重複的導程視角座標編碼額面角度、胸前導程順序與平面指示，向模型提供既有配置資訊。 |
| N11 Candidate C / 固定導程配色 | RGB image at 384 pixels high × 512 wide. Matched PIL L grayscale is replicated to three channels. Both arms use timm `legacy_xception`. / RGB 圖高 384、寬 512 像素。由 PIL L 轉得的對照灰階複製成三通道；兩組均採 timm `legacy_xception`。 | Color is determined by lead identity. Rasterization, percentile scaling and convolutional downsampling change what signal detail is available. / 顏色由導程決定；點陣繪圖、百分位數縮放與卷積降採樣會改變輸入保留的訊號細節。 |

Table sources / 表格來源 [1–4].

A 1D convolution slides along time and combines input channels. With kernel width $k$, stride 1 and dilation 1, a single layer sees $k$ samples. At 250 Hz, 25 samples occupy a 100 ms window of sample periods, with 96 ms between the first and last sample locations. Deeper, dilated or strided layers change the receptive field. A residual block adds a learned update to its input or a dimension-matched shortcut, enabling gradient flow through deeper stacks. N08 applies a learned lead–time representation with both time and lead layout encoded. Its view coordinates are constructed from lead identities, and measured Frank XYZ belongs to a separate acquisition system. [1–3,5]  
一維卷積沿時間滑動並混合輸入通道。核寬為 $k$、步幅及膨脹率均為 1 時，單層可見 $k$ 個樣本。250 Hz 下，25 個取樣週期占 100 毫秒，首末樣點相距 96 毫秒。更多層、空洞卷積或步幅變更都會改變感受野。殘差區塊把學得的更新加到輸入或已對齊維度的捷徑上，協助梯度流經更深的堆疊。N08 的導程–時間表示同時編入時間與導程配置；其視角座標由導程身分建構，實測 Frank XYZ 屬於獨立的擷取系統。[1–3,5]

Depthwise separable convolution applies spatial filtering independently within each channel and then mixes channels through pointwise convolution. For a simple stride-1 example with 32 input and 64 output channels, a standard 3 × 3 kernel uses $9\times32\times64=18{,}432$ weights. One depthwise filter per input plus a 1 × 1 mixer uses $9\times32+32\times64=2{,}336$ weights, excluding bias. Overall compute also depends on feature-map size, data transfers and kernels. [4]  
深度可分離卷積先對每個通道獨立做空間濾波，再以逐點卷積混合通道。以 32 個輸入、64 個輸出通道且步幅為 1 為例，標準 3 × 3 卷積有 $9\times32\times64=18{,}432$ 個權重。每個輸入通道使用一個深度卷積核，再接 1 × 1 通道混合，則有 $9\times32+32\times64=2{,}336$ 個權重，不含偏差。整體運算也受特徵圖尺寸、資料搬移及運算核心影響。[4]

## Candidate C controls / Candidate C 對照設計

For each lead, the renderer computes the first and 99th percentiles, $\ell$ and $u$, pads both sides by $0.1(u-\ell)$, maps to $[-1,1]$, and clips outside this padded range. A lead with a degenerate range fails the renderer's input check. Traces occupy separate rows over the same 0–10 s horizontal axis. This makes relative shape legible at a fixed line width and limits interpretation of absolute amplitude across rows. Print a scale bar only when the plotting scale is physically uniform and known. [1,3]  
繪圖程式為各導程計算第 1 及第 99 百分位數 $\ell$ 與 $u$，兩側各擴展 $0.1(u-\ell)$，映射到 $[-1,1]$，超出的值則截限。導程範圍退化時會無法通過繪圖程式的輸入檢查。各導程在相同的 0 至 10 秒橫軸分列描繪。這讓固定線寬下的相對形態較易辨識，也限制跨列比較絕對振幅。只有在繪圖尺度為一致、已知的物理尺度時，才適合標示共用比例尺。[1,3]

The grayscale image is derived from the already antialiased color render using PIL RGB→L and is replicated across RGB. For common 8-bit RGB representations the conversion uses the luma transform $L=0.299R+0.587G+0.114B$, with the library's integer representation. The geometry and pixel luma are paired. Lead-specific brightness can remain in L, and color versus gray also changes the channel correlations seen by an image-trained model. Stroke widths, interpolation, background and plotting backend all belong to the representation contract. [3,6]  
灰階影像由完成反鋸齒處理的彩色圖用 PIL RGB→L 轉成，再複製到 RGB 三通道。常見 8 位元 RGB 表示以 $L=0.299R+0.587G+0.114B$ 轉換，並採程式庫的整數表示。兩組的圖形配置與像素亮度配對。導程特有的明度可保留在 L 平面，彩色與灰階也會改變影像模型所接收的通道相關性。線寬、插值、背景及繪圖後端都屬於表示規格。[3,6]

![Color and grayscale Candidate C images of the same fabricated signal / 同一組虛構訊號的彩色與灰階 Candidate C 影像](../../figures/candidate-c-rendering.png)

*Figure 1. Matched renderings of a fabricated signal from the project documentation. The 12 rows each span the same time axis. [3]*  
*圖 1。專案文件內一組虛構訊號的配對渲染，12 列皆跨越相同時間軸。[3]*

Saved N11 outputs show the color–luminance pair for a recorded training example, additional full-width signals, a tiled layout and a signed-voltage map. [Notebook representation figures / 筆記本表示法圖集](../../notebook_figures.md#candidate-c-color-and-luminance-grayscale--candidate-c-彩色與亮度灰階)  
保存的 N11 輸出包含實測訓練樣本的彩色與亮度灰階配對、其他全寬波形、格狀版面及帶正負號的電壓圖。[筆記本表示法圖集](../../notebook_figures.md#candidate-c-color-and-luminance-grayscale--candidate-c-彩色與亮度灰階)

The documented Candidate C runs shared the initial checkpoint, random seed 42, Adam learning rate $10^{-4}$, batch size 8, binary cross-entropy, validation-loss checkpoint rule and mixed-precision setup. Each arm completed 10 epochs with the best validation BCE at epoch 3. Their bit-depth conversion to the normalized model input is equivalent to `pixel / 127.5 - 1`. Saving optimizer state, scheduler state, sample order or random-generator state and checkpoint selection history supports restart and provenance review. A seed records one run policy. Across devices, mixed precision, package versions and kernels can still affect results. [1,3,7]  
Candidate C 的已記錄實驗共用初始檢查點、亂數種子 42、Adam 學習率 $10^{-4}$、批次大小 8、二元交叉熵、驗證損失挑選準則及混合精度設定。兩組均完成 10 個訓練輪次，第 3 輪驗證 BCE 最低。像素轉為模型輸入後的值相當於 `pixel / 127.5 - 1`。保存最佳化器、學習率排程器狀態、樣本順序或亂數狀態，以及挑選檢查點的歷史，可支援中斷續跑與來源審查。種子記錄單次實驗的亂數政策，但不同裝置、混合精度、套件版本及運算核心仍可能影響結果。[1,3,7]

## Demographics, fixed lead colors and clinical priors / 人口學資訊、固定導程配色與臨床先驗

Demographic coloring maps variables such as age into an image, changing the input information when the comparison arm omits age. Useful controls for a new question include a demographics-only score, waveform plus demographics as separate inputs, and a matched image without demographic encoding. Fit age scaling on training data and document the handling of top-coded and missing values. A clinically informed QT palette is yet another intervention: it encodes a rule about an ECG feature. Keep these experiments distinct when choosing a scientific claim. [1,3,8–9]  
人口學著色將年齡等變數映射到影像。如果對照組省略年齡，兩組可得的輸入資訊即不同。若設計新研究，可用僅人口學資訊、波形與人口學欄位分開輸入、以及無人口學編碼的配對影像做對照。年齡縮放應以訓練資料擬合，並記錄頂端編碼與缺值處理。依臨床知識設計的 QT 配色是另一項介入，會將針對心電圖特徵的規則編入影像。撰寫主張時，需清楚對應到所做的實驗。[1,3,8–9]

## References / 參考資料

1. Thesis model definitions and experiment registry. / 論文模型定義及實驗登錄。[Project overview / 專案總覽](../../../README.md) · [Model registry / 模型登錄表](../../model_registry.csv)
2. Strodthoff et al. Benchmarking deep ECG models. / 深度心電圖模型基準。[DOI 10.1109/JBHI.2020.3022989](https://doi.org/10.1109/JBHI.2020.3022989)
3. Candidate C implementation, locked protocol and model card. / Candidate C 實作、鎖定流程及模型卡。[Renderer / 繪圖程式](../../../src/candidate_c/renderer.py) · [Protocol / 流程](../../../configs/notebook11_candidate_c_protocol_locked_v1_20261018T162842Z.json) · [Model card / 模型卡](../../candidate_c_model_card.md)
4. Chollet. Xception and depthwise separable convolutions. / Xception 與深度可分離卷積。[DOI 10.1109/CVPR.2017.195](https://doi.org/10.1109/CVPR.2017.195)
5. He et al. Deep residual learning. / 深度殘差學習。[DOI 10.1109/CVPR.2016.90](https://doi.org/10.1109/CVPR.2016.90)
6. Pillow. Image conversion, PIL L and the ITU-R 601 luma transform. / 影像轉換、PIL L 與 ITU-R 601 亮度轉換。[Image API / 影像介面](https://pillow.readthedocs.io/en/stable/reference/Image.html#PIL.Image.Image.convert)
7. PyTorch. Binary cross-entropy with logits and reproducibility. / 含 logit 的二元交叉熵與可重現性。[Loss API / 損失函式](https://docs.pytorch.org/docs/stable/generated/torch.nn.BCEWithLogitsLoss.html) · [Reproducibility notes / 可重現性說明](https://docs.pytorch.org/docs/stable/notes/randomness.html)
8. Chen et al. Electrocardiogram coloring with demographic features. / 以人口學特徵生成心電圖配色。[DOI 10.1016/j.artmed.2024.102809](https://doi.org/10.1016/j.artmed.2024.102809)
9. Hutchinson et al. Clinically informed QT color encoding, preprint. / 依臨床知識設計的 QT 配色，預印本。[arXiv:2611.09971](https://arxiv.org/abs/2611.09971)
