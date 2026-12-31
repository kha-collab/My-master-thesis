# Runnable teaching examples / 可執行教學範例

[Textbook / 教材首頁](../README.md) · [Practice / 練習](../exercises/first-batch-practice.md)

[learning_lab.py](learning_lab.py) contains four short demonstrations with invented ion concentrations, ADC counts, waveform samples and byte strings. It runs offline using the Python standard library and requires no research dataset. From a local copy of this textbook, run Python 3.9 or later.  
程式收錄四個短示範，使用虛構離子濃度、ADC 計數、波形樣本及位元組字串。可離線執行，只用 Python 標準函式庫，不需研究資料。將教材存到本機後，使用 Python 3.9 以上版本執行。

```bash
python docs/knowledge/textbook/examples/learning_lab.py
```

| Demonstration / 示範 | Key result / 主要結果 | Lesson / 章節 |
|---|---|---|
| Potassium equilibrium potential / 鉀平衡電位 | −94.96 mV and −76.45 mV with the two teaching concentrations. / 兩個教學濃度分別為 −94.96 mV 及 −76.45 mV。 | [I.1](../01_anatomy_physiology/01-heart-cells-and-ecg.md) |
| Signal count and sampling / 訊號計數及取樣 | 500 counts maps to 0.50 or 2.50 mV. The 160 Hz and 90 Hz cosines agree at 250 Hz sample instants in the exercise. / 500 計數對應 0.50 或 2.50 mV；練習的兩個餘弦波在 250 Hz 之取樣點一致。 | [V.1](../05_signal_processing/01-sampling-filters-calibration.md) |
| Sliding kernel / 滑動卷積核 | The three outputs are 8, 1 and −7. / 三個輸出為 8、1、−7。 | [VIII.1](../08_deep_learning_architectures/01-convolutional-networks-for-ecg.md) |
| File digest / 檔案摘要 | Same teaching bytes match. Line ending change gives a different digest. / 相同教學位元組結果相符；換行不同會有不同摘要。 | [XI.1](../11_reproducibility_security/01-fingerprints-and-reproducibility.md) |

[Source register / 來源登錄](../references.md)
