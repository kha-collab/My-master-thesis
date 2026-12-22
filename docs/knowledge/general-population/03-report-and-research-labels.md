# 3. Clinical findings and research labels / 臨床發現與研究標籤

[Chapter 2 / 第二章](02-your-ecg-and-its-quality.md) · [General population / 一般讀者](README.md) · [Chapter 4 / 第四章](04-teaching-computers-to-read-ecgs.md) · [Technical chapter / 技術章節](../technicians/04-ptb-xl-data-and-labels.md)

## What a clinician looks for / 臨床人員會看哪些資訊

Clinicians first assess tracing quality, then look at rate, rhythm, intervals and how the wave shapes change across the leads. Symptoms, examination, prior tracings and the time the ECG was recorded can alter interpretation. A comparison with an older tracing can clarify whether a finding has appeared recently. When acute myocardial infarction is suspected, the clinical diagnosis uses evidence of acute heart-muscle injury together with evidence of ischemia. Blood tests such as troponin, repeat ECGs and imaging supply different parts of that evidence. [1–3]  
臨床人員先評估波形品質，再觀察心率、節律、各間期及波形在不同導程間如何變化。症狀、理學檢查、過去紀錄及心電圖記錄時間，都可能改變判讀。與舊波形比較可協助釐清某項發現是否新出現。懷疑急性心肌梗塞時，臨床診斷需結合急性心肌損傷與心肌缺血的證據。肌鈣蛋白等抽血檢驗、重複心電圖及影像各可提供不同資訊。[1–3]

## Five labels used in the thesis / 論文使用的五個標籤

The project uses five broad groups from ECG annotations in PTB-XL. A tracing can be assigned more than one label. The table explains what each group describes and what additional clinical information can help. The groups summarize recorded ECG patterns. [2,4–7]  
本專案使用 PTB-XL 心電圖標註的五大類別，一筆心電圖可有多個標籤。下表說明各類別指涉的內容，以及還有哪些臨床資訊可協助判讀。這些類別概括的是已記錄的心電圖型態。[2,4–7]

| Research label / 研究標籤 | Meaning in the data / 資料中的意義 | Related clinical evidence / 相關臨床證據 |
|---|---|---|
| NORM | Recorded ECG classified in the normal superclass. / 該筆心電圖被標註在正常類別。 | A brief tracing describes the interval that was captured. For intermittent symptoms, timing and longer monitoring may matter. / 短時間紀錄反映當時取得的片段；間歇性症狀可能需要考量發作時間與較長時間的監測。 |
| MI | ECG annotation associated with a myocardial infarction pattern. / 與心肌梗塞型態有關的心電圖標註。 | Symptoms, serial troponin, repeat ECG and imaging can help establish whether injury is acute and ischemic. / 症狀、連續肌鈣蛋白檢驗、重複心電圖與影像可協助判定是否有急性缺血性損傷。 |
| STTC | ST-segment or T-wave changes. / ST 段或 T 波變化。 | Similar changes have several possible causes. Distribution across leads and the clinical situation help distinguish them. / 相似的變化可能有多種成因，導程分布與臨床情境有助鑑別。 |
| CD | A conduction-disturbance pattern. / 傳導異常型態。 | Wave timing and shape, symptoms and prior recordings help characterize the finding. / 波形時序與形狀、症狀及舊紀錄可協助判定異常的性質。 |
| HYP | An ECG pattern associated with cardiac chamber hypertrophy. / 與心腔肥厚有關的心電圖型態。 | Echocardiography can measure the relevant chamber and wall dimensions when clinically indicated. / 有臨床適應症時，可用心臟超音波量測相關心腔與心壁尺寸。 |

Table sources / 表格來源 [1–7].

**Worked example / 算例.** If an older tracing carries MI and CD annotations, the model can output a score for both. During a visit for new chest discomfort, clinical staff still evaluate whether there is a new event, using the person's symptoms, timing and other tests. [2,4,7]  
如果一筆舊心電圖同時有 MI 與 CD 標註，模型可對兩類分別給分。如果當事人因新出現的胸部不適就診，臨床團隊仍需依症狀、發作時間與其他檢查評估是否有新發事件。[2,4,7]

## References / 參考資料

1. Kligfield et al. ECG technology and interpretation context. / 心電圖技術與判讀情境。[DOI 10.1161/CIRCULATIONAHA.106.180200](https://doi.org/10.1161/CIRCULATIONAHA.106.180200)
2. ESC/ACC/AHA/WHF Task Force. Fifth Universal Definition of Myocardial Infarction (2026). / 第五版心肌梗塞通用定義。[DOI 10.1093/eurheartj/ehag101](https://doi.org/10.1093/eurheartj/ehag101)
3. Rao et al. 2025 ACC/AHA acute coronary syndromes guideline. / 急性冠心症指引。[DOI 10.1161/CIR.0000000000001309](https://doi.org/10.1161/CIR.0000000000001309)
4. Wagner et al. PTB-XL data descriptor and diagnostic label hierarchy. / 資料集及診斷標籤階層。[DOI 10.1038/s41597-020-0495-6](https://doi.org/10.1038/s41597-020-0495-6)
5. Rautaharju et al. ST, T, U and QT standardization. / ST、T、U 與 QT 標準化。[DOI 10.1161/CIRCULATIONAHA.108.191096](https://doi.org/10.1161/CIRCULATIONAHA.108.191096)
6. Surawicz et al. Conduction disturbances, and Hancock et al. ECG findings of chamber hypertrophy. / 傳導異常與心腔肥厚的心電圖發現。[DOI 10.1161/CIRCULATIONAHA.108.191095](https://doi.org/10.1161/CIRCULATIONAHA.108.191095) · [DOI 10.1161/CIRCULATIONAHA.108.191097](https://doi.org/10.1161/CIRCULATIONAHA.108.191097)
7. Project prediction task and analytic evidence. / 專案預測任務與分析證據。[Thesis overview / 論文總覽](../../../README.md) · [Notebook 15 / 第 15 號筆記本](../../notebook15_evidence.md)
