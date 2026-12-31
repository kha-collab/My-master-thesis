# Figure notes and provenance / 圖例說明與來源

[Textbook / 教材首頁](../README.md) · [Notebook figure gallery / 筆記本圖集](../../../notebook_figures.md)

| Figure / 圖 | Construction / 產生方式 | Interpretation / 解讀 |
|---|---|---|
| [Gain and counts / 增益與計數](gain-and-counts.png) | Original chart of fabricated counts [0, 120, 500, 180, 0, −120, 0] at 4 ms increments. The two curves use zero baseline and 1,000 or 200 counts/mV. / 原創圖，虛構計數間隔 4 毫秒，兩曲線採零基線及 1,000 或 200 計數／mV。 | The same counts can map to different voltages. The +2 mV limit is illustrative. / 相同計數可對應不同電壓；+2 mV 為示範顯示上限。 [V.1](../05_signal_processing/01-sampling-filters-calibration.md) |
| [Aliasing at 250 Hz / 250 Hz 取樣的混疊](aliasing-250hz.png) | Original chart of synthetic cosines with zero initial phase at 160 Hz and 90 Hz, sampled every 4 ms. / 原創圖，以每 4 毫秒取樣合成的零起始相位 160 Hz 與 90 Hz 餘弦波。 | Black sample points are shared even though the continuous curves differ. / 黑色取樣點相同，連續曲線不同。 [V.1](../05_signal_processing/01-sampling-filters-calibration.md) |
| [Single-beat schematic / 單心搏示意](../../general-population/synthetic-ecg-beat.svg) | Existing original educational schematic from the knowledge section. / 沿用知識專區原創教學示意。 | Shows component names using a fabricated trace. / 以虛構波形說明構件名稱。 [I.1](../01_anatomy_physiology/01-heart-cells-and-ecg.md) |
| [Candidate C color and gray / Candidate C 彩色及灰階](../../../notebook_figures.md) | Reused public thesis figure derived from PTB-XL v1.0.3, licensed CC BY 4.0. The gallery documents the project rendering and source attribution. / 沿用自 PTB-XL v1.0.3 衍生的論文公開圖，CC BY 4.0 授權；圖集記錄專案繪圖及來源。 | Existing training-rendering example with per-lead scaling. / 既有訓練繪圖例，採逐導程縮放。 [VIII.1](../08_deep_learning_architectures/01-convolutional-networks-for-ecg.md) |

The chapter diagrams of conduction, convolution and verification were drawn for the textbook. Sources are listed in the [reference register / 引用登錄](../references.md).  
傳導、卷積及查核流程圖為本教材繪製；引用來源見查核登錄。
