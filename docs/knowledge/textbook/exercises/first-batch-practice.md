# First-batch practice set with solutions / 首批綜合練習與解答

[Textbook / 教材首頁](../README.md) · [Runnable examples / 可執行範例](../examples/README.md)

Work from the given numbers before reading the answers. All samples and probabilities below are fabricated.  
請先用題目所給資訊推算，再看解答。以下樣本與機率皆為虛構。

## 1. From electrical activation to a visible beat / 從電氣活化到可見心搏

Two leads record the same beat. The first shows an upward QRS and the second shows a downward QRS. Choose the most plausible explanation from the information given. A. Different electrical views. B. Ventricular activation starts at a different time for each lead. C. The ventricles contract in opposite directions.  
兩個導程記錄同次心搏。第一個導程的 QRS 朝上，第二個朝下。哪個解釋符合所知？A. 電氣視角不同。B. 各導程的心室活化起始時間不同。C. 心室分別朝相反方向收縮。

**Solution / 解答** · A. The leads record from different electrical directions. Use the acquisition timestamp and spatial reference when comparing two leads. ECG deflections reflect voltage and do not directly measure force or motion.  
A。同一電活動可由不同量測方向看到不同極性。比較導程時要核對擷取時點與空間參考；ECG 波形記錄電位差，無法直接量測力量或位移。 [I.1](../01_anatomy_physiology/01-heart-cells-and-ecg.md)

## 2. A peak can appear to clip / 波峰可能看來遭截斷

A waveform reaches 600 counts with a baseline of 100 counts. Compare a gain of 200 counts/mV with a gain of 1,000 counts/mV. Would either decoded value exceed a toy +2 mV display limit?  
某波形峰值為 600 計數，基線為 100 計數。比較每毫伏 200 與 1,000 計數兩種增益。是否有換算結果會超過教學中 +2 mV 的顯示上限？

**Solution / 解答** · Subtract 100 first. The 500-count difference becomes 2.50 mV or 0.50 mV. Only the larger value exceeds the toy limit. If a plot is clipped, inspect the numeric values and source metadata to determine why.  
先扣掉 100。兩種換算下，500 計數對應 2.50 mV 或 0.50 mV。只有較大的值超過教學上限。若繪圖截斷，應檢視數值與來源中繼資料再判斷原因。 [V.1](../05_signal_processing/01-sampling-filters-calibration.md)

## 3. Filtering and local feature recognition / 濾波與局部特徵辨識

Use the width-three filter $[-1,0,1]$ on the fabricated sequence $[1,1,3,2,2]$ at stride one with only complete windows. Which windows produce a positive output? How would adding a constant 10 to every input affect the outputs?  
以寬度三的濾波器 $[-1,0,1]$ 套用至虛構序列 $[1,1,3,2,2]$，步幅一，只比較完整視窗。哪些視窗輸出為正？若每個輸入加 10，輸出如何改變？

**Solution / 解答** · Outputs are 2, 1 and −1. Only the first two are positive. Adding 10 changes each input window by a constant times the sum of kernel weights. Those weights sum to zero, so the outputs agree. An actual CNN has trained weights and can learn sensitivity to constant changes.  
輸出為 2、1、−1，前兩窗為正。每窗加 10 的效果等於常數乘卷積核權重總和。此例權重和為零，因此輸出相同。實際 CNN 的權重由資料學得，可能對常數變動敏感。 [V.1](../05_signal_processing/01-sampling-filters-calibration.md) · [VIII.1](../08_deep_learning_architectures/01-convolutional-networks-for-ecg.md)

## 4. Keep training and evaluation distinct / 將訓練與評估區分

Two hospitals store ECGs as image and waveform versions. Some cases share both forms. You plan to compare models on the same test cohort. Which unit should you keep together when dividing records into training and test groups? Explain one additional metadata check.  
兩間醫院保存 ECG 的影像及波形版本，部分病例兩者皆有。你計畫於同一測試群體比較模型。切分訓練及測試時，應將何種單位一起分組？另說明一項中繼資料查核。

**Solution / 解答** · Group by patient across both forms and identify repeated recordings or site-dependent IDs. Verify the same target definitions and aligned source records for the paired prediction comparison. Evaluation data must remain separate from fitting and model choice if the goal is a truly held-out evaluation.  
兩種表示法皆應依病人分組，辨認重複紀錄及不同場域的身分欄位。成對比較預測時，核對兩者目標定義及來源紀錄對齊。若需真正的保留測試，評估資料須與擬合與選模分開。 [Notebook evidence / 筆記本證據](../../../notebook15_evidence.md) · [TRIPOD+AI](https://doi.org/10.1136/bmj-2023-078378)

## 5. A provenance decision / 來源追溯判斷

You have a documented hash for a protocol, a later reconstructed array and no recorded original training-array hash. Which statement is supported? A. The archived protocol can be checked against its recorded hash. B. The reconstructed array is the same file as the original training array. C. The model's clinical accuracy is verified.  
你有流程的雜湊、新重建的陣列，卻沒有原始訓練陣列的摘要。何者有證據支持？A. 可比較封存流程與其記錄摘要。B. 重建陣列與訓練原始檔案一致。C. 模型臨床準確度已驗證。

**Solution / 解答** · A. The hash identifies the specific artifact for which it was recorded. A valid protocol could have been used with several data exports. To make a historical binding claim, look for producer–consumer records or independently preserved identity evidence.  
A。雜湊可辨識當初記錄的特定產物。同一有效流程仍可能搭配不同資料匯出。若要建立歷史使用關係，應找產生及使用紀錄或獨立保存的身分證據。 [XI.1](../11_reproducibility_security/01-fingerprints-and-reproducibility.md) · [Micro-QC / 微型品管](../../../micro_qc_20261231.md)

[Source register / 來源登錄](../references.md)
