# 2. Electrodes and acquisition / 電極與訊號擷取

[Chapter 1 / 第一章](01-electrophysiology-and-leads.md) · [Technical contents / 技術目錄](README.md) · [Chapter 3 / 第三章](03-digital-signal-processing.md)

## The electrode–skin interface / 電極與皮膚的介面

Surface electrodes transduce ionic current at a hydrated skin interface to electronic current in the cable and input circuit. A simplified interface contains a half-cell voltage and frequency-dependent impedance from resistive and capacitive effects. Skin condition, contact pressure, gel condition and motion change that impedance and the observed offset. Disposable Ag/AgCl electrodes are common. Abrupt movement can produce a step transient, and changing contact can convert common-mode interference into differential noise. [1–3]  
體表電極在濕潤的皮膚介面，把組織中的離子電流轉換成導線及輸入電路中的電子電流。簡化的介面包含半電池電位，以及由電阻與電容效應造成、隨頻率變化的阻抗。皮膚狀況、接觸壓力、導電膠狀態及動作會改變阻抗與偏移。常用的一次性電極為銀／氯化銀電極。突然動作可能造成階躍瞬變，接觸變化也可能將共模干擾轉成差模雜訊。[1–3]

```mermaid
flowchart TD
    E["Electrodes / 電極"] --> P["Protected high-impedance inputs / 具保護的高阻抗輸入"]
    P --> D["Differential front end / 差動前端"]
    D --> F["Analog bandwidth control / 類比頻寬控制"]
    F --> A["ADC and digital filtering / 轉換與數位濾波"]
    A --> W["Lead calculation and storage / 導程計算與儲存"]
    D --> C["Common-mode feedback in supported designs / 特定設計中的共模回授"]
    C --> E
```

*Figure 1. Conceptual acquisition blocks. Product-specific isolation and protective barriers are verified as part of the medical electrical system. [1–4]*  
*圖 1。概念性的訊號擷取方塊圖。個別產品的隔離與保護屏障須在醫療電氣系統層級驗證。[1–4]*

## Gain, common mode and the ADC / 增益、共模與類比數位轉換

The desired differential signal is the difference between the inputs, $v_d=v_+-v_-$. The common-mode component is their mean, $v_{cm}=(v_++v_-)/2$. An instrumentation amplifier has high input impedance and suppresses voltage shared by both inputs. System common-mode rejection depends on the amplifier, cabling, electrodes, bias currents and impedance balance. An input stage with adequate headroom can accommodate contact offsets and motion transients without clipping the desired band. An overloaded stage can yield a flat-topped trace or a long recovery even if returned sample codes never reach the file's numerical limits. [1–3]  
對兩個輸入而言，所需差模訊號為 $v_d=v_+-v_-$，共模分量則為兩者平均 $v_{cm}=(v_++v_-)/2$。儀表放大器具高輸入阻抗，能抑制兩輸入共同具有的電壓。整體共模抑制會受到放大器、線路、電極、偏壓電流與阻抗平衡的影響。前端保留足夠餘裕可容納接觸偏移及動作瞬變，保護所需頻帶免於削波。前端過載後，即使檔案中的取樣值未達數位極值，仍可能出現平頂波形或長時間恢復。[1–3]

The common-mode rejection ratio in decibels is $20\log_{10}(A_d/A_{cm})$, under the test conditions for the gains $A_d$ and $A_{cm}$. In an ideal example, 80 dB corresponds to a voltage gain ratio of 10,000. A 100 mV common-mode input would then contribute an input-referred residual of 10 µV. This estimate assumes balanced inputs and the specified frequency and operating point. Hardware may include driven-right-leg common-mode feedback and lead-off detection. Lead-off diagnostics are one signal-quality input alongside waveform review. [1–3]  
共模抑制比以分貝表示，在特定測試條件下為 $20\log_{10}(A_d/A_{cm})$，其中 $A_d$ 與 $A_{cm}$ 為差模與共模增益。理想算例中，80 dB 相當於 10,000 倍的電壓增益比，100 mV 共模輸入約留下等效於輸入端的 10 µV 殘量。此估算假設輸入平衡，並限於所指定的頻率與運作點。硬體可能包含右腿驅動共模回授及電極脫落偵測；脫落偵測是訊號品管的一項依據，仍需搭配波形複核。[1–3]

The analog-to-digital converter (ADC) captures voltage at discrete times and codes each sample. An ideal $N$-bit uniform ADC spanning $V_{span}$ has approximately $2^N$ levels and step size $V_{span}/2^N$. At 16 bits across an illustrative input-referred span of 20 mV, one step is about 0.305 µV. Real effective resolution also depends on system noise, analog gain, filtering and reference stability. A dataset's stored units and gain are a file contract and can differ from circuit specifications. [1–3,5]  
類比數位轉換器（ADC）在離散時點擷取電壓，並將每個樣本編碼。理想均勻的 $N$ 位元 ADC 若涵蓋電壓範圍 $V_{span}$，約有 $2^N$ 階，步距為 $V_{span}/2^N$。以教學用、換算至輸入端的 20 mV 範圍及 16 位元為例，每階約 0.305 µV。實際有效解析度也受系統雜訊、類比增益、濾波及參考電壓穩定性影響。資料集的儲存單位與增益由檔案規格定義，可能與電路規格不同。[1–3,5]

## Troubleshooting from evidence / 依證據排查問題

| Observation / 現象 | Mechanisms to consider / 可能機轉 | Check / 檢核 |
|---|---|---|
| Slow wander / 緩慢基線漂移 | Respiration, movement, electrode polarization. / 呼吸、動作、電極極化。 | Compare leads and contact status, and review the raw segment. / 比較各導程與電極接觸狀況，並複核原始片段。 |
| Narrowband 50/60 Hz / 50 或 60 Hz 窄頻干擾 | Mains coupling, contact impedance imbalance or common-mode conversion. / 市電耦合、接觸阻抗不平衡或共模轉差模。 | Review the spectrum, site conditions and measured interference frequency. / 查閱頻譜、場域條件與實測干擾頻率。 |
| Bursts or high-frequency texture / 突發或高頻紋理 | EMG, motion or a device artifact. / 肌電、動作或儀器偽影。 | Correlate timing, morphology and affected channels. / 比對發生時間、形態與受影響通道。 |
| Flat or clipped segments / 平坦或削波片段 | Lead-off, digital clipping, analog saturation or a scale/decode error. / 電極脫落、數位削波、類比飽和或比例與解碼錯誤。 | Inspect original samples, header gain, rail proximity and run lengths. / 檢查原始樣本、檔頭增益、距量程極值的程度及連續長度。 |
| Shifted chest progression or unexpected limb polarity / 胸前波形進展偏移或肢體導程極性異常 | Placement error, lead reversal, cardiac anatomy or pathology. / 放置錯誤、導程接反、心臟解剖差異或病變。 | Verify recorded placement and use previous traces when available. / 核對放置紀錄，若有先前資料則比對。 |

Table sources / 表格來源 [1–3,6].

## Electrical safety and lab validation / 電氣安全與實驗室驗證

For patient-connected acquisition, use an approved diagnostic device and the manufacturer-specified electrodes and accessories. Electrical isolation, patient leakage current, defibrillation protection where applicable, electromagnetic compatibility and essential performance are system-level requirements. IEC 60601-2-25 addresses diagnostic electrocardiographs in conjunction with the relevant general standard. Circuit characterization and educational experiments use a suitable ECG simulator or test load. [1,4]  
要取得病人心電圖，應使用經核准的診斷儀器，以及原廠指定的電極與配件。電氣隔離、病人漏電流、適用時的去顫防護、電磁相容性及基本性能，均是系統層級要求。IEC 60601-2-25 與相關通用標準共同規範診斷用心電圖機。電路特性測試與教學實驗應使用適當的心電圖模擬器或測試負載。[1,4]

**Bench checklist / 實驗台檢核.** With a simulator, document amplitude and timebase calibration, channel order, polarity, baseline recovery, dropouts, repeatability and how the exported gain represents input voltage. In the thesis N12 screen, selected headers had gain 200 digital units/mV and baseline zero. Those headers govern file decoding. The absence of exact digital rail codes is limited evidence about analog front-end behavior. [1,5–6]  
使用模擬器時，記錄振幅與時基校正、通道順序、極性、基線恢復、訊號中斷、重複性，以及匯出增益如何對應輸入電壓。論文 N12 篩檢使用的部分檔頭顯示每毫伏 200 個數位單位，基線為零；解碼時依照這些檔頭。樣本未達數位量程極值，對類比前端行為只能提供有限證據。[1,5–6]

## References / 參考資料

1. Kligfield et al. Electrocardiogram technology. / 心電圖技術科學聲明。[DOI 10.1161/CIRCULATIONAHA.106.180200](https://doi.org/10.1161/CIRCULATIONAHA.106.180200)
2. Analog Devices. ECG design challenges and common-mode mechanisms. / ECG 前端設計挑戰與共模機轉。[Technical article / 技術文章](https://www.analog.com/en/resources/technical-articles/2018/02/09/03/46/mitigation-strategies-for-ecg-design-challenges.html)
3. Texas Instruments. Biopotential analog front end, ADC and lead-off detection. / 生物電位類比前端、ADC 與導程脫落偵測。[ADS1293 datasheet / 資料表](https://www.ti.com/lit/ds/symlink/ads1293.pdf)
4. IEC. Diagnostic electrocardiograph basic safety and essential performance. / 診斷用心電圖機的基本安全與基本性能。[IEC 60601-2-25:2011 / 標準](https://webstore.iec.ch/en/publication/2636)
5. PhysioNet. WFDB header specification and physical conversion. / WFDB 檔頭規格及物理量換算。[WFDB Applications Guide / 應用指南](https://physionet.org/physiotools/wag/header-5.htm) · [WFDB conversion functions / 換算函式](https://physionet.org/physiotools/wpg/strtim.htm)
6. Project posterior QC and source header review. / 專案後壁導程品管與來源檔頭查核。[Notebook 12 / 第 12 號筆記本](../../notebook12_qc.md)
