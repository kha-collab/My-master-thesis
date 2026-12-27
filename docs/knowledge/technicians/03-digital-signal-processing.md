# 3. Digital signal processing / 數位訊號處理

[Chapter 2 / 第二章](02-electrodes-and-acquisition.md) · [Technical contents / 技術目錄](README.md) · [Chapter 4 / 第四章](04-ptb-xl-data-and-labels.md)

## Sample rate, bandwidth and aliasing / 取樣率、頻寬與混疊

At source sample rate $f_s=500$ Hz, successive samples are 2 ms apart. Ten seconds gives 5,000 time points per lead, with sample times $0$ through $4,999/500=9.998$ s when the first sample is at zero. At 250 Hz, sample spacing is 4 ms, the Nyquist frequency is 125 Hz and the last of 2,500 samples is at 9.996 s. Use the sample rate supplied by the file and validate exact length before applying temporal windows. [1–3]  
來源取樣率 $f_s=500$ Hz 時，樣本間隔為 2 毫秒。以首點時間為零，十秒資料每導程有 5,000 點，時間從 $0$ 到 $4,999/500=9.998$ 秒。降為 250 Hz 後，樣本間隔是 4 毫秒，奈奎斯特頻率為 125 Hz，第 2,500 點在 9.996 秒。時間窗處理前，應採用檔案所載的取樣率並核對長度。[1–3]

Frequencies above the new Nyquist frequency can fold into the retained band when a signal is downsampled. For a real sinusoid sampled at 250 Hz, 180 Hz is indistinguishable from a 70-Hz sinusoid with appropriate phase. Once this alias is in the sample stream, a later low-pass filter cannot identify its original frequency from the samples alone. Analog acquisition needs band limitation before ADC sampling, and digital decimation needs anti-alias protection before keeping fewer samples. [1,3]  
降低取樣率時，高於新奈奎斯特頻率的成分可折回保留頻帶。以 250 Hz 取樣時，180 Hz 的實值正弦訊號可與相位適配的 70 Hz 訊號得到相同取樣值。混疊一旦出現在樣本串流中，後續低通濾波無法僅從樣本認出它的原始頻率。類比擷取需在 ADC 取樣前限制頻帶，數位降取樣也需先抗混疊再保留較少樣本。[1,3]

![A 180 Hz oscillation and a 70 Hz alias sharing samples at 250 Hz / 180 Hz 振盪與 70 Hz 混疊在 250 Hz 時具有相同樣本](sampling-aliasing.svg)

*Figure 1. Synthetic sinusoids. The markers fall on both waveforms at sample instants. Frequencies here illustrate sampling arithmetic. [1,3]*  
*圖 1。合成正弦訊號。每個取樣時點的標記都同時落在兩條曲線上，頻率用於示範取樣原理。[1,3]*

Notebook 3 adds two recorded-signal examples. One compares 500, 250 and 100 Hz Lead II waveforms. The other adds synthetic baseline drift before comparing recovery methods. [Notebook preprocessing figures / 筆記本前處理圖](../../notebook_figures.md#signal-preprocessing--訊號前處理)  
第 3 號筆記本另提供兩個實測訊號範例。一圖比較 500、250 及 100 Hz 的導程 II 波形，另一圖加入合成基線漂移後比較各種恢復方式。[筆記本前處理圖](../../notebook_figures.md#signal-preprocessing--訊號前處理)

## The frozen PTB-XL preprocessing sequence / PTB-XL 凍結前處理順序

| Stage / 階段 | Recorded implementation / 已記錄實作 | Main effect and QC item / 主要作用與品管項目 |
|---|---|---|
| Decode and align / 解碼與對齊 | Native 500 Hz physical mV, canonical lead order I, II, III, aVR, aVL, aVF, V1–V6. / 原生 500 Hz、物理單位 mV、標準導程順序。 | Assert source rate, scale, shape, finite values and lead mapping. / 核對取樣率、尺度、形狀、有限值及導程映射。 |
| High-pass / 高通 | Second-order Butterworth at 0.50 Hz using `sosfiltfilt`. / 0.50 Hz 二階 Butterworth，採 `sosfiltfilt`。 | Attenuates slow baseline components. Review ST morphology and record edges. / 衰減緩慢基線成分，並複核 ST 型態與兩端邊界。 |
| Low-pass / 低通 | Fourth-order Butterworth at 100 Hz using `sosfiltfilt`. / 100 Hz 四階 Butterworth，採 `sosfiltfilt`。 | Limits high-frequency content. Compare sharp QRS features before and after processing. / 限制高頻成分，並比對處理前後尖銳的 QRS 特徵。 |
| Notch / 陷波 | 50 Hz, $Q=30$, `iirnotch` with forward–backward `filtfilt`. / 50 Hz、$Q=30$，使用 `iirnotch` 搭配雙向 `filtfilt`。 | Targets a narrow band. Check ringing, residual interference and frequency metadata when adapting to another source. / 對準窄頻；移用至其他資料來源時，檢查振鈴、殘留干擾與頻率中繼資料。 |
| Resample and store / 重取樣與儲存 | Polyphase resampling 500 to 250 Hz, float32 array shaped 2,500 × 12. / 以多相濾波把 500 Hz 轉為 250 Hz，儲存為 2,500 × 12 的 float32 陣列。 | Check anti-aliasing, boundary differences and length. Units remain mV at this stage. / 檢查抗混疊、邊界差異與長度；本階段單位仍為 mV。 |

Table sources / 表格來源 [2–4].

## What the filter parameters mean / 濾波參數的意義

Butterworth designs have a maximally flat passband for a given order. A second-order-section (SOS) form implements biquadratic sections and improves numerical conditioning. Forward–backward filtering cancels the phase shift in the interior under ideal conditions and squares the magnitude response. The realized response is therefore steeper than a single pass, and the displayed filter order in the protocol refers to the design before that operation. Padding and the short record can create edge transients. The algorithm uses both past and future samples, so a causal monitor calls for separately validated timing and a different implementation. [1,3–4]  
Butterworth 在指定階數下提供最大平坦的通帶。二階節（SOS）將濾波器拆成二次區段，可改善數值條件。理想情況下，正向與反向濾波在內部區段可抵消相位位移，並將幅值響應平方。因此實際響應比單向更陡，流程所列階數是雙向處理前的設計階數。訊號補邊及記錄較短都可能造成端點暫態。此演算法同時需要過去及未來的樣本；因果式即時監測需另外驗證時序並採用適合的實作。[1,3–4]

A notch quality factor $Q=f_0/BW$ describes the width of a single-pass notch around $f_0$ at the specified response level. Here $50/30\approx1.67$ Hz describes the single-pass design's −3 dB bandwidth. Double-pass filtering changes the realized response. In polyphase conversion, an FIR low-pass filter and the change in sample spacing are handled together. Frequency response and differences at the first and last samples should be checked across implementations. [3–4]  
陷波器品質因數 $Q=f_0/BW$ 以指定響應水準描述單向濾波在 $f_0$ 周圍的頻寬。本例 $50/30\approx1.67$ Hz 為單向設計的 −3 dB 頻寬；雙向濾波會改變實際響應。多相重取樣把有限脈衝響應（FIR）低通濾波與取樣間距的變更一併處理。跨實作比較時應檢查頻率響應及首末樣點差異。[3–4]

## Clinical morphology and the project QC outcome / 臨床波形形態與專案品管結果

Recording bandwidth depends on clinical purpose. A 0.50 Hz high-pass filter can alter slowly varying ST morphology depending on phase, design, boundary treatment and signal content. A 100 Hz low-pass setting also limits higher-frequency QRS or pacing information. The combined settings document an offline classifier preprocessing contract. Diagnostic instruments and workflows use their own standards and validated configurations. [1,4–5]  
記錄頻寬取決於臨床用途。0.50 Hz 高通濾波可能因相位、設計、邊界處理及訊號內容而改變緩慢變化的 ST 型態。100 Hz 低通也會限制較高頻的 QRS 或節律器訊號資訊。合併設定定義了離線分類模型的前處理規格；診斷儀器與作業流程應依各自標準及經驗證的組態運作。[1,4–5]

| Historical calculation / 歷史計算 | Reported result / 已報告結果 |
|---|---|
| Jupyter/SciPy reference and Kaggle/SciPy production / Jupyter/SciPy 參考與 Kaggle/SciPy 生產 | Each processed 21,799 records and flagged 247 records with absolute amplitude >5 mV for review. / 各處理 21,799 筆，均標記 247 筆絕對振幅 >5 mV 的記錄供複核。 |
| Independent MATLAB build / MATLAB 獨立重建 | 248 review flags. Five decisions differed from Jupyter: two Jupyter-only, three MATLAB-only. / 248 筆複核標記。有五筆與 Jupyter 判定不同，其中兩筆僅 Jupyter 標記、三筆僅 MATLAB 標記。 |
| Low-variance policy / 低變異政策 | The December archive audit verified the single low-variance exclusion against the original N03 QC decisions and the frozen split. / 12 月封存稽核已核對 N03 原始品管決策及凍結切分，確認唯一一筆低變異排除。 |

Table sources / 表格來源 [4,6].

**Worked check / 實作檢核.** A 160 ms QRS spans 80 sample intervals at 500 Hz and 40 intervals at 250 Hz. For a filter parity check, compare intervals with a named fiducial definition, report sample and mV discrepancies, and inspect examples near QC thresholds. A high cross-correlation can coexist with an amplitude bias. [1,4–5]  
160 毫秒的 QRS 在 500 Hz 下橫跨 80 個取樣間隔，在 250 Hz 下橫跨 40 個間隔。做濾波一致性檢查時，應按明定的基準點比較間期、報告樣點及毫伏差異，並複核接近品管門檻的例子。即使互相關高，振幅仍可能有偏差。[1,4–5]

## References / 參考資料

1. Kligfield et al. ECG bandwidth, filtering and sampling. / 心電圖頻寬、濾波與取樣。[DOI 10.1161/CIRCULATIONAHA.106.180200](https://doi.org/10.1161/CIRCULATIONAHA.106.180200)
2. Wagner et al. PTB-XL v1.0.3. / 本專案的資料來源版本。[DOI 10.13026/kfzx-aw45](https://doi.org/10.13026/kfzx-aw45)
3. SciPy signal processing API. / SciPy 訊號處理文件。[Butterworth](https://docs.scipy.org/doc/scipy/reference/generated/scipy.signal.butter.html) · [Zero phase / 零相位](https://docs.scipy.org/doc/scipy/reference/generated/scipy.signal.filtfilt.html) · [Notch / 陷波](https://docs.scipy.org/doc/scipy/reference/generated/scipy.signal.iirnotch.html) · [Polyphase resampling / 多相重取樣](https://docs.scipy.org/doc/scipy/reference/generated/scipy.signal.resample_poly.html)
4. Project frozen signal processing and MATLAB comparison. / 專案的凍結訊號處理及 MATLAB 比對。[Preprocessing record / 前處理紀錄](../../preprocessing.md)
5. Rautaharju et al. ST and QT waveform definitions. / ST 與 QT 波形定義。[DOI 10.1161/CIRCULATIONAHA.108.191096](https://doi.org/10.1161/CIRCULATIONAHA.108.191096)
6. Notebook 15, cohort reconciliation and reported gaps. / 第 15 號筆記本、分析群體核對及已記錄缺口。[Evidence synthesis / 證據整合](../../notebook15_evidence.md)
