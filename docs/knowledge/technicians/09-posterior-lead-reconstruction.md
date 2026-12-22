# 9. Posterior-lead reconstruction / 後壁導程重建

[Chapter 8 / 第八章](08-explainable-ai.md) · [Technical contents / 技術目錄](README.md) · [Chapter 10 / 第十章](10-ecg-and-potassium.md)

## Clinical reason to measure the posterior chest / 為何要量測後胸壁

Standard anterior leads may show reciprocal changes when posterior or inferolateral myocardium is ischemic. Acute coronary syndrome guidelines discuss measured V7–V9 when posterior involvement or left circumflex occlusion is suspected, particularly when standard leads show relevant anterior ST depression. Interpretation depends on symptoms, serial assessment, patient factors and the clinical reference standard. In a typical extended setup, the three posterior electrodes share the horizontal level of V6. [1–3]  
後壁或下外側心肌缺血時，標準前胸導程可能出現鏡像變化。急性冠心症指引指出，懷疑後壁受累或左迴旋支阻塞時，可加錄實測 V7–V9，尤其在標準導程出現相關前胸 ST 段壓低時。解讀需考量症狀、連續評估、病人因素及臨床參考標準。典型延伸導程配置中，三個後胸電極與 V6 位在同一水平。[1–3]

| Lead / 導程 | Typical left posterior landmark / 常用左後胸壁位置 |
|---|---|
| V7 | Posterior axillary line. / 後腋線。 |
| V8 | Midscapular line. / 肩胛中線。 |
| V9 | Paraspinal region. / 脊柱旁。 |

Table sources / 表格來源 [1,3].

## Derivation as a linear estimation problem / 把重建視為線性估計問題

Write the eight independent standard traces at time $t$ as a vector $\mathbf{x}(t)$ in the order I, II, V1–V6. A fixed projection uses a $3\times8$ coefficient matrix $W$ to produce $\hat{\mathbf{y}}(t)=W\mathbf{x}(t)$ in mV for V7–V9. Dependent limb channels can be reconstructed algebraically from I and II, while the desired posterior leads are additional electrode views. A linear estimator assumes some stability of the relationship among torso potentials. The relationship varies with geometry, registration, measured-lead noise and patient physiology. If one input lead has an offset step, its coefficient can transmit the step to several outputs. [2–5]  
把時點 $t$ 的八個獨立標準導程依 I、II、V1–V6 順序組成 $\mathbf{x}(t)$。固定投影以 $3\times8$ 係數矩陣 $W$ 得到 $\hat{\mathbf{y}}(t)=W\mathbf{x}(t)$，作為 V7–V9 的估計波形，單位為 mV。相依的肢體導程可由 I 與 II 代數重建；後壁導程則是額外電極位置的視角。線性估計假設軀幹各處電位的關係具有一定穩定性；實際關係可能隨幾何、對齊、實測導程雜訊及生理差異而改變。若某個輸入導程出現基線階躍，其係數可能把階躍帶到數個輸出。[2–5]

| Available data or study / 可用資料或研究 | Measurement scope / 量測範圍 | Valid research question / 可回答的問題 |
|---|---|---|
| PTB-XL v1.0.3 / PTB-XL 第 1.0.3 版 | Standard 12 waveforms and labels. / 標準 12 導程波形與標籤。 | Input QC, synthetic-output plausibility or internal classification. / 輸入品管、合成輸出的合理性或內部分類。 |
| PTB Diagnostic / PTB 診斷資料庫 | Standard 12 leads and measured orthogonal Frank X, Y, Z. / 標準 12 導程及實測正交 Frank X、Y、Z。 | Test estimation of measured Frank XYZ, with an evaluation defined for that target. / 若為該目標制訂評估，可檢驗實測 Frank XYZ 的估計能力。 |
| Simultaneous standard and posterior ECGs / 同步標準與後壁心電圖 | Measured V7–V9 on the same patient and time axis as standard leads. / 同一病人、同一時間軸上的實測 V7–V9 與標準導程。 | Test paired V7–V9 waveform fidelity, especially ST and morphology. / 檢驗配對 V7–V9 的波形忠實度，特別是 ST 段與形態。 |
| Clinically adjudicated ischemia cohort / 經臨床判定的缺血群體 | Defined emergency-use setting with reference adjudication and relevant standard and posterior recordings. / 定義清楚的急診使用情境、參考判定及相關標準與後壁心電圖。 | Quantify incremental clinical diagnostic performance at relevant operating points. / 估計指定操作點的額外臨床診斷效能。 |

Table sources / 表格來源 [1,3–6].

## Notebook 12 quality review / 第 12 號筆記本品管

Notebook 12's posterior path directly decoded native 500 Hz records to mV using the WFDB header and used the eight-lead fixed projection. Candidate C test inference in that notebook used the separate frozen 250 Hz path. The posterior cache included 21,387 analytic ECGs in 168 chunks. A full-trace maximum absolute amplitude screen found 38 above 20 mV, with seven above 50 mV and four above 100 mV. All 38 were reviewed and retained in the research cache. Their thresholds are project review flags for synthetic signals. [5,7]  
第 12 號筆記本的後壁流程直接依 WFDB 檔頭將原生 500 Hz 記錄換算為 mV，並採八導程固定投影。同本筆記本的 Candidate C 測試推論則走另一條凍結的 250 Hz 流程。後壁快取收錄 21,387 筆分析用心電圖，分成 168 區塊。以全段最大絕對振幅篩檢，發現 38 筆超過 20 mV，其中七筆超過 50 mV、四筆超過 100 mV。38 筆皆經複核並留在研究快取。這些門檻用於專案的合成訊號複核。[5,7]

The source-only plots and ledger support descriptive QC. They record baseline shifts, drift, brief transients and other visual tags. A tag can coexist with other tags, and what caused each derived excursion remains uncertain. Six limb identity examples assess algebraic consistency. The recorded absence of exact digital-rail hits, together with the header review, narrows the digital clipping evidence. Waveform validity is still unestablished without measured posterior references. [5,7]  
僅來源波形的圖及複核表提供描述性品管證據，包括基線跳移、漂移、短暫瞬變及其他視覺標記。同一筆可以有多個標記，每個衍生異常振幅的成因仍不確定。六個肢體導程恆等式範例評估的是代數一致性。核對檔頭及未找到恰等於數位量程極值的樣點，讓數位削波的證據範圍更明確；波形效度仍有待與實測後壁導程比較。[5,7]

## From fidelity to diagnostic benefit / 從波形忠實度到診斷效益

For signal-level validation, acquire simultaneous measured V7–V9 where feasible. Record lead placement, polarity, gain, sampling, device and context. Align timestamps and voltage scales with a prespecified rule. Define whether the unit is a beat, ECG or patient. Compare bias, MAE/RMSE, correlation, signal coverage and prespecified interval or morphology measures. Set the ST baseline and each analysis time relative to the J point. Bland–Altman bias and limits of agreement describe differences in physical units under an appropriate design. Repeated measures from a patient require cluster-aware agreement and uncertainty methods. [3,8]  
波形層級驗證宜在可行時同步取得實測 V7–V9。記錄電極位置、極性、增益、取樣、設備及情境，依預設規則對齊時間戳與電壓尺度，並明訂分析單位是心搏、心電圖或病人。比較偏差、MAE、RMSE、相關性、訊號涵蓋率，以及預先定義的間期或形態量測。ST 段需明定基線及各時間點與 J 點的關係。採適當設計時，Bland–Altman 平均偏差與一致性界限可用物理單位呈現差異，同一病人有重複量測時，需採可處理群集的協議與不確定性方法。[3,8]

![Two synthetic waveforms with perfect correlation and systematic voltage offset / 兩條完全相關但存在系統性電壓偏差的合成波形](waveform-agreement.svg)

*Figure 1. Original teaching example. Adding 0.10 mV to every sample preserves correlation and produces a 0.10 mV mean difference, MAE and RMSE. [8]*  
*圖 1。原創教學例。對每個樣本增加 0.10 mV 會保留相關性，但造成 0.10 mV 的平均差、MAE 及 RMSE。[8]*

Setoguchi et al. obtained simultaneous references in 26 PCI patients during controlled balloon-induced ischemia. Their system used an inverse-Dower-derived vector and patient-specific correction. The reported per-lead correlations for ST deviation were 0.89, 0.86 and 0.83 for V7, V8 and V9. Their diagnostic comparison was exploratory, and the setting, algorithm and reference data differ from the thesis's fixed projection. For a separate clinical validation, define the intended population and adjudicate ischemia or coronary occlusion independently where possible. Compare standard assessment with and without the estimated leads, and quantify indeterminate results and harms at the specified operating point. [1,3,5,9]  
Setoguchi 等人在 26 位接受經皮冠狀動脈介入的病人，以球囊誘發受控缺血時取得同步參考導程。他們的系統使用逆 Dower 所衍生的向量與個人化修正。V7、V8、V9 的 ST 偏移相關係數分別為 0.89、0.86、0.83。其診斷比較屬探索性，場域、演算法與參考資料均與本論文的固定投影不同。獨立臨床驗證應先界定預定使用族群，並盡可能獨立判定缺血或冠狀動脈阻塞。比較標準評估有無加入估計導程的表現，並量化在指定操作點下的無法判定結果及可能傷害。[1,3,5,9]

## References / 參考資料

1. Rao et al. 2025 ACC/AHA acute coronary syndrome guideline. / 2025 ACC/AHA 急性冠心症指引。[DOI 10.1161/CIR.0000000000001309](https://doi.org/10.1161/CIR.0000000000001309)
2. Byrne et al. 2023 ESC acute coronary syndrome guideline. / 2023 ESC 急性冠心症指引。[DOI 10.1093/eurheartj/ehad191](https://doi.org/10.1093/eurheartj/ehad191)
3. Setoguchi et al. Comparison of measured and synthesized posterior leads during PCI-induced ischemia. / PCI 誘發缺血時的實測與合成後壁導程比較。[DOI 10.1016/j.jelectrocard.2026.154419](https://doi.org/10.1016/j.jelectrocard.2026.154419)
4. Kligfield et al. ECG technology and standard lead definitions. / 心電圖技術與標準導程定義。[DOI 10.1161/CIRCULATIONAHA.106.180200](https://doi.org/10.1161/CIRCULATIONAHA.106.180200)
5. Notebook 12. Native sampling, posterior projection and QC. / 原生取樣、後壁投影及品管。[Project source / 專案來源](../../notebook12_qc.md)
6. PhysioNet databases. / PhysioNet 資料庫。[PTB-XL DOI 10.13026/kfzx-aw45](https://doi.org/10.13026/kfzx-aw45) · [PTB Diagnostic DOI 10.13026/C28C71](https://doi.org/10.13026/C28C71)
7. Notebook 15. Verified ledger and remaining limitations. / 已核對的複核表及研究限制。[Evidence synthesis / 證據整合](../../notebook15_evidence.md)
8. Bland and Altman. Agreement between clinical measurement methods. / 臨床量測方法間的一致性。[DOI 10.1016/S0140-6736(86)90837-8](https://doi.org/10.1016/S0140-6736(86)90837-8)
9. ESC/ACC/AHA/WHF Task Force. Fifth Universal Definition of Myocardial Infarction. / 第五版心肌梗塞通用定義。[DOI 10.1093/eurheartj/ehag101](https://doi.org/10.1093/eurheartj/ehag101)
