# I.1 From heart structure and ion flow to the ECG / 從心臟構造與離子流到心電圖

[Textbook / 教材首頁](../README.md) · [Next lesson / 下一課](../05_signal_processing/01-sampling-filters-calibration.md) · [References / 共同參考資料](../references.md)

## 1. Learning objectives / 學習目標

Follow a drop of blood through the chambers and valves. Explain how ions change the voltage across a cell membrane. Connect the order of cardiac activation to the P wave, QRS complex, ST segment and T wave. Explain why an ECG label and a diagnosis can require different evidence.  
追蹤一滴血如何流經心腔與瓣膜。解釋離子如何改變細胞膜兩側的電位差。把心臟活化的順序連到 P 波、QRS 波群、ST 節段及 T 波。說明為什麼心電圖標籤與診斷各有不同的證據需求。

## 2. Required background / 先備知識

Start with positive and negative charge, simple ratios and the axes of a graph. The foundation level uses no programming. The intermediate calculation uses logarithms, with intermediate steps shown.  
先掌握正負電荷、簡單比值及圖表座標即可。基礎程度不需程式設計；中階計算使用對數，並列出計算步驟。

## 3. Beginner explanation / 初學者解說

**Foundation level · high school / 基礎程度 · 高中**

The heart has two upper chambers that receive blood and two lower chambers that pump it. Blood returning from the body enters the right atrium, moves through the tricuspid valve into the right ventricle, and goes to the lungs through the pulmonary valve. Blood returning from the lungs enters the left atrium, passes the mitral valve into the left ventricle, and goes to the body through the aortic valve. Each valve opens or closes as the pressure on its two sides changes. [1]  
心臟上方有兩個接收血液的心房，下方有兩個將血液打出的心室。自全身回流的血先進入右心房，通過三尖瓣至右心室，再越過肺動脈瓣流向肺部。自肺部回流的血進入左心房，經二尖瓣至左心室，再通過主動脈瓣流向全身。每個瓣膜兩側的壓力改變，會使瓣膜開啟或關閉。[1]

The muscle also needs its own blood supply. The coronary arteries branch from the base of the aorta and send oxygenated blood to the heart muscle. Reduced flow can disturb the electrical behavior of that muscle. Which ECG leads see a change depends on the region involved and the directions in which those leads measure voltage. [1, 4, 5]  
心肌本身也需要血液供應。冠狀動脈從主動脈根部發出，將含氧血送給心肌。血流減少時，該區心肌的電氣活動可能改變。哪些心電圖導程看得見變化，取決於受影響的區域及各導程量測電位的方向。[1、4、5]

## 4. Scientific principles / 科學原理

**Intermediate level · undergraduate / 中階程度 · 大學**

The myocardium contains cardiomyocytes. Their intercalated discs contain structures that link cells mechanically and gap junctions that allow electrical current to pass between neighboring cells. Ion concentrations differ inside and outside each cell. Selective channels conduct ions including sodium (Na⁺), potassium (K⁺) and calcium (Ca²⁺). Pumps use energy to sustain the gradients. An action potential begins when a change in membrane voltage opens voltage-dependent channels, which in turn change the membrane voltage. [2, 3]  
心肌由心肌細胞構成。細胞間的介在盤有維持機械連結的構造，也有可讓電流在鄰近細胞間流動的間隙連接。細胞內外離子濃度不同，具選擇性的通道可傳導鈉（Na⁺）、鉀（K⁺）及鈣（Ca²⁺）等離子，幫浦耗能維持這些濃度梯度。膜電位變動會開啟電壓依賴性通道，通道開啟又改變膜電位，形成動作電位。[2、3]

When a ventricular muscle cell activates, rapid inward sodium current produces a steep upstroke. Inward calcium current helps sustain a plateau while outward potassium currents help return the voltage toward rest. The calcium signal also triggers release of stored calcium and initiates contraction. Sinoatrial pacemaker cells work differently. Their voltage can drift upward between beats, and calcium current contributes strongly to the upstroke. Autonomic signaling can change the rate of this drift and conduction through the atrioventricular node. [2, 3]  
心室肌細胞活化時，快速內向鈉電流造成陡峭上升。內向鈣電流有助維持平台期，外向鉀電流使電位回到靜止狀態。鈣訊號也觸發細胞內儲存的鈣釋放，啟動收縮。竇房結節律細胞的運作不同。其電位可在兩次心搏之間逐步升高，鈣電流對上升期有重要貢獻。自律神經訊號可改變這段自發變化的速率，也會影響房室結傳導。[2、3]

## 5. Mathematical foundations / 數學基礎

A concentration gradient pushes an ion from higher concentration toward lower concentration. Electric force drives an ion according to its charge and the voltage gradient. At equilibrium for one ion, these effects balance. For voltage defined as inside minus outside, an ion of valence $z$ has Nernst potential $E=(RT/zF)\ln(C_\mathrm{out}/C_\mathrm{in})$. $R$ is the gas constant, $T$ is absolute temperature and $F$ is the Faraday constant. Use the same concentration unit on both sides. [2, 3]  
濃度梯度使離子由高濃度往低濃度移動；電力則依離子電荷及電位梯度決定方向。對單一離子而言，兩種作用平衡時達到該離子的平衡電位。若電位定義為細胞內減細胞外，價數 $z$ 的離子能斯特電位為 $E=(RT/zF)\ln(C_\mathrm{out}/C_\mathrm{in})$。$R$ 為氣體常數，$T$ 為絕對溫度，$F$ 為法拉第常數；濃度分子與分母需用相同單位。[2、3]

For a **fabricated cell example** at 37 °C, the potassium formula in millivolts is approximately $E_K=61.5\log_{10}(K_\mathrm{out}/K_\mathrm{in})$. If outside potassium is 4 mmol/L and inside potassium is 140 mmol/L, the ratio is $4/140$ and $E_K$ is about −95 mV. Changing the illustrative outside value to 8 mmol/L gives about −76 mV. The change is about +19 mV, toward a less negative potassium equilibrium potential. These numbers illustrate the equation and cannot be read from an ECG trace. [2, 3]  
以下為 37 °C 的**虛構細胞例子**。若以毫伏表示，鉀的公式約為 $E_K=61.5\log_{10}(K_\mathrm{out}/K_\mathrm{in})$。外液鉀 4 mmol/L、內液鉀 140 mmol/L 時，比值為 $4/140$，$E_K$ 約 −95 mV。將示範外液值改為 8 mmol/L 時約為 −76 mV，變化約 +19 mV，鉀平衡電位變得較不負。以上數值用來理解公式，無法直接由心電圖波形讀出。[2、3]

**Advanced level · clinical and engineering readers / 進階程度 · 臨床與工程讀者**

Several ion species contribute to the membrane voltage. For monovalent potassium, sodium and chloride, a common form of the Goldman–Hodgkin–Katz voltage equation weights the concentrations by their membrane permeabilities $P$. The chloride concentrations appear in the opposite positions because Cl⁻ is negatively charged. [6]  
數種離子都會影響膜電位。對一價鉀、鈉及氯離子，Goldman–Hodgkin–Katz 電壓方程式的一種常見形式，以膜通透性 $P$ 對濃度加權。氯離子帶負電，內外濃度的位置與陽離子相反。[6]

$$
V_m=\frac{RT}{F}\ln
\frac{P_K[K]_o+P_{Na}[Na]_o+P_{Cl}[Cl]_i}
     {P_K[K]_i+P_{Na}[Na]_i+P_{Cl}[Cl]_o}
$$

This form assumes a constant-field model and a steady voltage for the specified permeant ions. The time course of an action potential additionally depends on channels opening, closing and recovering. Local tissue geometry and changing activation then determine the voltage difference that reaches a given surface lead. [2–4, 6]  
此形式採恆定電場模型，描述指定可通透離子在穩定狀態的電位。動作電位的時間變化還取決於通道的開啟、關閉及恢復。局部組織幾何和不斷改變的活化狀態，則共同決定某一體表導程量到的電位差。[2–4、6]

## 6. Detailed technical explanation / 詳細技術解說

Early clinical ECG instruments such as the string galvanometer made small surface voltages recordable. Digitization later made it possible to store sample-level waveforms, compare multiple leads on a common time axis and derive computerized measurements. The recording still depends on electrode placement and the same cardiac sources. [4]  
早期如弦線電流計等儀器，讓臨床得以記錄微小體表電位。後續數位化使逐點波形可儲存、多導程可在同一時間軸比較，並可用電腦衍生測量。記錄仍取決於電極位置及同樣的心臟電氣來源。[4]

The sinoatrial (SA) node normally initiates the beat. Atrial activation spreads, the atrioventricular (AV) node introduces a delay, and the His bundle, bundle branches and Purkinje fibers rapidly distribute activation through the ventricles. A surface lead records the difference between two electrical references. A changing activation front can therefore produce an upward or downward deflection depending on the lead orientation. [2, 4]  
竇房結（SA node）通常起始心搏。心房活化擴散，房室結（AV node）造成一段延遲，接著由希氏束、束支與浦肯野氏纖維快速將活化傳遍心室。體表導程記錄兩個電氣參考之間的電位差。因此，進行中的活化波前可因導程方向不同而呈向上或向下的波形。[2、4]

Pressure and flow follow electrical activation with a delay. Ventricular pressure first rises while the inlet and outlet valves are closed. Ejection starts when ventricular pressure exceeds the pressure in the outflow vessel. After ejection, the valves close and ventricular pressure falls before filling resumes. Pressure, blood flow, and mechanical function require measurements that show those quantities, such as pressure waveforms or echocardiography. [1, 4]  
壓力及血流變化比電氣活化稍晚發生。心室壓力先在入口及出口瓣膜閉合時升高。當心室壓力超過流出血管壓力，就開始射血。射血後瓣膜關閉，心室壓力下降，之後才再度充盈。壓力、血流與機械功能需要對應的量測，例如壓力波形或心臟超音波。[1、4]

## 7. Illustrations and worked examples / 圖解與計算範例

The upper part of this diagram tracks electrical activation. The lower branch shows how ventricular activation can be observed in a lead and followed by contraction. This is a simplified intact-conduction example. [2, 4]  
圖的上半部追蹤電氣活化。下方分支顯示心室活化一方面可從體表導程觀察，另一方面接著出現收縮。此為傳導正常狀況的簡化示意。[2、4]

```mermaid
flowchart TB
  A["SA node / 竇房結"] --> B["Atrial activation / 心房活化"]
  B --> C["AV delay / 房室結延遲"]
  C --> D["His–Purkinje network / 希氏束–浦肯野網路"]
  D --> E["Ventricular activation / 心室活化"]
  E --> F["Surface voltage / 體表電位差"]
  E --> G["Contraction follows / 隨後收縮"]
```

![Synthetic single beat with P, QRS, ST and T / 標示 P、QRS、ST、T 的合成單一心搏](../../general-population/synthetic-ecg-beat.svg)

This existing repository schematic is a fabricated teaching waveform. Ask what would remain the same if another lead were shown. The activation order would be the same. Wave shape, amplitude and polarity can change with the lead. [2, 4]  
此圖為知識專區既有的虛構教學波形。想像改看另一導程，哪些特徵會保留？活化順序相同；波形形狀、振幅與極性可依導程改變。[2、4]

## 8. Clinical relevance / 臨床相關性

| Component / 構件 | Physiological meaning / 生理意義 | Why readers examine it / 判讀用途 |
|---|---|---|
| P wave / P 波 | Atrial depolarization. / 心房去極化。 | Evaluate atrial activation and its timing relative to QRS. / 評估心房活化及與 QRS 的時序。 |
| PR interval / PR 間期 | Time from P onset to QRS onset includes atrial and atrioventricular conduction. / P 起點至 QRS 起點涵蓋心房及房室傳導。 | Characterize the atrium-to-ventricle timing under the rhythm being examined. / 在特定節律下評估心房至心室的時間關係。 |
| QRS complex / QRS 波群 | Ventricular depolarization. / 心室去極化。 | Examine conduction, activation sequence and voltage in the appropriate leads. / 在適當導程檢查傳導、活化順序及振幅。 |
| ST segment / ST 節段 | Begins near the end of ventricular activation at the J point and leads into T. / 自心室活化結束的 J 點開始，延至 T 波。 | Judge deviation relative to a reference baseline and the multi-lead pattern. / 判讀相對參考基線的偏移及跨導程型態。 |
| T wave / T 波 | Ventricular repolarization. / 心室再極化。 | Assess morphology and its context, including disease, rhythm, conduction or electrolytes. / 評估形態及其疾病、節律、傳導或電解質脈絡。 |

A waveform feature can have several possible causes. A change in ST–T can reflect ischemia, altered ventricular activation, an electrolyte disturbance, or acquisition artifacts. A serum potassium concentration requires a relevant laboratory specimen. Even when a potassium disturbance affects conduction or repolarization, its ECG appearance varies. [4, 5, 7]  
一項波形特徵可能有多種原因。ST–T 變化可見於缺血、心室活化變異、電解質異常或擷取偽影。血清鉀濃度需要適當檢體進行檢驗；即使鉀異常影響傳導或再極化，心電圖也會有不同表現。[4、5、7]

## 9. Engineering relevance / 工程相關性

P waves and the slowly changing ST segment are especially vulnerable to measurement conditions. Electrode motion can add a baseline change. Overaggressive low-frequency filtering can change an ST measurement. QRS has relatively rapid transitions, so low sample rate, bandwidth limitations and a small image can alter the appearance of short peaks. Units, time base and display geometry are part of what the computer receives. [4]  
P 波及變化較慢的 ST 節段容易受量測條件影響。電極移動可改變基線，過度抑制低頻可影響 ST 量測。QRS 變化較快，較低的取樣率、有限頻寬及小尺寸影像都可能改變短暫波峰的外觀。單位、時間尺度及顯示幾何屬於電腦接收資訊的一部分。[4]

## 10. Connection to the thesis notebooks / 與論文筆記本的關聯

**Research level · postgraduate / 研究程度 · 研究生**

N02 used the dataset's annotated diagnostic categories. The modeled NORM, MI, STTC, CD and HYP outputs can coexist. NORM is a dataset label, MI is myocardial infarction, STTC is ST/T change, CD is conduction disturbance, and HYP is hypertrophy or enlargement. Serum potassium would require a separate, temporally paired label. [8]  
N02 使用資料集標註的診斷大類。模型輸出的 NORM、MI、STTC、CD、HYP 可共存。NORM 為資料集正常標籤、MI 為心肌梗塞、STTC 為 ST／T 改變、CD 為傳導異常、HYP 為心腔肥厚或擴大。血清鉀需另建有時間配對的標籤。[8]

N16 uses automatically derived fiducials, which locate wave boundaries. Its color region for ST runs between an accepted QRS end and an accepted T onset. The study evaluated representation on fold 9 during development. It did not supply independently adjudicated wave boundaries or a clinical ST diagnosis. Draw a distinction in your own notes between the physiological component, the delineator output and what the image actually shows. [8, 9]  
N16 使用自動判定的特徵點定位波形邊界。ST 的色區從接受的 QRS 終點延至接受的 T 波起點。該研究在開發階段用第 9 折比較表示方式，未提供獨立判讀的波形邊界或臨床 ST 診斷。做筆記時，請分別記下生理構件、分段工具輸出以及影像實際呈現的內容。[8、9]

## 11. Limitations and misconceptions / 限制與常見誤解

| Common misconception / 常見誤解 | Correction / 校正觀念 |
|---|---|
| A tall QRS means a stronger pumping action. / QRS 越高，心臟收縮越有力。 | QRS amplitude reflects electrical activity as viewed by the lead and affected by recording conditions. Mechanical function needs its own reference. / QRS 振幅是導程所見的電活動，並受記錄條件影響；機械功能須有專屬參考。 |
| One T-wave shape identifies one disease. / 一種 T 波形狀就能確定一種疾病。 | T shape depends on lead, physiological conditions and several possible causes. / T 波形態取決於導程、生理條件及多種可能原因。 |
| A colored boundary is exact because it is sharp. / 色區邊界畫得銳利，所以位置一定準確。 | Rendering draws all specified boundaries sharply. Agreement with expert review is a separate test. / 繪圖可將輸入的任何邊界畫得清楚；與專家判讀是否相符須另行檢驗。 |

## 12. Chapter summary / 本章摘要

Chemical gradients, ion channels and conduction create a time-varying electrical field. Leads record projections of that field, while pressure and blood movement follow from mechanical contraction. The project maps waveforms and annotations to model targets. Keep the measurement, its biological interpretation and its label visible as separate steps.  
化學梯度、離子通道與傳導產生隨時間變化的電場。導程記錄該電場的投影，壓力及血液流動則來自機械收縮。專案以波形及標註連結至模型目標；請把量測、生理解讀及標籤分為可追溯的步驟。

## 13. Practice questions and answers / 練習題與解答

1. Which valve is between the left atrium and left ventricle? A. Tricuspid. B. Mitral. C. Aortic.  
   左心房與左心室之間是哪個瓣膜？A. 三尖瓣。B. 二尖瓣。C. 主動脈瓣。  
   **Answer / 解答** · B. It is the inlet to the left ventricle. The aortic valve is its outlet. / B。二尖瓣是左心室入口，主動脈瓣是其出口。
2. Which observation indicates ventricular electrical activation? A. QRS. B. P wave. C. Mitral opening.  
   何者表示心室電氣活化？A. QRS。B. P 波。C. 二尖瓣開啟。  
   **Answer / 解答** · A. The P wave concerns the atria, and valve opening depends on pressures. / A。P 波與心房有關，瓣膜開啟則取決於壓力。
3. What happens to the illustrative $E_K$ if outside K doubles while inside K stays fixed?  
   在示範中，若外液鉀加倍、內液鉀不變，$E_K$ 會如何？  
   **Answer / 解答** · It increases by about 18.5 mV because $61.5\log_{10}(2)\approx18.5$. / 約增加 18.5 mV，因 $61.5\log_{10}(2)\approx18.5$。

## 14. Bilingual glossary / 雙語術語表

| Term / 術語 | Plain and technical meaning / 白話及技術意義 | Application / 用途 |
|---|---|---|
| ECG, electrocardiogram / 心電圖 | A graph of voltage differences measured across surface leads. / 將各體表導程的電位差畫成時間圖。 | Compare QRS and ST morphology. / 比較 QRS 與 ST 形態。 |
| Cardiomyocyte; intercalated disc / 心肌細胞；介在盤 | Contractile cell and the structure that links neighboring cells mechanically and electrically. / 具收縮能力的細胞，以及鄰近細胞間的機械與電氣連結構造。 | Explain coordinated spreading of activation. / 解釋活化如何協調傳播。 |
| SA node, sinoatrial node; AV node, atrioventricular node / 竇房結；房室結 | Primary rhythm origin in sinus rhythm and a site of atrioventricular delay. / 分別為竇性心律的主要起點與房室傳導延遲部位。 | Interpret P and PR timing. / 解讀 P 波及 PR 時序。 |
| Depolarization; repolarization / 去極化；再極化 | Movement toward an activated membrane voltage and return toward the resting state. / 膜電位轉向活化狀態，及返回靜止方向的變化。 | Connect QRS and T waves to ventricular electrical behavior. / 將 QRS、T 波連到心室電氣活動。 |
| GHK, Goldman–Hodgkin–Katz equation / Goldman–Hodgkin–Katz 方程式 | Estimates membrane voltage using concentrations and relative permeabilities. / 以濃度及相對通透性估算膜電位。 | Explains why potassium is one of several contributors to cellular voltage. / 說明鉀只是多種影響細胞電位的因素之一。 |

## 15. Verified references and DOI links / 查核來源與 DOI

1. OpenStax. *Anatomy and Physiology 2e*. [Heart anatomy](https://openstax.org/books/anatomy-and-physiology-2e/pages/19-1-heart-anatomy) and [cardiac cycle](https://openstax.org/books/anatomy-and-physiology-2e/pages/19-3-cardiac-cycle). / 開放教科書之心臟解剖與心動週期，查核相關全文。
2. OpenStax. [Cardiac muscle and electrical activity](https://openstax.org/books/anatomy-and-physiology-2e/pages/19-2-cardiac-muscle-and-electrical-activity). / 開放教科書之心肌及電氣活動，查核相關全文。
3. Bartos DC, Grandi E, Ripplinger CM. *Ion Channels in the Heart*. *Comprehensive Physiology*. 2015. [10.1002/cphy.c140069](https://doi.org/10.1002/cphy.c140069). / 心臟離子通道專業回顧，查核相關全文。
4. Kligfield et al. ECG technology. [10.1161/CIRCULATIONAHA.106.180200](https://doi.org/10.1161/CIRCULATIONAHA.106.180200). / 心電圖技術標準化聲明，查核全文相關段落。
5. Rautaharju et al. ST, T, U and QT standardization. [10.1161/CIRCULATIONAHA.108.191096](https://doi.org/10.1161/CIRCULATIONAHA.108.191096). / ST、T、U 及 QT 標準化，查核全文相關段落。
6. Siegel GJ et al., eds. *Basic Neurochemistry*, 6th ed. [The Ionic Hypothesis and Rules of Ionic Electricity](https://www.ncbi.nlm.nih.gov/books/NBK28117/). Goldman DE. *Potential, Impedance, and Rectification in Membranes*. 1943. [10.1085/jgp.27.1.37](https://doi.org/10.1085/jgp.27.1.37). / 離子假說及電位方程式之教科書摘讀；Goldman 歷史論文查核摘要。
7. Lindner et al. KDIGO conference summary on acute hyperkalemia. [10.1097/MEJ.0000000000000691](https://doi.org/10.1097/MEJ.0000000000000691). / KDIGO 急性高血鉀會議摘要，查核相關全文。
8. PTB-XL v1.0.3 [10.13026/kfzx-aw45](https://doi.org/10.13026/kfzx-aw45) and the [clinical evidence summary / 臨床證據摘要](../../literature/clinical-foundation.md).
9. [N16](../../../notebook16_physiological_coloring.md) and [Micro-QC closeout / 微型品管結案](../../../micro_qc_20261231.md).
