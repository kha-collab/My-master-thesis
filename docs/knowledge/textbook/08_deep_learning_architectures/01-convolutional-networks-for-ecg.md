# VIII.1 How convolutional networks read an ECG / 卷積網路如何讀取心電圖

[Textbook / 教材首頁](../README.md) · [Signal processing / 訊號處理](../05_signal_processing/01-sampling-filters-calibration.md) · [Reproducibility / 可重現性](../11_reproducibility_security/01-fingerprints-and-reproducibility.md)

## 1. Learning objectives / 學習目標

Calculate one convolutional feature by hand. Predict how padding, stride and dilation affect resolution. Count weights in ordinary and depthwise separable convolution. Read a residual or Inception-style diagram. Explain which architectures the thesis actually trained and why its estimates compare complete systems.  
手算一項卷積特徵。預測填補、步幅與膨脹對解析度的影響。計算標準卷積及深度可分離卷積的權重。閱讀殘差或 Inception 類架構圖。說明論文實際訓練哪些架構，以及其估計為何是完整系統比較。

## 2. Required background / 先備知識

You need multiplication, sums and arrays. For the intermediate and technical sections, think of time, lead and channel as array axes. An index on one axis selects a position, such as a sample time, while an index on another axis might select its lead or feature.  
需要乘法、加總與陣列概念。中階及進階段落將時間、導程及通道視為不同陣列軸。沿某一軸的索引可選一個取樣時間，沿另一軸的索引則可能選擇導程或特徵。

## 3. Beginner explanation / 初學者解說

**Foundation level · high school / 基礎程度 · 高中**

Imagine looking for a steep rise in an ECG. Compare a few nearby values, write down how much they rise, and then move one position to repeat the same calculation. A convolutional neural network (CNN) performs many learned versions of such sliding calculations. Early outputs can respond to local shapes. Later layers combine them across wider regions and several channels. The values of its filters are learned from the training examples and the error the model is asked to reduce. [1, 5]  
想像你要找出心電圖的陡升處。先比較附近幾個數值，記下上升幅度，再往右移一點重複相同計算。卷積神經網路（CNN）會在滑動時執行許多這類從資料學得的計算。前層可回應局部形態，後層再將更廣區域與多個通道的輸出合併。濾波器的數值由訓練例以及模型要降低的錯誤目標決定。[1、5]

## 4. Scientific principles / 科學原理

**Intermediate level · undergraduate / 中階程度 · 大學**

The main ideas are local connections and weight sharing. A kernel sees only a small part of its input at a time. Reusing the same kernel makes it possible for a pattern to trigger a similar response at many positions. The corresponding outputs form a feature map. A nonlinear activation, such as ReLU (rectified linear unit), then acts on each response and supports learning compositions of patterns. Pooling summarizes a neighborhood, for instance by retaining its maximum or average. [1, 5]  
核心觀念是局部連接與共用權重。卷積核一次只看輸入的一小部分；重複使用同一卷積核，就可讓某種型態在不同位置觸發相似響應。對應的輸出組成特徵圖。接著，ReLU（整流線性單元）等非線性函數各自作用於響應，使多種型態得以組合。池化以鄰近區域的最大值或平均值等方式作摘要。[1、5]

One-dimensional convolution slides along time. A layer can mix the 12 ECG leads as input channels while sliding along time only. Two-dimensional convolution can slide along image height and width, or along the lead and time axes of a constructed tensor. In the latter case, nearby lead rows are a modeling choice. Their ordering does not give the grid the anatomical geometry of a photograph. [1, 5, 6]  
一維卷積沿時間滑動，也可在每個時點合併 12 個導程通道。二維卷積可沿影像高寬滑動，亦可沿導程－時間張量的兩個空間軸滑動。後者的導程相鄰順序是建模選擇，並不代表與照片一樣的解剖幾何。[1、5、6]

## 5. Mathematical foundations / 數學基礎

For one input channel, kernel length $k$, filter weights $w_j$ and bias $b$, the common deep-learning implementation computes $y_t=b+\sum_{j=0}^{k-1}w_jx_{t+j}$. This convention is cross-correlation because the kernel index is used in its listed order. Multiple channels add another sum over input channels. A two-dimensional version adds a sum over two kernel coordinates. [1]  
對單一輸入通道、長度 $k$、權重 $w_j$ 及偏置 $b$，深度學習中常以 $y_t=b+\sum_{j=0}^{k-1}w_jx_{t+j}$ 計算。依列出的卷積核順序讀取權重，故數學上是互相關。若有多個通道，再加總各輸入通道；二維版本則改為對兩個卷積核座標加總。[1]

With a fabricated trace $[0,2,8,3,1]$ and filter $[-1,0,1]$, the first full window gives $-1(0)+0(2)+1(8)=8$. The next windows give $3-2=1$ and $1-8=-7$. A ReLU would return $[8,1,0]$. A real model learns many filters. A large response in this demonstration simply means an upward change across the width of this chosen filter.  
以虛構波形 $[0,2,8,3,1]$ 與濾波器 $[-1,0,1]$ 為例，第一個完整視窗得 $-1(0)+0(2)+1(8)=8$。後兩窗分別為 $3-2=1$ 與 $1-8=-7$。通過 ReLU 會成為 $[8,1,0]$。真實模型會學多個濾波器；示範中的大響應只表示所選濾波器跨距內有較大的上升。

Let $L$ be input length, $p$ symmetric padding, $s$ stride and $d$ dilation. The effective kernel covers $d(k-1)+1$ samples. The output length is $\left\lfloor(L+2p-d(k-1)-1)/s\right\rfloor+1$. A length-7 kernel with stride 1, dilation 1 and padding 3 preserves 2,500 output positions. With stride 2 it has 1,250 positions. At 250 Hz the 7 samples cover 7 sample periods, with 24 ms between the first and last sample positions. [1]  
令 $L$ 為輸入長度、$p$ 為兩側對稱填補、$s$ 為步幅、$d$ 為膨脹係數；卷積核的有效涵蓋為 $d(k-1)+1$ 點。輸出長度為 $\left\lfloor(L+2p-d(k-1)-1)/s\right\rfloor+1$。長度 7、步幅 1、膨脹 1、填補 3 時，保留 2,500 個輸出時點；步幅 2 時為 1,250 點。250 Hz 下 7 點含 7 個樣本週期，第一點與最後一點相隔 24 毫秒。[1]

## 6. Detailed technical explanation / 詳細技術解說

**Advanced level · professional / 進階程度 · 專業**

The receptive field is the set of input positions that can affect an output. Start with length $r_0=1$ and jump $j_0=1$. A layer with kernel width $k$, dilation $d$ and stride $s$ gives $r_\mathrm{new}=r_\mathrm{old}+(k-1)d\,j_\mathrm{old}$ and $j_\mathrm{new}=j_\mathrm{old}s$. For two layers of width 3 with strides 2 and 1, the receptive field grows first to 3, then to 7. A filter near the input boundary may see padding as part of its field. [1, 5]  
感受野是可改變某一輸出的輸入位置集合。由長度 $r_0=1$、跳距 $j_0=1$ 開始。卷積核寬度 $k$、膨脹 $d$ 與步幅 $s$ 的一層滿足 $r_\mathrm{new}=r_\mathrm{old}+(k-1)d\,j_\mathrm{old}$、$j_\mathrm{new}=j_\mathrm{old}s$。若兩層寬度皆為 3，步幅依序 2 及 1，感受野先擴至 3，再擴至 7。靠近輸入邊緣時，濾波器的感受野可能包含填補區。[1、5]

| Design / 設計 | Key operation and reason / 核心運算與原因 | What to verify in ECG use / ECG 用途要核對什麼 |
|---|---|---|
| ResNet (residual network) / 殘差網路 | A block adds the input or a shape-adjusted shortcut to a learned branch, often written $y=F(x)+x$. It makes it convenient to learn a change to an existing representation. / 將輸入或形狀對齊的捷徑與學得的分支相加，如 $y=F(x)+x$，方便學習現有表示上的增量。 | Matching feature shapes, time resolution and the exact block design. / 核對特徵形狀、時間解析度及實際區塊設計。 [2] |
| Inception / Inception 多尺度架構 | Parallel branches use different filters or pooling, then concatenate channels. A $1\times1$ projection can shrink the input width before costlier branches. / 平行分支用不同大小濾波器或池化，再串接通道；$1\times1$ 投影可在進入昂貴分支前減少通道數。 | How each branch scale maps to time, lead spacing or pixel resolution. / 各分支尺度如何對應時間、導程間距或影像解析度。 [3] |
| Inception-ResNet / Inception 殘差架構 | Transforms a concatenated multi-branch output to the shortcut's width before addition. / 將串接後的多分支輸出轉至與捷徑相同寬度再相加。 | This background is useful for comparing multiscale transformations with residual updates. / 此背景可比較多尺度變換與殘差更新。 [4] |
| Xception / Xception 架構 | Depthwise filtering works channel by channel, then pointwise convolution mixes channels. The original paper develops a full image architecture around separable convolutions. / 深度卷積逐通道濾波，逐點卷積再混合通道；原論文以可分離卷積建立完整影像架構。 | Compare the actual backbone, initialization and input preprocessing, not just the family name. / 核對實際骨幹、初始化及輸入前處理。 [1, 5, 7] |

In a binary task, one logit $z$ gives a probability $p=\sigma(z)=1/(1+e^{-z})$. With binary label $y$, binary cross-entropy (BCE) is $-[y\log p+(1-y)\log(1-p)]$. For one label its logit derivative is $p-y$: $\mathrm{d}p/\mathrm{d}z=p(1-p)$ cancels the denominator in the probability derivative. If $z=1$ and $y=1$, then $p\approx0.731$ and $p-y\approx-0.269$, making gradient descent push that logit upward when taken as a freely adjustable scalar. A real system backpropagates this signal through all shared layers. N06 and N08 produced five sigmoid outputs. Several labels can be present for one ECG. [1, 6, 8]  
在二元任務中，一個 logit $z$ 透過 $p=\sigma(z)=1/(1+e^{-z})$ 轉成機率。二元標籤為 $y$ 時，二元交叉熵（BCE）為 $-[y\log p+(1-y)\log(1-p)]$。單一標籤對 logit 的導數是 $p-y$；因 $\mathrm{d}p/\mathrm{d}z=p(1-p)$ 與機率微分的分母抵銷。若 $z=1,y=1$，則 $p\approx0.731$、$p-y\approx-0.269$。當 logit 是可單獨調整的純量時，梯度下降使它增大；實際模型則將訊號透過共用網路層往回傳播。N06 與 N08 產生五個 sigmoid 輸出，同一 ECG 可具多個標籤。[1、6、8]

## 7. Illustrations and worked examples / 圖解與計算範例

This original teaching diagram shows two operations in one depthwise separable block. It abstracts away activation and batch normalization and does not show all layers of N11.  
以下為一個深度可分離區塊的原創教學圖解。略去活化及批次正規化，未呈現 N11 的所有層。

```mermaid
flowchart TB
  A["Input channels / 輸入通道"] --> B["One filter per channel / 每通道一個濾波器"]
  B --> C["Depthwise feature maps / 逐通道特徵圖"]
  C --> D["Pointwise channel mixing / 逐點混合通道"]
  D --> E["Output feature maps / 輸出特徵圖"]
```

Suppose a teaching 1D layer receives 12 channels and emits 32 with width 7. An ordinary dense convolution has $7\times12\times32=2{,}688$ weights. With one width-7 depthwise kernel per input, the first stage has $7\times12=84$ weights and the pointwise $1\times1$ mixer has $12\times32=384$, totaling 468. Both counts exclude biases. Fewer weights alone tell us little about end-to-end latency, which also depends on feature-map size and hardware. [1, 5]  
設教學用一維卷積層有 12 個輸入通道、32 個輸出通道，核寬 7。標準卷積的權重數為 $7\times12\times32=2{,}688$。若每輸入通道先有一個寬 7 的逐通道核，第一階段有 $7\times12=84$ 個權重；後續 $1\times1$ 混合有 $12\times32=384$ 個，共 468 個。兩者均不算偏置。端到端延遲還受特徵圖尺寸及硬體影響，不能只由權重個數判斷。[1、5]

```python
trace = [0, 2, 8, 3, 1]
kernel = [-1, 0, 1]
scores = []
for start in range(len(trace) - len(kernel) + 1):
    window = trace[start : start + len(kernel)]
    # Pair the sample and weight at each offset. / 將相同位移的樣本與權重配對。
    score = sum(sample * weight for sample, weight in zip(window, kernel))
    scores.append(score)
print(scores)  # [8, 1, -7]
```

## 8. Clinical relevance / 臨床相關性

A network can learn a predictive association from a visual or voltage feature. The target definition determines how that evidence is scored. ST/T change and conduction disturbance can overlap, and an output score is not by itself a diagnosis. Whether a model uses an expected clinical feature requires separate model-behavior tests and expert review. One feature may separate source data groups without transferring to new devices or settings. [6, 8, 10]  
網路可從影像或電壓特徵學到預測關聯，其證據如何計分取決於目標定義。ST／T 改變與傳導異常可並存，輸出分數本身不足以確立診斷。模型是否利用預期臨床特徵，需做模型行為檢驗以及專家複核。在來源資料能分群的特徵，可能無法移轉至新設備或場域。[6、8、10]

## 9. Engineering relevance / 工程相關性

A 1D waveform tensor retains numerical samples with known ordering. In an image tensor, time and voltage first appear as stroke positions on pixels. Image resize, clipping and per-lead scaling can change what remains visible. In RGB, the three input channels are color channels. After one convolution, a feature channel is a learned map rather than a named color or lead. Input channels, feature maps, parameters, multiply-add counts and actual memory bandwidth answer different engineering questions. [1, 6, 7]  
一維波形張量保留排序已知的數值樣本。影像張量先把時間及電壓轉成像素上的線條位置，縮放、截斷和逐導程尺度都會影響保留的形態。RGB 的三個輸入通道是色彩通道；經一次卷積後，輸出通道是學得的特徵圖，已不必然對應某一色彩或導程。輸入通道、特徵圖、參數數量、乘加次數及實際記憶體頻寬回答不同的工程問題。[1、6、7]

## 10. Connection to the thesis notebooks / 與論文筆記本的關聯

**Research level · postgraduate / 研究程度 · 研究生**

| Notebook / 筆記本 | Actual input and architecture / 實際輸入與架構 | Evidence scope / 證據範圍 |
|---|---|---|
| N06 | Waveform input, batch × 12 leads × 2,500 time samples. CompactResNet1D waveform baseline with train-only shared RMS. / 波形輸入為批次 × 12 導程 × 2,500 時點，CompactResNet1D 基準沿用僅訓練集估計的共用 RMS。 | Historical fold-10 comparison, with waveform provenance qualifications. / 歷史第 10 折比較，波形來源需保留限定。 [6, 8] |
| N08 | SpatialLeadTimeCNN, batch × 4 planes × 12 leads × 2,500 time samples. One signal plane and three coordinate planes encode the lead-view organization. / SpatialLeadTimeCNN，批次 × 4 平面 × 12 導程 × 2,500 時點；一個訊號平面及三個座標平面編碼導程視角配置。 | The N06–N08 result compares complete pipelines with different architectures, representations and input paths. / N06–N08 比較完整流程，架構、表示及輸入路徑皆有差異。 [6, 8] |
| N11 Candidate C | 384 × 512 RGB images, with luminance grayscale replicated to three channels for the control. Both used the timm legacy_xception backbone. / 384 × 512 RGB 影像；對照為亮度灰階複製成三通道。兩組皆使用 timm legacy_xception 骨幹。 | Frozen internal comparison; the exact original training-cache manifest is unresolved. / 凍結內部比較；原始訓練快取清冊身分待查。 [7, 8] |
| N16 | Six matched development arms shared a compact two-dimensional image CNN, with an auxiliary path available for numerical or demographic inputs. / 六組開發實驗共用精簡二維影像 CNN，並有可供數值或人口學輸入的輔助分支。 | Fold 9 was used for checkpoint selection and reporting. D3/D4 activate the auxiliary processing path. / 第 9 折用於選模及報告；D3／D4 啟用輔助處理分支。 [9] |

| Fixed lead color / 固定導程色彩 | Luminance gray from the same render / 同一影像轉換的亮度灰階 |
|---|---|
| ![Published Candidate C training ECG with colored leads / 已公開的 Candidate C 彩色導程訓練心電圖](../../../figures/notebook-outputs/n11-candidate-c-training-color.png) | ![Same Candidate C ECG in luminance gray / 同一心電圖的亮度灰階版](../../../figures/notebook-outputs/n11-candidate-c-training-luminance-gray.png) |

These are the existing published Candidate C training illustrations. The shared trace layout lets the reader inspect geometry, color and luminance. Amplitude scaling is per lead. Source PTB-XL v1.0.3, CC BY 4.0, with project rendering and figure attribution listed in the gallery. [7, 11]  
此為既有公開的 Candidate C 訓練圖。共用波形版型便於檢視幾何、色度及亮度，振幅則採逐導程縮放。來源 PTB-XL v1.0.3，採 CC BY 4.0；專案繪製及圖源詳見圖集。[7、11]

## 11. Limitations and misconceptions / 限制與常見誤解

| Common misconception / 常見誤解 | Correction / 校正觀念 |
|---|---|
| One learned filter detects a single named disease. / 每個濾波器都偵測一種特定疾病。 | A feature can contribute to several outputs and respond to signal or rendering patterns. / 一個特徵可供多個輸出使用，且可能回應訊號或繪圖型態。 |
| All variants of a named architecture are the same experimental model. / 同名架構的各版本都等於同一實驗模型。 | Record the actual implementation, shape, layers, initialization and preprocessing. / 記錄實際實作、形狀、各層、初始化及前處理。 |
| The lower parameter count predicts deployment speed. / 參數較少就能預測部署速度。 | Measure latency and resource use at the intended shape and hardware. / 在預定輸入形狀及硬體上量測延遲與資源。 |
| The Inception illustration records a thesis experiment. / Inception 示意圖就是本論文的實驗。 | The Inception and Inception-ResNet material explains related architectures. The table above identifies the evidenced training runs. / Inception 與 Inception-ResNet 屬相關架構背景；有證據的訓練實驗列於上表。 |

## 12. Chapter summary / 本章摘要

A CNN slides shared local weights, stacks nonlinear transformations and combines evidence over a receptive field. Channel definitions and the axes that a kernel traverses determine what “local” means. Architecture names explain design ideas. Thesis claims depend on the exact training systems, inputs and evaluation splits.  
CNN 滑動共用局部權重、堆疊非線性轉換，並於感受野內整合資訊。通道定義與卷積核移動的軸決定「局部」的意義。架構名稱可說明設計原理；論文結論依據實際訓練系統、輸入及評估切分。

## 13. Practice questions and answers / 練習題與解答

1. What does a pointwise layer do at one time position? A. Mix feature channels. B. Increase the sampling frequency. C. Directly measure an extra lead.  
   逐點卷積在同一時間位置的作用為何？A. 混合特徵通道。B. 提高取樣率。C. 實測額外導程。  
   **Answer / 解答** · A. A width-one kernel acts across channels at that position. / A。寬度為一的卷積核在同一位置跨通道運算。
2. How many weights are needed for a length-5 dense convolution with 4 input and 8 output channels and no bias? A. 20. B. 32. C. 160.  
   核長 5、4 個輸入、8 個輸出通道的標準卷積，不計偏置時有幾個權重？A. 20。B. 32。C. 160。  
   **Answer / 解答** · C. $5\times4\times8=160$. / C。$5\times4\times8=160$。
3. You compare N06 versus N08. Which feature has been isolated? A. The input number representation. B. The model architecture. C. The complete configured pipelines are the comparison.  
   比較 N06 與 N08 時，何者符合研究設計？A. 已單獨隔離數值表示法。B. 已單獨隔離模型架構。C. 比較的是各自設定的完整流程。  
   **Answer / 解答** · C. The experiment changed several parts together. / C。實驗同時改變多個環節。

## 14. Bilingual glossary / 雙語術語表

| Term / 術語 | Meaning / 意義 | Thesis example / 論文例 |
|---|---|---|
| CNN, convolutional neural network / 卷積神經網路 | A network using shared local filters to build features. / 用共用局部濾波器建立特徵的網路。 | N06 processes time series. / N06 處理時序。 |
| Kernel; receptive field / 卷積核；感受野 | Local weight array and the input span an output can depend on. / 局部權重陣列；某個輸出可能依賴的輸入範圍。 | Time samples in the N06 convolution stack. / N06 卷積堆疊的時間樣本。 |
| ReLU, rectified linear unit / 整流線性單元 | Nonlinear function $\max(0,x)$. / 非線性函數 $\max(0,x)$。 | May suppress a negative feature response. / 可能抑制負的特徵響應。 |
| Depthwise; pointwise / 逐通道卷積；逐點卷積 | Within-channel filtering followed by position-wise channel mixing in a separable block. / 在可分離區塊中先逐通道濾波，再於同位置混合通道。 | Xception family. / Xception 家族。 |
| Logit; BCE, binary cross-entropy / logit；二元交叉熵 | Input score to the sigmoid and a loss comparing probability with one binary label. / sigmoid 前的分數，以及一項比較機率與二元標籤的損失。 | Five output targets and training probability error. / 五項目標與訓練機率誤差。 |

## 15. Verified references and DOI links / 查核來源與 DOI

1. PyTorch. [Conv1d](https://docs.pytorch.org/docs/main/generated/torch.nn.Conv1d.html), [Conv2d](https://docs.pytorch.org/docs/main/generated/torch.nn.modules.conv.Conv2d.html) and [BCEWithLogitsLoss](https://docs.pytorch.org/docs/stable/generated/torch.nn.BCEWithLogitsLoss.html). / 官方運算規格。
2. He K, Zhang X, Ren S, Sun J. *Deep Residual Learning for Image Recognition*. CVPR 2016. [10.1109/CVPR.2016.90](https://doi.org/10.1109/CVPR.2016.90). / 原始架構論文全文。
3. Szegedy C et al. *Going Deeper With Convolutions*. CVPR 2015. [10.1109/CVPR.2015.7298594](https://doi.org/10.1109/CVPR.2015.7298594). / 原始 Inception 論文全文。
4. Szegedy C, Ioffe S, Vanhoucke V, Alemi AA. *Inception-v4, Inception-ResNet and the Impact of Residual Connections on Learning*. AAAI 2017. [10.1609/aaai.v31i1.11231](https://doi.org/10.1609/aaai.v31i1.11231). / 原始論文全文。
5. Chollet F. *Xception: Deep Learning with Depthwise Separable Convolutions*. CVPR 2017. [10.1109/CVPR.2017.195](https://doi.org/10.1109/CVPR.2017.195). / 原始論文及架構說明。
6. Strodthoff et al. *Deep Learning for ECG Analysis: Benchmarks and Insights from PTB-XL*. [10.1109/JBHI.2020.3022989](https://doi.org/10.1109/JBHI.2020.3022989) and [existing model guide / 模型導讀](../../technicians/05-models-and-representations.md).
7. [Candidate C model card / 模型卡](../../../candidate_c_model_card.md).
8. [N15 comparison / 證據整合](../../../notebook15_evidence.md) and [Micro-QC / 微型品管](../../../micro_qc_20261231.md).
9. [N16 development-validation / 開發驗證](../../../notebook16_physiological_coloring.md).
10. [N14 exploratory explainability / 先導可解釋性](../../../notebook14_xai.md).
11. [Notebook figure gallery and source attribution / 筆記本圖集與圖源](../../../notebook_figures.md) and [PTB-XL v1.0.3](https://doi.org/10.13026/kfzx-aw45).
