# 6. Posterior leads and potassium / 後壁導程與血鉀

[Chapter 5 / 第五章](05-reading-the-thesis-results.md) · [General population / 一般讀者](README.md) · [Posterior-lead technical chapter / 後壁導程技術章節](../technicians/09-posterior-lead-reconstruction.md) · [Potassium technical chapter / 血鉀技術章節](../technicians/10-ecg-and-potassium.md)

## Can a computer estimate the view from the back? / 電腦能推估從背部量到的視角嗎？

Clinicians can add three leads called V7–V9 by recording from the back of the chest in selected situations. These views can help assess suspected injury to the back of the heart. The thesis explored calculating synthetic V7–V9 from standard leads. To find out how close the calculated wave is, the next study needs actual posterior leads measured at the same time or under a defined comparable protocol. Standard PTB-XL records contain the usual 12 leads. [1–4]  
在特定臨床情況下，醫療人員可從後胸壁加錄 V7–V9 三個導程，協助評估可能的心臟後壁損傷。論文探索如何由標準導程計算合成 V7–V9。若要確認計算波形有多接近實測波形，後續研究需要同時或依明確可比流程取得實測後壁導程。PTB-XL 的標準紀錄採用一般的 12 導程。[1–4]

## Can an ECG tell us the potassium level? / 心電圖能告訴我們血鉀值嗎？

Potassium helps control how heart cells generate and recover from electrical signals. Abnormal potassium can change the ECG, but the same kinds of changes can have other causes and some patients with abnormal potassium have few typical ECG findings. For an ECG-based estimate to be tested, researchers need a laboratory potassium result tied to the ECG by a reliable collection time. The thesis describes this as a separate future validation task. [5–7]  
鉀離子參與心肌細胞產生電訊號及電復極的過程。血鉀異常可能改變心電圖，但類似的改變也可能源自其他原因，有些血鉀異常的病人僅出現少數典型心電圖變化。若要檢驗心電圖估測血鉀的能力，研究者需要一筆可依可靠採血時間配對的實驗室血鉀值。論文將此列為另一項待驗證的研究任務。[5–7]

```mermaid
flowchart TD
    E["Standard ECG / 標準心電圖"] --> V["Estimate extra views / 推估額外導程"]
    E --> K["Estimate a lab value / 推估檢驗值"]
    V --> B["Compare with measured V7–V9 / 與實測 V7–V9 比較"]
    K --> L["Compare with timed potassium test / 與時間相符的血鉀檢驗比較"]
```

*Figure 1. The experiments share a starting point and require different reference measurements. [3–7]*  
*圖 1。兩項實驗可使用同類起始資料，但需要不同的參考量測。[3–7]*

| Word / 詞彙 | Plain-language meaning / 白話說明 |
|---|---|
| Measured / 實測 | Recorded by a sensor or tested in the laboratory. / 由感測器記錄或由實驗室檢驗。 |
| Synthetic lead / 合成導程 | A waveform calculated from other measured leads. / 由其他實測導程計算出的波形。 |
| Reference measurement / 參考量測 | A separately obtained result used to check an estimate. / 獨立取得、用來核對估計值的結果。 |
| Paired observation / 成對觀測 | Two related results linked to the same person and relevant time. / 同一人且在相關時間取得的兩項相關結果。 |

**Check your understanding / 自我檢核.** A study correctly assigns the MI annotation to many standard ECGs. What would it still need to check its synthetic V8? A measured V8 paired with the standard ECG, with time and voltage aligned, would let researchers compare the actual and estimated voltage traces. [3–4]  
如果研究能為許多標準心電圖正確判定 MI 標籤，還需要哪種資料來檢查合成 V8？需要與標準心電圖配對的實測 V8，且時間與電壓單位對齊，這樣才能比較實測及估計的電壓波形。[3–4]

## References / 參考資料

1. Rao et al. 2025 ACC/AHA acute coronary syndromes guideline, including posterior ECG acquisition. / 急性冠心症指引及後壁導程記錄建議。[DOI 10.1161/CIR.0000000000001309](https://doi.org/10.1161/CIR.0000000000001309)
2. Wagner et al. Standard 12-lead PTB-XL, v1.0.3. / 採標準 12 導程的 PTB-XL 第 1.0.3 版。[DOI 10.13026/kfzx-aw45](https://doi.org/10.13026/kfzx-aw45)
3. Notebook 12 source and synthetic posterior-lead quality review. / 第 12 號筆記本的來源波形及合成後壁導程品管。[Project evidence / 專案證據](../../notebook12_qc.md)
4. Study of paired measured and synthesized posterior leads during induced ischemia. / 誘發缺血期間配對實測及合成後壁導程的研究。[DOI 10.1016/j.jelectrocard.2026.154419](https://doi.org/10.1016/j.jelectrocard.2026.154419)
5. Lindner et al. KDIGO conference report on acute hyperkalemia. / KDIGO 急性高血鉀會議報告。[DOI 10.1097/MEJ.0000000000000691](https://doi.org/10.1097/MEJ.0000000000000691)
6. von Bachmann et al. ECG-based electrolyte prediction methods. / 以心電圖估測電解質的方法研究。[DOI 10.1038/s41598-024-65223-w](https://doi.org/10.1038/s41598-024-65223-w)
7. Project research branches and data policy. / 專案研究分支與資料政策。[Thesis overview / 論文總覽](../../../README.md) · [Data provenance / 資料來源追溯](../../data_provenance.md)
