# 1. Electrophysiology and lead geometry / 電生理與導程幾何

[Technicians and research staff / 技術與研究人員](README.md) · [Chapter 2 / 第二章](02-electrodes-and-acquisition.md) · [General track / 一般讀者](../general-population/01-heart-electricity.md)

## From an action potential to a body-surface signal / 從動作電位到體表訊號

A resting ventricular myocyte has an electrical gradient across its membrane. Rapid sodium entry is a major contributor to the phase-0 upstroke in working ventricular muscle. Calcium entry and outward potassium currents shape the plateau, and outward potassium currents contribute to repolarization. Pacemaker cells have different inward currents and spontaneous diastolic depolarization. A body-surface ECG records the summed extracellular effect of spatially distributed cardiac sources. Local action-potential timing, propagation and torso conduction all influence the signal. [1–3]  
靜止狀態下，心室肌細胞膜內外有電梯度。工作型心室肌第 0 期的快速上升主要由鈉離子內流促成。鈣離子內流與鉀離子外流共同塑造高原期，鉀離子外流也參與復極。節律點細胞具有不同的內向電流，並會自發性舒張期去極化。體表心電圖記錄心臟內分布於各處的電源在細胞外所形成的總體效應。局部動作電位時序、傳播及軀幹導電特性都會影響訊號。[1–3]

In normal sinus activation, the sequence proceeds from the sinus node through the atria and AV node, then through the His bundle, its branches and the Purkinje network. The P wave reflects atrial depolarization. The QRS reflects ventricular depolarization. The ST segment is usually close to baseline under typical conditions while much ventricular tissue occupies the plateau phase. Spatially varying recovery contributes to the T wave. Atrial repolarization is typically obscured by ventricular activity on a standard surface ECG. [1–2,4]  
正常竇性活化依序經竇房結、心房、房室結，再經希氏束、左右束支及浦肯野纖維網傳播。P 波反映心房去極化，QRS 波群反映心室去極化。一般情況下，多數心室肌處於高原期時，ST 段接近基線；心室不同區域的復極時序差異參與形成 T 波。標準體表心電圖上的心房復極通常被心室活動掩蓋。[1–2,4]

| Time or feature / 時間或特徵 | Define it on a waveform / 波形上的定義 | Why the distinction matters / 為何要區分 |
|---|---|---|
| PR interval / PR 間期 | P onset to QRS onset. / P 波起點至 QRS 起點。 | Includes atrial activation and conduction toward the ventricles. / 包含心房活化及通往心室的傳導時間。 |
| QRS duration / QRS 時限 | Earliest ventricular onset to latest ventricular end as available on the leads reviewed. / 以受閱導程可見的最早心室活化起點至最晚終點衡量。 | Waveform width and morphology inform conduction-pattern assessment. / 時限與型態有助於評估傳導模式。 |
| J point and ST / J 點與 ST 段 | The J point marks the QRS–ST junction. / J 點為 QRS 與 ST 段交界。 | Small baselines, timing conventions and filters change measured ST deviation. / 基線、測量時間點與濾波方式都會影響 ST 偏移量。 |
| QT interval / QT 間期 | QRS onset to T-wave end. / QRS 起點至 T 波終點。 | Rate correction, lead choice and T/U morphology affect interpretation. / 心率校正、導程選擇及 T/U 波形態會影響解讀。 |
| RR interval / RR 間期 | Time between consecutive R-wave fiducials. / 連續 R 波基準點之間的時間。 | The interval supports rate and rhythm measurements. / 可用於估計心率及量測節律。 |

Table sources / 表格來源 [1–2,4–5].

## A forward model and what a lead measures / 正向模型與導程的量測意義

A useful approximation treats the torso as a quasi-static volume conductor. With electric potential $\phi$, effective conductivity $\sigma$, and impressed source current density $\mathbf{J}_s$, charge conservation gives $\nabla\cdot(\sigma\nabla\phi)=\nabla\cdot\mathbf{J}_s$ when the total current is written as $\mathbf{J}_s-\sigma\nabla\phi$. This conceptual model explains why tissue conductivity, heart orientation and electrode location affect the same electrical event. A lead measures a potential difference or weighted combination of differences at the body surface. [2–3]  
一種常用近似是把軀幹視為準靜態容積導體。令電位為 $\phi$、有效導電率為 $\sigma$、源電流密度為 $\mathbf{J}_s$。將總電流寫為 $\mathbf{J}_s-\sigma\nabla\phi$ 時，電荷守恆得到 $\nabla\cdot(\sigma\nabla\phi)=\nabla\cdot\mathbf{J}_s$。這個模型說明為什麼組織導電率、心臟方向與電極位置會影響同一次電活動的記錄。導程量測的是體表電位差，或若干電位差的加權組合。[2–3]

An equivalent dipole and a lead vector give useful intuition. Their dot product is largest in magnitude when aligned and near zero when perpendicular. The dipole is a simplification of a distributed source. A precordial wave depends on electrode position, the reference and the conductor, and a numerical row index is a modeling coordinate. [2–3]  
等效偶極與導程向量可提供直觀理解：兩者同向或反向時內積絕對值較大，接近垂直時內積接近零。偶極是對分布式電源的簡化。胸前導程波形取決於電極位置、參考電位與容積導體；影像列索引則是模型使用的座標。[2–3]

![Limb-lead axes I, II, III, aVR, aVL and aVF in the conventional frontal plane / 慣用額面座標中的六條肢體導程軸](limb-lead-axes.svg)

*Figure 1. Conventional positive limb-lead directions in the frontal plane. Angles summarize lead geometry. [2]*  
*圖 1。額面肢體導程的慣用正向軸，角度用來概括導程幾何。[2]*

## Lead equations / 導程公式

Let $R$, $L$ and $F$ be the right-arm, left-arm and left-leg electrode potentials. Simultaneous ideal limb leads satisfy $I=L-R$, $II=F-R$, and $III=F-L$. Their augmented counterparts are $aVR=R-(L+F)/2$, $aVL=L-(R+F)/2$, and $aVF=F-(R+L)/2$. Wilson's central terminal is $(R+L+F)/3$. Each precordial lead $V_j$ measures its chest electrode relative to that reference. The right-leg electrode commonly serves common-mode control. [2]  
令 $R$、$L$ 及 $F$ 分別代表右臂、左臂、左腿電位。理想同步量測的肢體導程符合 $I=L-R$、$II=F-R$ 及 $III=F-L$。增強肢體導程分別為 $aVR=R-(L+F)/2$、$aVL=L-(R+F)/2$、$aVF=F-(R+L)/2$。Wilson 中央端為 $(R+L+F)/3$；各胸前導程 $V_j$ 是其胸壁電極與中央端之間的電位差。右腿電極常用於共模控制。[2]

**Worked example / 算例.** With $I=0.20$ mV and $II=0.50$ mV at one time point, $III=0.30$ mV, $aVR=-0.35$ mV, $aVL=-0.05$ mV and $aVF=0.40$ mV. The six limb channels span two independent limb differences. Algebraic agreement can detect some file or lead errors. Consistently swapped electrodes can still produce internally consistent equations, so correct placement also needs independent checks. [2,6]  
某一取樣點若 $I=0.20$ mV、$II=0.50$ mV，則 $III=0.30$ mV、$aVR=-0.35$ mV、$aVL=-0.05$ mV，且 $aVF=0.40$ mV。六個肢體導程由兩個獨立的肢體電位差構成。代數一致性可找出部分檔案或導程錯誤；如果電極被一致地對調，公式仍可能成立，因此正確放置也要以獨立方式核對。[2,6]

## Precordial landmarks and clinical counterparts / 胸前定位與臨床對應

| Lead / 導程 | Standard chest landmark / 標準胸壁定位 |
|---|---|
| V1 | Fourth intercostal space, right sternal border. / 胸骨右緣第四肋間。 |
| V2 | Fourth intercostal space, left sternal border. / 胸骨左緣第四肋間。 |
| V3 | Halfway between V2 and V4. / V2 與 V4 的中點。 |
| V4 | Fifth intercostal space at left midclavicular line. / 左鎖骨中線第五肋間。 |
| V5 | Left anterior axillary line, level with V4. / 左前腋線，與 V4 同高。 |
| V6 | Left midaxillary line, level with V4. / 左中腋線，與 V4 同高。 |

Table source / 表格來源 [2].

Lead groups aid localization. II, III and aVF give inferior views. I, aVL, V5 and V6 are commonly considered lateral views. V1–V4 cover predominantly anterior precordial perspectives with overlap. Chest anatomy and cardiac position vary, so anatomical localization relies on the pattern across leads and the clinical setting. For a related extended view, see [posterior leads / 後壁導程](09-posterior-lead-reconstruction.md). [2,4–5]  
導程群組有助於定位。II、III 及 aVF 提供下壁視角；I、aVL、V5、V6 常被視為側壁視角；V1–V4 主要涵蓋前胸視角，彼此有所重疊。由於胸部解剖與心臟位置因人而異，解剖定位需要綜合多導程的型態與臨床情境。延伸視角見後壁導程章。[2,4–5]

## References / 參考資料

1. OpenStax. Cardiac muscle, conduction and ECG. / 心肌、傳導與心電圖。[Anatomy and Physiology 2e / 解剖生理學](https://openstax.org/books/anatomy-and-physiology-2e/pages/19-2-cardiac-muscle-and-electrical-activity)
2. Kligfield et al. AHA/ACCF/HRS ECG technology and clinical electrode standardization. / 心電圖技術與臨床電極定位標準。[DOI 10.1161/CIRCULATIONAHA.106.180200](https://doi.org/10.1161/CIRCULATIONAHA.106.180200)
3. Rudy. The Forward Problem of Electrocardiography Revisited. / 重新檢視心電圖正向問題。[DOI 10.1161/CIRCEP.115.003056](https://doi.org/10.1161/CIRCEP.115.003056)
4. Rautaharju et al. ST, T, U and QT. / ST 段、T 與 U 波及 QT 間期。[DOI 10.1161/CIRCULATIONAHA.108.191096](https://doi.org/10.1161/CIRCULATIONAHA.108.191096)
5. Surawicz et al. Intraventricular conduction disturbances. / 心室內傳導異常。[DOI 10.1161/CIRCULATIONAHA.108.191095](https://doi.org/10.1161/CIRCULATIONAHA.108.191095)
6. Thesis limb identity checks and their scope. / 論文肢體導程恆等式檢查及其範圍。[Notebook 12 / 第 12 號筆記本](../../notebook12_qc.md)
