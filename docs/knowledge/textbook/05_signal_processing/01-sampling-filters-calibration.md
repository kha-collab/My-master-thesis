# V.1 Sampling, filtering and voltage calibration / 取樣、濾波與電壓校準

[Textbook / 教材首頁](../README.md) · [Heart physiology / 心臟生理](../01_anatomy_physiology/01-heart-cells-and-ecg.md) · [CNN next / 下一課](../08_deep_learning_architectures/01-convolutional-networks-for-ecg.md)

## 1. Learning objectives / 學習目標

Convert analog-to-digital counts to voltage and find a frequency that aliases at a given sampling rate. Explain high-pass, low-pass, notch and zero-phase filtering. Trace the historical thesis pipeline, and explain the difference between a sampled calibration finding and a numerical reproduction.  
將類比數位轉換計數換成電壓，並算出在指定取樣率下出現混疊的頻率。說明高通、低通、陷波及零相位濾波。追蹤論文的歷史前處理，並區分抽樣電壓校準發現與數值重現。

## 2. Required background / 先備知識

You need to read axes, divide numbers and understand that voltage is a potential difference. The advanced illustrated derivations use trigonometry and a few summation symbols. The bedside meaning of the ECG components is introduced in the preceding physiology chapter.  
需能讀取座標、做除法，以及了解電壓是電位差。進階圖解會用三角函數與加總符號。心電圖各構件的臨床意義見前一課。

## 3. Beginner explanation / 初學者解說

**Foundation level · high school / 基礎程度 · 高中**

An electrode measures potential at a contact. The ECG front end combines contacts to form leads, amplifies their small voltage differences, and records numbers at repeated instants. One reading represents a rounded voltage level. Many readings in a row show how that voltage changed. The height of a vertical line on a screen depends on how the device or program chose to scale it. [1, 2]  
電極在接觸點量到電位。心電圖類比前端將接觸點組合成導程，放大微小電位差，再每隔一段固定時間記錄數字。一筆數字代表經量化的電壓，多筆連續數字才顯示其隨時間變化。螢幕上線條的垂直高度取決於裝置或程式如何設定比例。[1、2]

A filter changes which patterns pass through. Removing slow variation can help stabilize the baseline. Rejecting a narrow frequency can suppress periodic interference. A low-pass filter can limit rapid variation before using fewer samples per second. Some of the heart's own signal lives in each of those frequency ranges, so the choice changes the evidence that reaches the model. [1, 3, 4]  
濾波器會改變不同變化模式的通過程度。抑制緩慢變動有助穩定基線；抑制狹窄頻帶可降低週期性干擾；改用較少每秒樣本之前，可透過低通限制過快變化。心臟訊號本身也分布於各頻帶，因此濾波選擇會影響模型看到的證據。[1、3、4]

## 4. Scientific principles / 科學原理

**Intermediate level · undergraduate / 中階程度 · 大學**

At a sampling frequency of $f_s$, sample instants are separated by $T_s=1/f_s$. The ideal sampling theorem describes recovery when a signal is band-limited and sampled at greater than twice its highest frequency. Real devices use analog anti-alias filtering before acquisition and band-limiting before reducing an already recorded sample rate. Frequencies that alias after sampling cannot be separated by later filtering alone. [1, 3, 4]  
取樣率為 $f_s$ 時，取樣點之間相距 $T_s=1/f_s$。理想取樣定理敘述帶限訊號在取樣率大於最高頻率兩倍時的重建。實際裝置在擷取前做類比抗混疊濾波，已擷取資料在降取樣率前同樣要限制頻帶。頻率若已於取樣後混疊，單靠後續濾波無法分離。[1、3、4]

Voltage resolution is distinct from time resolution. A high sample rate shortens the time between measurements. Finer quantization reduces the voltage spacing between representable levels. At either extreme of an ADC input range, further changes can be clipped. A renderer can also clip when turning a numeric waveform into pixels, even if the stored samples are available. [1, 2, 6]  
電壓解析度與時間解析度不同。取樣率提高可縮短量測間隔；量化更細可縮小可表示的電壓級距。當類比數位轉換器超出輸入範圍時，後續變動會被截斷。即使原始數值仍在，畫圖將波形轉為像素時也可能截斷。[1、2、6]

## 5. Mathematical foundations / 數學基礎

Let $d$ be a stored analog-to-digital converter (ADC) count. Let $b$ be the count corresponding to zero physical units, and $g$ the gain in counts per millivolt. With compatible units, the WFDB header convention gives $v=(d-b)/g$. An offset changes the baseline. A gain changes the difference between samples. If $g$ is 1,000 counts/mV, one count represents 0.001 mV in this mapping. [2]  
令 $d$ 為類比數位轉換器（ADC）儲存的計數，$b$ 為對應零實體單位的計數，$g$ 為每毫伏的計數增益。單位相容時，WFDB 標頭依 $v=(d-b)/g$ 換算。偏移會改變基線，增益則影響樣本間的電壓差。若 $g$ 為 1,000 計數／mV，則此映射中每計數等於 0.001 mV。[2]

The frequency description of a discrete signal can be computed by its discrete Fourier transform (DFT)  
離散訊號的頻率描述可用離散傅立葉轉換（DFT）計算

$$
X[k]=\sum_{n=0}^{N-1}x[n]\,e^{-2\pi i kn/N}.
$$

For $N$ equally spaced samples the bin spacing is $f_s/N$. The fast Fourier transform (FFT) is an efficient family of algorithms that return those DFT values. A finite window and its boundaries matter when interpreting the bin heights. For example, 2,500 samples at 250 Hz give bins 0.1 Hz apart. This is a spacing of analysis bins, not promised accuracy for a frequency measurement. [3, 5]  
對 $N$ 個等距樣本，頻率格間距為 $f_s/N$。快速傅立葉轉換（FFT）是一類有效率地求出 DFT 數值的方法。解讀各格的幅度時，有限長度的觀察窗及其邊界都會影響結果。例如 250 Hz 的 2,500 點資料，頻率格相隔 0.1 Hz。這是分析頻率格的間距，不能保證實際量測頻率的精確度。[3、5]

For a linear time-invariant filter, the impulse response $h[k]$ describes how the system reacts to a single pulse. Its convolution with an input is $y[n]=\sum_k h[k]x[n-k]$. In frequency terms filtering multiplies the signal spectrum by the filter's frequency response. As a simple example, a two-sample average $y[n]=(x[n]+x[n-1])/2$ passes a constant input but cancels an alternating $+1,-1,+1,-1$ input away from the edge. [3–5]  
在線性時不變濾波器中，脈衝響應 $h[k]$ 表示系統如何對單一脈衝做出反應。與輸入卷積為 $y[n]=\sum_k h[k]x[n-k]$；在頻域可理解為將訊號頻譜乘以濾波器的頻率響應。以兩點平均 $y[n]=(x[n]+x[n-1])/2$ 為例，固定值可通過，而交替 $+1,-1,+1,-1$ 的輸入在遠離邊界處會被抵銷。[3–5]

## 6. Detailed technical explanation / 詳細技術解說

**Advanced level · professional / 進階程度 · 專業**

The frozen protocol uses the following design and ordering. The nominal physical scale of historical arrays has separate provenance in the QC reports. The 500 Hz to 250 Hz change is a ratio of 1/2 and retains 2,500 samples per lead over ten seconds. [6, 7]  
凍結流程採下列設計與順序。歷史陣列的名目電壓尺度須另依品管追溯。由 500 Hz 轉至 250 Hz 的比例為 1／2，十秒內每導程保留 2,500 點。[6、7]

| Recorded step / 記錄步驟 | Purpose and trade-off / 目的及取捨 |
|---|---|
| 0.5 Hz high-pass Butterworth, order 2 / 0.5 Hz 二階 Butterworth 高通 | Reduces gradual baseline changes. Slow morphology, including ST context, can also be affected. / 降低緩慢基線變化，也可能影響包含 ST 脈絡的低頻形態。 |
| 100 Hz low-pass Butterworth, order 4 / 100 Hz 四階 Butterworth 低通 | Attenuates higher-frequency content ahead of downsampling. Cutoff is part of a gradual response, so QRS details and other fast components can change. / 降低降取樣前的高頻成分；截止頻率位於漸變響應內，QRS 細節及其他快速變化也可能受影響。 |
| 50 Hz notch, quality factor 30 / 50 Hz 陷波，品質因數 30 | Removes a narrow band around recorded mains rejection frequency. For the single-pass design, $f_0/Q\approx1.67$ Hz is the nominal −3 dB bandwidth. / 抑制記錄中電源頻率附近的狹帶。單次濾波設計的名目 −3 dB 頻寬為 $f_0/Q\approx1.67$ Hz。 |
| Polyphase resampling 500 → 250 Hz / 500 → 250 Hz 多相重取樣 | Uses low-pass filtering in the resampling stage and changes the sample grid efficiently. A naïve pick-every-second-sample operation can alias out-of-band components. / 重取樣時經低通並有效更改取樣網格；直接每隔一點取值可能使頻帶外訊號混疊。 |

A single-pass Butterworth design has a smooth passband and is specified by order and cutoff. Forward–backward filtering reverses the direction on the second pass, which cancels ordinary phase delay in the interior of the segment while squaring the magnitude response. Padding and startup handling still affect the ends. Zero phase is an offline property here. A wearable streaming implementation needs a causal design with its own measured delay and passband. [3, 4]  
單次 Butterworth 設計的通帶平滑，由階數與截止頻率定義。前後向濾波第二次反向執行，可抵銷區段內通常的相位延遲，但會使幅度響應平方。兩端仍會受補值與起始狀態影響。此處零相位屬離線處理；穿戴式串流要有因果式設計，並另量測延遲與通帶。[3、4]

The root mean square (RMS) of samples is $\sqrt{\frac1N\sum x_n^2}$. For $[1,-1,2,-2]$ it is $\sqrt{10/4}=1.5811$. This statistic describes scale and can be used as a divisor. If all values and the recomputed RMS are multiplied by the same positive factor, ideal normalized values agree. If the same frozen RMS is reused on a different numerical input scale, the difference can persist. Also distinguish one training-wide divisor from a per-lead display range. [6, 7]  
樣本均方根（RMS）為 $\sqrt{\frac1N\sum x_n^2}$。對 $[1,-1,2,-2]$ 而言，RMS 為 $\sqrt{10/4}=1.5811$。此統計量描述尺度，可用作除數。若所有數值及其重算 RMS 都乘同一正係數，理想正規化數值相同；若對另一個尺度的資料直接沿用同一凍結 RMS，尺度差異可能保留。全訓練集共用的除數也有別於逐導程顯示範圍。[6、7]

## 7. Illustrations and worked examples / 圖解與計算範例

**Aliasing / 混疊。** At 250 Hz the Nyquist frequency is 125 Hz. A 160 Hz cosine sampled at $n/250$ produces the same sample values as a 90 Hz cosine with zero starting phase, because $160=250-90$ and cosine is even and periodic. The continuous curves differ between sample points.  
250 Hz 的奈奎斯特頻率為 125 Hz。160 Hz 餘弦波若於 $n/250$ 取樣，會得到與零起始相位 90 Hz 餘弦波相同的樣本值，因為 $160=250-90$，且餘弦具有偶對稱及週期性。兩條連續曲線在取樣點之間各不相同。

![Fabricated 160 Hz and 90 Hz signals share black sample points at 250 Hz / 虛構 160 Hz 與 90 Hz 訊號在 250 Hz 取樣時共用黑色樣本點](../figures/aliasing-250hz.png)

**Fivefold example / 五倍差異範例。** With $d=500$ counts and $b=0$, $g=1{,}000$ gives 0.50 mV and $g=200$ gives 2.50 mV. A displayed upper limit of +2 mV would crop the 2.50 mV value. This figure is generated from invented counts, with the two gain values chosen to illustrate the recorded N13H arithmetic. It is not a tracing from an audit record. [2, 7]  
取 $d=500$ 計數、$b=0$，$g=1{,}000$ 時得到 0.50 mV，$g=200$ 時得到 2.50 mV。若顯示上限為 +2 mV，2.50 mV 會被截斷。圖中的數位計數為虛構資料，增益值用於示範 N13H 所記錄的換算，並非稽核心電圖。[2、7]

![Fabricated counts and their two decoded voltage scales / 虛構計數及兩種電壓換算尺度](../figures/gain-and-counts.png)

Run the [teaching script / 教學程式](../examples/learning_lab.py) to reproduce the two arithmetic examples and aliasing comparison using only Python's standard library.  
可執行教學程式重算換算及混疊比較；只需 Python 標準函式庫。

## 8. Clinical relevance / 臨床相關性

Physical voltage calibration determines whether an amplitude can be interpreted in millivolts, using a known unit, gain and baseline. Clinical interpretation also depends on the lead, recording quality, timing and morphology. Probability calibration instead asks whether, among comparable examples assigned a risk near 0.2, the event rate approaches 0.2. A voltage conversion and a classifier's probability calibration have different reference quantities. [1, 2, 8]  
實體電壓校準要確認單位、增益與基線，才能以毫伏解讀振幅。臨床判讀還需考量導程、記錄品質、時序及形態。機率校準則問：在預測風險約 0.2 的可比案例中，事件比例是否也接近 0.2。電壓換算及分類器的機率校準有各自的參考量。[1、2、8]

## 9. Engineering relevance / 工程相關性

A lead-wise percentile display maps amplitudes into an adaptive range, as in Candidate C. For endpoints $\ell,u$, $z=(x-\ell)/(u-\ell)$ is unchanged in exact arithmetic when $x,\ell,u$ are all multiplied by the same positive number. Integer rounding, clipping, range checks, baseline offsets and rendering can still change actual images and probabilities. Fixed display ranges do not generally have the ideal cancellation property. [7, 9]  
Candidate C 的逐導程百分位繪圖把振幅映至自適應範圍。令兩端點為 $\ell,u$，若 $x,\ell,u$ 都乘以同一正數，$z=(x-\ell)/(u-\ell)$ 在精確算術下不變。整數捨入、截斷、範圍檢查、基線偏移及渲染仍可改變實際影像與預測機率。固定顯示範圍通常無此理想抵銷性質。[7、9]

## 10. Connection to the thesis notebooks / 與論文筆記本的關聯

**Research level · postgraduate / 研究程度 · 研究生**

- **N03 / N05 / N06.** N03 used WFDB physical decoding, and N05 recovered metadata specifies a separate digital/1,000 pathway. N06 loaded the historical NPY and used one training-only RMS fit on 17,083 ECGs, recorded as 0.2066801650809059 in the historical nominal scale. N08 loaded an NPZ path and reused the scale. The original complete N06 input array and the exact historical N08 chunks have unresolved identity limitations. [6, 7]  
  **N03／N05／N06。** N03 使用 WFDB 實體量解碼；N05 復原的設定另載數位值除以 1,000。N06 讀取歷史 NPY，在 17,083 筆訓練心電圖上估計共用 RMS，記錄為歷史名目尺度 0.2066801650809059。N08 讀取 NPZ 路徑並沿用該尺度。完整歷史 N06 陣列與 N08 實際分塊的身分仍有限制。[6、7]
- **N13H and Micro-QC 01–02.** N13H found agreement of digital counts in 40 sampled training records against the official source using eight direct comparisons and 32 canonical digital fingerprint comparisons. With zero baseline, local gain 200 versus official gain 1,000 produced a fivefold conversion difference for nonzero counts in those records. A separate Micro-QC check on 16 official training records matched 480,000 float32 output values exactly against surviving N03 evidence. N05 was recovered at metadata level, including 44/44 chunk names and sizes. These scopes answer different questions. [7, 10]  
  **N13H 與微型品管 01–02。** N13H 對 40 筆訓練樣本核對官方數位計數，八筆直接比較、32 筆標準化數位指紋比較皆相符。基線為零時，本地增益 200 與官方 1,000 在這些樣本的非零計數產生五倍換算差。另一項微型品管採 16 筆官方訓練資料對現存 N03 產物核對，480,000 個 float32 值完全相符。N05 復原的是中繼資料層級，包含 44／44 個分塊名稱及大小。各稽核範圍回答不同問題。[7、10]
- **N12.** A linear posterior projection from eight measured standard leads scales by the same factor if every input is uniformly rescaled before the transform. This algebra explains the conditional divide-by-five scenario in the QC notes. The actual historical inputs, physical voltage and clinical agreement with measured V7–V9 require evidence. The historical review flags describe the historical array. [7, 10]  
  **N12。** 若在轉換前將八個實測標準導程輸入全部乘同一係數，線性後壁投影也會等比例改變。此代數性質說明品管文件中的條件式除以五情境。實際歷史輸入、實體電壓及與實測 V7–V9 的臨床一致性均需相應證據。原振幅標記描述的是歷史陣列。[7、10]

## 11. Limitations and misconceptions / 限制與常見誤解

| Claim to check / 待檢查敘述 | Correct interpretation / 正確解讀 |
|---|---|
| An identical digital count determines the same physical voltage. / 數位計數一樣，實體電壓就一定相同。 | Interpret the baseline, gain and unit too. / 同時解讀基線、增益與單位。 |
| A reproduced model score settles the input scale. / 重現模型分數就確定輸入尺度。 | Score reproduction describes the specified data and computation. Verify physical units against source evidence. / 分數重現描述指定資料與計算；實體單位須對照來源。 |
| Correcting a renderer's line height would fix all old experiments. / 校正繪圖線條高度就會修正所有歷史實驗。 | The data path includes decoding, filtering, normalization, rasterization and model selection. Each dependency has its own checks. / 資料路徑包含解碼、濾波、正規化、柵格化與選模，各有獨立查核。 |
| Georgia uses the same fivefold finding. / Georgia 適用同一個五倍發現。 | Georgia header reconciliation is a separate audit involving the legacy 4,880 and official 1,000 counts/mV conventions. External inference remains on HOLD. / Georgia 標頭核對是獨立稽核，涉及舊版 4,880 與官方 1,000 計數／mV；外部推論維持暫緩。 [7] |

## 12. Chapter summary / 本章摘要

Sampling determines when the measurements were taken. Gain and baseline determine how to interpret counts as voltage. Filtering and rendering affect what morphology remains visible. The thesis uses a documented historical pipeline, and its latest audit assigns different confidence to different steps and sampled artifacts.  
取樣決定何時量測。增益與基線決定如何把計數解讀成電壓。濾波及繪圖影響可見的形態資訊。論文採文件化的歷史流程，最新稽核對各環節及樣本產物分別界定證據強度。

## 13. Practice questions and answers / 練習題與解答

1. At 500 Hz, how many raw sample periods occur in 10 seconds? A. 500. B. 2,500. C. 5,000.  
   500 Hz 下，10 秒含多少原始樣本週期？A. 500。B. 2,500。C. 5,000。  
   **Answer / 解答** · C. $500\times10=5{,}000$. The 250 Hz branch uses 2,500. / C。$500\times10=5{,}000$，250 Hz 分支則有 2,500 點。
2. What voltage does $d=230$, $b=30$, $g=200$ counts/mV yield? A. 1.00 mV. B. 1.15 mV. C. 0.20 mV.  
   $d=230$、$b=30$、$g=200$ 計數／mV 得何電壓？A. 1.00 mV。B. 1.15 mV。C. 0.20 mV。  
   **Answer / 解答** · A. Subtract baseline first, then divide by gain to get $(230-30)/200=1.00$. / A。先扣基線再除增益，$(230-30)/200=1.00$。
3. Which question can the 16-sample exact reconstruction answer? A. Which version of every original training array was read? B. Did the sampled surviving data agree with the reproduced values? C. Were posterior lead voltages clinically accurate?  
   16 筆的完全重建可回答何問題？A. 每份原訓練陣列讀取了哪個版本？B. 存留抽樣資料與重建值是否一致？C. 後壁導程電壓是否有臨床準確度？  
   **Answer / 解答** · B. A census of input artifacts and a measured posterior reference would address A and C. / B。A 需完整資料產物身分，C 需實測後壁參考。

## 14. Bilingual glossary / 雙語術語表

| Term / 術語 | Meaning / 意義 | Example and thesis use / 範例與論文用途 |
|---|---|---|
| ADC, analog-to-digital converter / 類比數位轉換器 | Records quantized numeric levels at chosen times. / 在指定時間記錄量化的數值。 | Interpret WFDB counts and physical voltage. / 用於 WFDB 計數及實體電壓的解讀。 |
| Aliasing / 混疊 | Distinct frequencies produce the same sampled pattern. / 不同頻率產生相同取樣型態。 | 160/90 Hz at 250 Hz in the fabricated example. / 250 Hz 取樣下的虛構 160／90 Hz 範例。 |
| DFT; FFT / 離散傅立葉轉換；快速傅立葉轉換 | Fourier analysis values, and efficient algorithms to obtain them. / 傅立葉分析的離散結果，以及有效計算該結果的方法。 | Examine periodic interference or filter responses. / 檢視周期干擾及濾波響應。 |
| Calibration; RMS / 校準；均方根 | Converting to a reference scale, and a statistic of signal magnitude. / 前者連到參考單位，後者為訊號大小統計量。 | Counts/mV and N06 training RMS answer separate questions. / 計數／mV 與 N06 訓練 RMS 回答不同問題。 |

## 15. Verified references and DOI links / 查核來源與 DOI

1. Kligfield et al. AHA/ACCF/HRS ECG technology statement. [10.1161/CIRCULATIONAHA.106.180200](https://doi.org/10.1161/CIRCULATIONAHA.106.180200). / 查核相關全文。
2. PhysioNet/WFDB. [Header specification](https://wfdb.io/spec/header-files.html). / 官方規範，查核 ADC 增益與基線。
3. SciPy. [Butterworth filter](https://docs.scipy.org/doc/scipy/reference/generated/scipy.signal.butter.html), [notch](https://docs.scipy.org/doc/scipy/reference/generated/scipy.signal.iirnotch.html) and [forward–backward filtering](https://docs.scipy.org/doc/scipy/reference/generated/scipy.signal.filtfilt.html). / 官方實作文件。
4. SciPy. [Polyphase resampling](https://docs.scipy.org/doc/scipy/reference/generated/scipy.signal.resample_poly.html). / 官方多相重取樣文件。
5. NumPy. [Discrete Fourier transform and FFT](https://numpy.org/doc/stable/reference/routines.fft.html). / 官方 DFT 與 FFT 文件。
6. [Frozen preprocessing record / 凍結前處理](../../../preprocessing.md) and PTB-XL v1.0.3 [10.13026/kfzx-aw45](https://doi.org/10.13026/kfzx-aw45).
7. [Calibration dependency matrix / 校準相依矩陣](../../../calibration_provenance_qc.md) and [N13H / 品管登錄](../../../notebook13h_post_qc_release_gates.md).
8. Van Calster et al. Calibration in prediction. [10.1186/s12916-019-1466-7](https://doi.org/10.1186/s12916-019-1466-7). / 查核校準觀點全文。
9. [Candidate C model card / 模型卡](../../../candidate_c_model_card.md).
10. [Micro-QC 01–07 / 微型品管](../../../micro_qc_20261231.md) and [N12 posterior-waveform QC / 後壁波形品管](../../../notebook12_qc.md).
