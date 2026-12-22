# 2. Your ECG and signal quality / 心電圖檢查與訊號品質

[Chapter 1 / 第一章](01-heart-electricity.md) · [General population / 一般讀者](README.md) · [Chapter 3 / 第三章](03-report-and-research-labels.md) · [Technical chapter / 技術章節](../technicians/02-electrodes-and-acquisition.md)

## From a skin electrode to a line on the screen / 從皮膚電極到畫面上的線條

During a standard resting ECG, a trained operator places electrodes on the limbs and chest, records a short tracing and checks the signal. The diagnostic device measures the voltage differences it receives through the electrodes. A conventional calibration setting is 25 mm per second horizontally and 10 mm per mV vertically. The settings on a particular report determine how its grid should be read. [1]  
進行標準靜態心電圖檢查時，受過訓練的操作人員會在四肢及胸部放置電極、記錄短時間的波形並檢查訊號。診斷用儀器透過電極量測接收到的電位差。常用校正設定為橫向每秒 25 毫米、縱向每毫伏 10 毫米；閱讀個別報告的格線時，應以該份報告標示的設定為準。[1]

```mermaid
flowchart TD
    H["Electrical heartbeat / 心臟電活動"] --> E["Skin contacts / 皮膚電極"]
    E --> S["Voltage samples / 電壓取樣值"]
    S --> W["Screen or paper trace / 螢幕或紙本波形"]
    W --> Q{"Signal clear? / 訊號清楚？"}
    Q -->|"Yes / 是"| R["Clinical review / 臨床判讀"]
    Q -->|"Unclear / 不清楚"| C["Check recording conditions / 檢查記錄條件"]
    C --> E
```

*Figure 1. Simplified ECG recording and signal quality check. [1]*  
*圖 1。心電圖記錄與訊號品管的簡化流程。[1]*

## Common recording problems / 常見的記錄問題

An artifact is a change introduced by recording conditions. Motion can pull on a contact and move the baseline. Shivering or muscle tension can add fine, fast oscillations. An incorrectly positioned electrode can change the shape of a tracing even when the person is still. Checking electrode placement and repeating a poor-quality recording can help clarify the finding. [1–2]  
偽影是因記錄條件而產生的變化。移動可能拉扯電極，使基線偏移；發抖或肌肉緊繃可能加入細小而快速的波動；即使受檢者保持不動，電極位置錯誤也可能改變波形。確認電極位置並重錄品質不佳的波形，有助於釐清發現。[1–2]

| What you might see / 可能看到的現象 | One possible explanation / 一種可能原因 |
|---|---|
| The whole line drifts slowly up and down. / 整條線緩慢上下移動。 | Breathing or contact motion can shift the baseline. / 呼吸或電極移動可能使基線漂移。 |
| Fine, rapid, irregular wiggles. / 出現細小且快速不規則的波動。 | Muscle activity can add noise. / 肌肉活動可能引入雜訊。 |
| A sudden step or interruption. / 波形突然跳階或中斷。 | A contact or cable can move. / 電極或導線可能移動。 |
| Different-looking waves in a repeat recording. / 重錄後的波形不同。 | Placement, settings, recording time and the person's condition all deserve review. / 電極位置、設定、記錄時間及受檢者狀況均值得核對。 |

Table source / 表格來源 [1–2].

Computer filters can reduce some noise. A very strong filter can also change a part of the waveform clinicians want to inspect. The thesis filtered stored signals for a clearly defined research task and recorded its settings so the study can be checked. It started from ten-second recordings at 500 samples per second in each lead, then used 250 samples per second in the classification input. [1,3–4]  
電腦濾波可以減少部分雜訊。過強的濾波也可能改變臨床人員需要觀察的波形。論文為特定研究任務處理已記錄的訊號，並保留完整設定以利查核。每個導程的十秒來源記錄原本每秒取樣 500 次，分類輸入則為每秒 250 次。[1,3–4]

**Worked example / 算例.** On a report marked 25 mm/s and 10 mm/mV, a small 1-mm square represents 0.04 s across and 0.10 mV up. Five small horizontal squares represent 0.20 s. [1]  
在標示 25 mm/s 與 10 mm/mV 的報告上，一個 1 毫米小格橫向代表 0.04 秒，縱向代表 0.10 毫伏。五個橫向小格合計為 0.20 秒。[1]

## References / 參考資料

1. Kligfield et al. Clinical ECG recording, gain, sampling and filtering. / 臨床心電圖記錄、增益、取樣與濾波。[DOI 10.1161/CIRCULATIONAHA.106.180200](https://doi.org/10.1161/CIRCULATIONAHA.106.180200)
2. Society for Cardiological Science and Technology. Recording a standard 12-lead ECG. / 標準 12 導程心電圖記錄指南。[Clinical guideline / 臨床指南](https://www.bmj.com/sites/default/files/response_attachments/2016/09/CAC_SCST_Recording_a_12-lead_ECG_final_version_2014_CS2v2.0.pdf)
3. Wagner et al. PTB-XL v1.0.3. / 專案資料集版本。[DOI 10.13026/kfzx-aw45](https://doi.org/10.13026/kfzx-aw45)
4. Thesis signal processing and quality checks. / 論文訊號處理與品管。[Frozen preprocessing / 凍結前處理](../../preprocessing.md)
