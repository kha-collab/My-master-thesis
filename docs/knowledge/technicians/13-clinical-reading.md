# 13. Clinical reading and test selection / 臨床心電圖判讀與檢查選擇

[Technical contents / 技術目錄](README.md) · [Electrophysiology / 電生理](01-electrophysiology-and-leads.md) · [Labels and data / 標籤與資料](04-ptb-xl-data-and-labels.md) · [General track / 一般讀者](../general-population/03-report-and-research-labels.md)

## A structured clinical read / 有順序的臨床判讀

| Step / 步驟 | Review / 檢查項目 | Research implication / 研究意涵 |
|---|---|---|
| Identity, gain and signal quality / 身分、增益與訊號品質 | Confirm the recording, time, lead placement, speed, gain, baseline and artifacts. Inspect similar-looking channels for misplaced or reversed leads. / 核對記錄身分、時間、導程位置、紙速、增益、基線與偽影，並觀察相似通道是否有放置錯誤或接反。 | Keep placement and site metadata when available. A waveform can be decodable and still be clinically hard to interpret. / 可得時保留位置及場域中繼資料；波形可解碼仍可能難以判讀。 |
| Rate and rhythm / 心率與節律 | Inspect ventricular and atrial rates, regularity, P morphology and relation to QRS. Look for premature beats, pauses, variable conduction or pacing. / 查閱心室與心房速率、規則性、P 波形態及其與 QRS 的關係，並尋找早搏、停頓、傳導變化或節律器訊號。 | State whether the target describes a beat, a short record, longer rhythm monitoring or a diagnosis in the chart. / 說明目標描述的是單次心搏、短紀錄、長期節律監測或病歷中的診斷。 |
| Intervals, axis and QRS morphology / 間期、電軸與 QRS 形態 | Measure PR, QRS and QT with an explicit convention, and review axis, chest progression and abnormal Q waves. / 依明確規則量測 PR、QRS、QT，並查閱電軸、胸前 R 波進展與異常 Q 波。 | Report the fiducial convention, temporal resolution and effect of clipping, filters or resampling. / 報告基準點規則、時間解析度與削波、濾波或重取樣的影響。 |
| ST and T waves / ST 段與 T 波 | Check deviations by contiguous lead group, with baseline, J-point convention and QRS context. Review serial change and reciprocal findings. / 依相鄰導程群觀察偏移，納入基線、J 點規則及 QRS 背景，並查閱連續變化與鏡像發現。 | Broad STTC annotations can group several processes. A new target should describe what finding and context are being judged. / STTC 可包括多種背景；新標籤須說明判定哪項發現及何種情境。 |
| Clinical integration / 臨床整合 | Compare symptoms, prior ECG, vital signs and other relevant tests with the tracing. / 將症狀、以往心電圖、生命徵象及相關檢驗與波形合併判讀。 | Determine the reference independently of the model answer where feasible. / 在可行時，應獨立於模型輸出建立參考結果。 |

Table sources / 表格來源 [1–5].

## Mechanisms that can look alike / 可能看起來相似的機轉

A prolonged PR interval describes slow atrioventricular conduction as an ECG finding. Widened QRS suggests delayed or altered ventricular activation, which may reflect bundle branch block, ventricular origin, pacing, pre-excitation, medications or substantial electrolyte disturbance. The lead distribution and morphology refine interpretation. For example, a right bundle branch block pattern typically includes terminal rightward forces in V1 and a broad terminal S in lateral leads. A left bundle branch block pattern alters activation sequence and often produces secondary ST–T changes. Clinical interpretation considers morphology, duration and associated findings together. [2–4,6]  
PR 間期延長描述心房至心室傳導較慢的心電圖發現。QRS 增寬提示心室活化延遲或途徑改變，可能與束支傳導阻滯、心室起源、節律器、預激、藥物或顯著的電解質異常有關。導程分布與形態可細化判讀。例如右束支傳導阻滯通常在 V1 出現末端向右電力，並在側壁導程出現寬大的終末 S 波。左束支傳導阻滯改變活化順序，常伴隨次發性 ST–T 變化。臨床判讀會同時考量形態、時限及相關發現。[2–4,6]

The QT interval includes ventricular activation and recovery and changes with heart rate. With QT and RR in seconds, Bazett divides QT by $\sqrt{RR}$ and Fridericia divides QT by $RR^{1/3}$. If QT is 0.360 s at RR 0.64 s, the two estimates are 0.450 s and about 0.418 s. This difference shows why the formula, lead choice, T-wave end and rhythm should be captured in structured measurements. Wide QRS and irregular rhythms call for specialized interpretation rules. [2,4]  
QT 間期包含心室活化與復極，且會隨心率改變。兩種常見校正皆以秒表示 QT 與 RR：Bazett 用 QT 除以 $\sqrt{RR}$，Fridericia 用 QT 除以 $RR^{1/3}$。若 QT 為 0.360 秒、RR 為 0.64 秒，結果分別為 0.450 秒與約 0.418 秒。此差距說明結構化量測時為何需記錄公式、導程選擇、T 波終點與節律。QRS 增寬或節律不規則需採用專門的判讀規則。[2,4]

## Choose a clinical reference for the question / 依臨床問題選擇參考證據

| Question / 問題 | Appropriate corroborating evidence / 可支持判讀的佐證 |
|---|---|
| Is the rhythm abnormal at this moment, or intermittently? / 節律異常發生在此刻，還是間歇出現？ | A rhythm strip or 12-lead ECG for the recorded episode, and ambulatory monitoring when appropriate for intermittent episodes. / 發作時的節律帶或 12 導程心電圖，對間歇發作則在適當情況下使用動態監測。 |
| Is acute ischemic injury present? / 是否有急性缺血性損傷？ | Clinical context, serial cardiac troponin and ECG changes, and coronary or cardiac imaging when indicated. The fifth universal definition distinguishes injury from infarction by requiring evidence of ischemia. / 結合臨床情境、連續肌鈣蛋白與 ECG 變化，並在有適應症時使用冠狀動脈或心臟影像。第五版通用定義以缺血證據來區分心肌損傷與梗塞。 |
| Is there cardiac chamber hypertrophy? / 是否有心腔肥厚？ | Structural measurement such as echocardiography, with the applicable clinical definition and body-size adjustment. The PTB-XL HYP target follows ECG statements. / 依適用臨床定義與體型校正採心臟超音波等結構量測；PTB-XL 的 HYP 依心電圖敘述定義。 |
| Is there a possible posterior ECG finding? / 是否可能有後壁心電圖發現？ | Additional measured V7–V9 and clinical ischemia assessment. To test reconstruction, save the paired standard and posterior traces. / 加錄實測 V7–V9 並進行臨床缺血評估；若要檢驗重建，則保留配對的標準與後壁波形。 |
| Is potassium abnormal? / 血鉀是否異常？ | A laboratory value with specimen type, collection time, quality and treatment context. / 具檢體類型、採集時間、品質及治療情境的實驗室結果。 |

Table sources / 表格來源 [1,5–9].

**Worked interpretation / 判讀算例.** An ECG in a historical dataset has CD and STTC annotations. First check whether QRS activation itself is abnormal and whether ST–T changes follow that activation pattern. Then establish which endpoint is asked for. Reproducing the archive's label requires faithful code mapping. Evaluating acute ischemia would additionally require an appropriate reference, contemporaneous clinical information and a protocol for secondary repolarization changes. This distinction prevents confusion between annotation agreement and an adjudicated clinical outcome. [2–5,9]  
若歷史資料中的 ECG 同時有 CD 與 STTC 標註，先查核 QRS 活化本身是否異常，並觀察 ST–T 變化是否伴隨此活化型態，再確定本次要判定哪一個終點。若要重現封存標籤，需要忠實的代碼映射；評估急性缺血則還需要適當參考證據、同時段臨床資訊以及處理次發性復極變化的流程。區分這些情況可避免把與標註的一致性等同於經臨床審定的結果。[2–5,9]

## References / 參考資料

1. Kligfield et al. ECG recording, placement and technology. / 心電圖記錄、電極放置及技術。[DOI 10.1161/CIRCULATIONAHA.106.180200](https://doi.org/10.1161/CIRCULATIONAHA.106.180200)
2. O'Keefe, Hammill, Freed and Pogwizd. The Complete Guide to ECGs, 3rd ed., interpretation and ECG criteria sections. / 第三版心電圖教科書，判讀與 ECG 準則章節。ISBN 978-0-7637-6405-0.
3. Surawicz et al. ECG conduction disturbances. / 心電圖傳導異常科學聲明。[DOI 10.1161/CIRCULATIONAHA.108.191095](https://doi.org/10.1161/CIRCULATIONAHA.108.191095)
4. Rautaharju et al. ST, T, U and QT standardization. / ST、T、U 及 QT 標準化。[DOI 10.1161/CIRCULATIONAHA.108.191096](https://doi.org/10.1161/CIRCULATIONAHA.108.191096)
5. ESC/ACC/AHA/WHF Task Force. Fifth Universal Definition of Myocardial Infarction (2026). / 第五版心肌梗塞通用定義。[DOI 10.1093/eurheartj/ehag101](https://doi.org/10.1093/eurheartj/ehag101)
6. Lindner et al. Acute hyperkalemia and ECG findings, KDIGO conference report. / KDIGO 急性高血鉀及心電圖發現會議報告。[DOI 10.1097/MEJ.0000000000000691](https://doi.org/10.1097/MEJ.0000000000000691)
7. Hancock et al. ECG findings associated with cardiac chamber hypertrophy. / 心腔肥厚相關的心電圖發現。[DOI 10.1161/CIRCULATIONAHA.108.191097](https://doi.org/10.1161/CIRCULATIONAHA.108.191097)
8. Rao et al. 2025 ACC/AHA acute coronary syndromes guideline. / 2025 ACC/AHA 急性冠心症指引。[DOI 10.1161/CIR.0000000000001309](https://doi.org/10.1161/CIR.0000000000001309)
9. Wagner et al. PTB-XL diagnostic label structure. / PTB-XL 診斷標籤結構。[DOI 10.1038/s41597-020-0495-6](https://doi.org/10.1038/s41597-020-0495-6)
