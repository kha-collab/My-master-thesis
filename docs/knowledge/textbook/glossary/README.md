# Alphabetical bilingual glossary / 雙語術語表（依英文字母）

[Textbook / 教材首頁](../README.md) · [Research terminology / 論文研究術語](../../literature/glossary.md)

These terms introduce the four Batch 1 chapters. Each chapter provides full expansions and practice in context.  
下列是首批四章的術語。各章另提供縮寫全名與脈絡練習。

| English | 繁體中文 | Meaning / 意義 | Study / 閱讀 |
|---|---|---|---|
| Action potential | 動作電位 | A transient change in membrane voltage produced by changing ionic currents. / 離子電流改變造成的短暫膜電位變化。 | [I.1](../01_anatomy_physiology/01-heart-cells-and-ecg.md) |
| ADC, analog-to-digital converter | 類比數位轉換器 | Records quantized values at sample instants. Voltage uses the value and its gain and baseline. / 在取樣時點記錄量化值；電壓由數值、增益及基線換算。 | [V.1](../05_signal_processing/01-sampling-filters-calibration.md) |
| Aliasing | 混疊 | Two signals become indistinguishable at the available sampling instants. / 不同訊號在既有取樣時點無法區分。 | [V.1](../05_signal_processing/01-sampling-filters-calibration.md) |
| AV node, atrioventricular node | 房室結 | Conduction structure that delays activation between atria and ventricles. / 在心房與心室之間延遲電氣活化的傳導構造。 | [I.1](../01_anatomy_physiology/01-heart-cells-and-ecg.md) |
| BCE, binary cross-entropy | 二元交叉熵 | A loss comparing predicted probabilities with true binary values. / 比較預測機率與真實二元值的損失函數。 | [VIII.1](../08_deep_learning_architectures/01-convolutional-networks-for-ecg.md) |
| Byte identity | 位元組一致 | Two artifacts contain the same ordered bytes under the comparison scope. / 兩項產物做指定範圍比較時，包含相同順序的位元組。 | [XI.1](../11_reproducibility_security/01-fingerprints-and-reproducibility.md) |
| Calibration, physical voltage | 實體電壓校準 | Associating electronic measurements with a reference in volts or millivolts. / 將電子量測對到以伏特或毫伏表示的參考。 | [V.1](../05_signal_processing/01-sampling-filters-calibration.md) |
| Calibration, probability | 機率校準 | Comparing predicted probabilities with observed frequencies for an endpoint. / 以特定終點比較預測機率與觀測事件頻率。 | [V.1](../05_signal_processing/01-sampling-filters-calibration.md) |
| Chain of custody | 證據保管及追溯紀錄 | A traceable record of custody, transfer and use of a specified artifact. / 可追查指定產物由誰保管、轉移及使用的記錄。 | [XI.1](../11_reproducibility_security/01-fingerprints-and-reproducibility.md) |
| Clipping | 截幅；截斷 | Values above or below an allowed range become limited at the boundaries. / 超出容許範圍的數值被限制在邊界。 | [V.1](../05_signal_processing/01-sampling-filters-calibration.md) |
| CNN, convolutional neural network | 卷積神經網路 | A network that learns shared local weights to produce feature maps. / 以共用局部權重學習並產生特徵圖的網路。 | [VIII.1](../08_deep_learning_architectures/01-convolutional-networks-for-ecg.md) |
| Dilation | 膨脹係數 | The spacing between the input positions that a kernel weights. / 卷積核相鄰權重所取用輸入位置的間距。 | [VIII.1](../08_deep_learning_architectures/01-convolutional-networks-for-ecg.md) |
| ECG, electrocardiogram | 心電圖 | A time record of voltage differences viewed through leads. / 由導程觀察電位差隨時間變化的記錄。 | [I.1](../01_anatomy_physiology/01-heart-cells-and-ecg.md) |
| Fiducial point | 特徵點 | A waveform landmark such as P onset, R peak or T offset. / 波形的定位點，例如 P 起點、R 波峰或 T 終點。 | [I.1](../01_anatomy_physiology/01-heart-cells-and-ecg.md) |
| Gain | 增益 | Scale factor. In a WFDB header it can be stored as digital counts per physical unit. / 尺度係數；WFDB 標頭可表為每實體單位的數位計數。 | [V.1](../05_signal_processing/01-sampling-filters-calibration.md) |
| GHK, Goldman–Hodgkin–Katz equation | Goldman–Hodgkin–Katz 方程式 | Relates membrane voltage to ion concentrations and permeabilities in a constant-field model. / 以恆定電場模型將膜電位與離子濃度、通透性連結。 | [I.1](../01_anatomy_physiology/01-heart-cells-and-ecg.md) |
| Intercalated disc | 介在盤 | A structure joining cardiac muscle cells mechanically and electrically. / 提供心肌細胞間機械與電氣連結之構造。 | [I.1](../01_anatomy_physiology/01-heart-cells-and-ecg.md) |
| J point | J 點 | The transition between the end of QRS and the start of the ST segment. / QRS 波群終點與 ST 節段起始之交界。 | [I.1](../01_anatomy_physiology/01-heart-cells-and-ecg.md) |
| Kernel | 卷積核 | A small array of weights used repeatedly across input positions. / 在不同輸入位置重複使用的小權重陣列。 | [VIII.1](../08_deep_learning_architectures/01-convolutional-networks-for-ecg.md) |
| Logit | logit；對數勝算分數 | The input to the sigmoid, which maps it to a binary probability. / sigmoid 的輸入分數，經轉換得到二元機率。 | [VIII.1](../08_deep_learning_architectures/01-convolutional-networks-for-ecg.md) |
| Manifest | 清冊 | An inventory recording artifacts and their versions, expected fingerprints and roles. / 登錄產物、版本、預期指紋與角色的清單。 | [XI.1](../11_reproducibility_security/01-fingerprints-and-reproducibility.md) |
| Nernst potential | 能斯特電位 | Voltage at which a single ion's electrical and chemical forces balance. / 單一離子的電力與化學驅力恰好平衡的電位。 | [I.1](../01_anatomy_physiology/01-heart-cells-and-ecg.md) |
| Nyquist frequency | 奈奎斯特頻率 | Half of the sampling frequency. / 取樣頻率的一半。 | [V.1](../05_signal_processing/01-sampling-filters-calibration.md) |
| Pointwise convolution | 逐點卷積 | A kernel with spatial size one that can mix channels at each position. / 空間大小為一的卷積核，可在各位置混合通道。 | [VIII.1](../08_deep_learning_architectures/01-convolutional-networks-for-ecg.md) |
| Quantization | 量化 | Representing a continuum of values by a finite set of levels. / 以有限級距表示連續數值。 | [V.1](../05_signal_processing/01-sampling-filters-calibration.md) |
| Receptive field | 感受野 | The input region that can affect a specified feature map position. / 可影響某一特徵圖位置的輸入區域。 | [VIII.1](../08_deep_learning_architectures/01-convolutional-networks-for-ecg.md) |
| RMS, root mean square | 均方根 | The square root of the average of squared values. / 將各數值平方取平均後再開根號。 | [V.1](../05_signal_processing/01-sampling-filters-calibration.md) |
| SA node, sinoatrial node | 竇房結 | Primary pacemaker structure in sinus rhythm. / 竇性心律的主要節律起始構造。 | [I.1](../01_anatomy_physiology/01-heart-cells-and-ecg.md) |
| SHA-256 | 256 位元安全雜湊演算法 | The standardized hash that produces a 256-bit digest from bytes. / 以位元組為輸入並輸出 256 位元摘要的標準雜湊。 | [XI.1](../11_reproducibility_security/01-fingerprints-and-reproducibility.md) |
| Stride | 步幅 | Distance the convolution window moves per output position. / 相鄰卷積視窗之間的移動距離。 | [VIII.1](../08_deep_learning_architectures/01-convolutional-networks-for-ecg.md) |
| Tolerance | 容許誤差 | A threshold set before checking whether a specified numerical difference is acceptable. / 評估某項數值差是否可接受前所設定的界值。 | [XI.1](../11_reproducibility_security/01-fingerprints-and-reproducibility.md) |
| WFDB, Waveform Database | 波形資料系統 | Formats and tools for waveforms, calibration metadata and annotations. / 處理波形、校準中繼資料及標註的格式與工具。 | [V.1](../05_signal_processing/01-sampling-filters-calibration.md) |
| Zero-phase filtering | 零相位濾波 | Offline filtering arrangement used here to cancel phase shifts inside the segment, with separate edge behavior. / 此處為離線濾波安排，可抵銷區段內相位偏移；邊界表現須另檢視。 | [V.1](../05_signal_processing/01-sampling-filters-calibration.md) |

[Verified sources / 查核來源](../references.md)
