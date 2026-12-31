# XI.1 File fingerprints and the reproducibility of ECG evidence / 檔案指紋與心電圖證據的可重現性

[Textbook / 教材首頁](../README.md) · [Signal processing and voltage / 訊號處理與電壓](../05_signal_processing/01-sampling-filters-calibration.md) · [Practice / 練習](../exercises/first-batch-practice.md)

## 1. Learning objectives / 學習目標

Compute a SHA-256 fingerprint of a fabricated table. Explain why line endings affect it, how a manifest ties an artifact to a model, and why verification needs an expected value from a known source. Distinguish byte identity, numerical agreement, computational reproducibility, independent scientific replication and clinical validity.  
為虛構表格計算 SHA-256 指紋。說明換行為何會影響指紋，清冊如何將產物連至模型，以及核對預期值為何需要可信來源。區分位元組一致、數值一致、運算可重現性、獨立科學重作及臨床有效性。

## 2. Required background / 先備知識

The beginner sections assume only that a computer represents a file as bytes. The exercise runs on Python 3.9 or later and needs no installations beyond Python. The later sections use counts and absolute differences.  
初學段落只需知道電腦以位元組表示檔案。練習使用 Python 3.9 以上，無須另裝套件。後續段落會用到計數與絕對差。

## 3. Beginner explanation / 初學者解說

**Foundation level · high school / 基礎程度 · 高中**

Two spreadsheets can display identical numbers even when the files use different line breaks, encodings or metadata. A fingerprint is a short string calculated from the actual bytes. SHA-256 stands for Secure Hash Algorithm with a 256-bit digest. Given the same bytes and the same algorithm, the fingerprint repeats. To compare a recovered file with a historical one, record the expected fingerprint from a known earlier artifact, then compute the fingerprint of the recovered file. [1, 2]  
兩份試算表畫面可顯示相同數字，但檔案的換行、編碼或中繼資料可能不同。指紋是由實際位元組計算出的短字串。SHA-256 指摘要長度為 256 位元的安全雜湊演算法。相同位元組與同一演算法會產生相同指紋。要將復原檔案與歷史產物比較，先保留可信歷史產物的預期指紋，再計算復原版本的指紋。[1、2]

## 4. Scientific principles / 科學原理

**Intermediate level · undergraduate / 中階程度 · 大學**

An integrity check answers whether a file agrees with a reference. Encryption protects confidentiality by transforming a message under a key so an authorized party can recover it. A hash digest is a fixed-length summary used in comparisons. A checksum is a computed value used to check integrity. Different checksum algorithms have different purposes. Choose the algorithm specified by the manifest. A matching pair of digests is strong evidence for byte identity when the expected value comes from the correct artifact and provenance. It can also identify corrupt copies. It does not by itself grant access or validate the contents of a file. [1, 2, 4]  
完整性核對回答檔案與參考是否一致。加密使用金鑰轉換訊息以保護機密，授權一方可恢復內容；雜湊摘要是固定長度的比較資訊。校驗值是用於核對完整性的計算值；各演算法有不同用途，應依清冊指定的演算法計算。若預期摘要來自正確且來源可追溯的產物，兩摘要相符可強力支持位元組一致性，也可協助辨認受損副本。單靠摘要不會授予取用權限，也無法驗證檔案內容的科學正確性。[1、2、4]

A *collision* is when distinct byte sequences have the same digest. Since a file can have varied length and the digest length is fixed, a digest is not a one-to-one encoding of arbitrary files. Research workflows anchor the expected digest in an independently recorded release, a protected manifest or another authorized source. Rehashing two new files without a historical anchor only compares those two files. [1, 4]  
*雜湊碰撞*是不同的位元組序列得到相同摘要。檔案長度可變，摘要長度固定，雜湊並非任意檔案的一對一編碼。研究流程將預期摘要保存在獨立記錄的發布版本、受保護的清冊或其他授權來源中。若只有兩份新檔且沒有歷史基準，重算雜湊只能比較這兩份新檔。[1、4]

## 5. Mathematical foundations / 數學基礎

A hexadecimal symbol represents four bits. A 256-bit digest is usually written as a 64-character hexadecimal string, since $256/4=64$. Store the algorithm alongside the digest. If two numerical arrays differ slightly, the appropriate question may be whether their errors fit a predefined tolerance. For paired entries, define $e_i=a_i-b_i$, $\mathrm{MAE}=N^{-1}\sum_i|e_i|$ and $\mathrm{RMSE}=\sqrt{N^{-1}\sum_i e_i^2}$. The maximum absolute error tests the worst compared value. Its units are the units of the compared quantities. [1, 3, 4]  
一個十六進位字元代表四位元，因此 256 位元摘要通常表示成 64 字元的十六進位字串，$256/4=64$。摘要應附記演算法。當兩份數值陣列有微小差異時，可問誤差是否符合預先規定的容許範圍。對配對值令 $e_i=a_i-b_i$，$\mathrm{MAE}=N^{-1}\sum_i|e_i|$，$\mathrm{RMSE}=\sqrt{N^{-1}\sum_i e_i^2}$。最大絕對誤差用於檢查比較中差異最大的值，單位由比較量決定。[1、3、4]

For teaching arrays $a=[0.20,0.60]$ and $b=[0.20,0.61]$, the absolute differences are $0$ and $0.01$. MAE is $0.005$ and RMSE is about $0.0071$. Under a predetermined tolerance of 0.02 on maximum absolute error this numerical check passes. The two compared arrays still contain different values.  
對示範陣列 $a=[0.20,0.60]$、$b=[0.20,0.61]$，絕對差為 $0$ 與 $0.01$。MAE 為 $0.005$，RMSE 約 $0.0071$。若事先規定最大絕對誤差不得超過 $0.02$，這次數值核對通過，兩份陣列仍有不同數值。

## 6. Detailed technical explanation / 詳細技術解說

**Advanced level · professional / 進階程度 · 專業**

IEEE 754 binary floating-point formats encode a sign, exponent and significand. Common binary32 has 24 significand bits including the leading bit for normal values. Binary64 has 53. Rounding depends on the format and evaluation order. For example, tiny additions to a very large positive number may round away in one order but survive when large positive and negative terms cancel first. Such differences can change bits even when errors are scientifically negligible for a specified measurement. [3, 4]  
IEEE 754 的二進位浮點格式包含符號、指數和有效數位。常用的 binary32 在正常值含隱含位元時有 24 位有效數位，binary64 有 53 位。捨入取決於格式及運算順序。例如微小的值先加到很大的正數上，可能捨入消失；若大正數與大負數先抵銷，同一小值可能保留下來。對某種量測即使差異在科學上可忽略，位元仍可能不同。[3、4]

| Verification level / 驗證層級 | Evidence to collect / 應取得的證據 | Example question / 例題 |
|---|---|---|
| Byte identity / 位元組一致 | File hashes from verified bytes and a trusted expected digest. / 自已核實位元組計算雜湊，並取可信的預期值。 | Did this ZIP copy match the known reference ZIP? / 此 ZIP 與已知基準 ZIP 是否相符？ |
| Payload or record identity / 內容檔或紀錄身分 | Member byte checks, record keys, array shape/type, canonical ordering. / 檔內成員位元組、紀錄鍵、陣列形狀及型別、標準順序。 | Do exported records refer to the same patient partition and column semantics? / 匯出紀錄是否使用相同病人切分及欄意？ |
| Numerical agreement / 數值一致性 | Units, alignment, predetermined tolerances, errors and coverage. / 單位、對齊、事先容許誤差、誤差及涵蓋率。 | Do CPU and GPU scores agree in a stated sample? / 指定樣本的 CPU 與 GPU 分數是否一致？ |
| Computational reproducibility / 運算可重現性 | Known data, code, environment and parameters sufficient to obtain consistent results. / 足以重現一致結果的已知資料、程式、環境及參數。 | Can the chosen evaluation be replayed from preserved predictions? / 能否由留存預測重播所選評估？ |
| Scientific replication and external validation / 科學重作與外部驗證 | A new study tests the same scientific question in replication. External validation evaluates a specified fixed model on a sufficiently distinct cohort with relevant endpoints. / 科學重作以新研究檢驗同一問題；外部驗證以充分獨立的群體及適當終點評估指定的凍結模型。 | Do measured V7–V9 agree with the synthesized leads in an independent comparison? / 在獨立比較中，實測 V7–V9 與合成導程是否一致？ |

A Git identifier names a Git object in the repository's object format. Git constructs a blob as an object from file content, and a commit names a tree of objects and includes parent and commit information. A commit ID can therefore locate a public reference version for a study, while a file SHA-256 computed over direct file bytes answers a different question. One commit may refer to the same file bytes as another commit. [1, 5]  
Git 識別碼依儲存庫的物件格式識別 Git 物件。Git 根據檔案內容建立 blob 物件；提交則指向由物件構成的樹，並含父提交及提交資訊。提交碼可為研究定位公開版本，而直接對檔案位元組計算 SHA-256 回答不同問題。兩個不同提交可指向相同的檔案位元組。[1、5]

## 7. Illustrations and worked examples / 圖解與計算範例

This original diagram shows how one verifies file identity and then starts a separate numerical check if the research question calls for it. 
此原創圖解示範如何核對檔案身分，以及如何在研究問題有需要時，另行檢查數值。

```mermaid
flowchart TB
  A["Expected digest / 預期摘要"] --> C["Compare digests / 比較摘要"]
  B["Hash recovered bytes / 對復原位元組雜湊"] --> C
  C -->|"Agrees / 相符"| D["Record scope / 記錄證據範圍"]
  C -->|"Differs / 不同"| E["Trace version or format / 追溯版本或格式"]
  D --> F["Check units and tolerances / 核對單位及容許誤差"]
```

These examples use two byte sequences with the same displayed column values. LF is line feed. CRLF adds carriage return before line feed. Computing a fingerprint is a read operation on the supplied bytes. [1, 2]  
兩段示範位元組有相同的表格數值。LF 是換行符號，CRLF 會在換行前加上回車符號。計算指紋只需讀取指定的位元組。[1、2]

```python
from hashlib import sha256

lf = b"sample,count\n0,12\n1,14\n"
crlf = b"sample,count\r\n0,12\r\n1,14\r\n"
expected = sha256(lf).hexdigest()

print(len(expected))  # 64 hexadecimal characters / 64 個十六進位字元
print(sha256(bytes(lf)).hexdigest() == expected)  # True
print(sha256(crlf).hexdigest() == expected)       # False
```

In this exercise the original fabricated digest begins with ``bce76708``. The example deliberately anchors its reference to the just-defined teaching bytes. A research check would compare to an archived reference from the intended historical run. The [complete script / 完整程式](../examples/learning_lab.py) prints the full digest.  
練習中的原始虛構摘要以 ``bce76708`` 開頭。示範將基準設為剛定義的教學位元組；實際研究查核則應比對歷史執行的封存參考。完整程式會印出摘要全文。

## 8. Clinical relevance / 臨床相關性

A dataset can have perfectly preserved bytes while its units, annotation criteria or clinical reference differ from what a model requires. Even correct metadata and a stable model output provide no measured posterior lead if the study acquired only standard leads. A clinical claim about detection must specify a reference standard, a population and an evaluation that measures that endpoint. [7–9]  
資料的位元組可完整保存，而其單位、標註條件或臨床參考可能仍不符合模型需求。若原研究只擷取標準導程，即使中繼資料正確、模型輸出穩定，也不會因此有實測後壁導程。診斷偵測主張需交代參考標準、適用群體及確實量測該終點的評估。[7–9]

## 9. Engineering relevance / 工程相關性

An evidence manifest ties together artifact role, dataset release, preprocessing version, commit/version, reference path, byte size, fingerprint algorithm and digest. Keep track of who produced a file and what consumed it. This chain of custody helps explain which arrays fed a model, which checkpoint produced probabilities and which split those predictions came from. Backups are more useful when a copy can be restored under authorized access and verified against the manifest. A mounted folder match answers a local comparison; an offline restore test answers whether another device can retrieve the same files. [4, 7–9]  
證據清冊將產物角色、資料版本、前處理版本、提交碼、參考位置、位元組大小、雜湊演算法及摘要連在一起。需追蹤誰產生檔案以及哪個流程讀取此檔案。此保管及追溯紀錄有助確認陣列供給哪個模型、哪個檢查點產生機率，以及預測屬於哪個切分。備份在可依授權還原並依清冊核對時較有用。掛載資料夾相符回答本機比較；離線還原測試回答另一裝置能否取回同一批檔案。[4、7–9]

A practical manifest uses stable paths, exact version and environment records, and a separate log of absent evidence. Preserve the narrowest justified statement when an intermediate artifact is missing. Privacy governance applies to the file itself and to metadata or identifiers that could enable linkage. This lesson uses fabricated bytes. [7–9]  
實務清冊應有穩定路徑、精確版本與環境紀錄，以及缺少證據的登錄檔。若中間產物遺失，保留證據可支持的最小範圍。資料隱私治理也涵蓋可能用於連結身分的中繼資料或識別碼。本課使用虛構位元組。[7–9]

## 10. Connection to the thesis notebooks / 與論文筆記本的關聯

**Research level · postgraduate / 研究程度 · 研究生**

| Source / 來源 | What passed or was recovered / 通過或復原範圍 | Claim boundary / 主張界線 |
|---|---|---|
| N13H and Micro-QC 01–02 | Forty sampled training ECGs had matching digital counts under the specified direct/fingerprint checks and a fivefold header conversion difference. In another check, 16 official sampled records yielded 480,000/480,000 matching N03 reconstructed float32 values. For N05, ten metadata files and 44 recorded chunk names/sizes were recovered. / 40 筆訓練樣本依直接比較或指紋核對之數位值相符，標頭換算有五倍差異。另項 16 筆官方樣本共 480,000 個 N03 float32 重建值均相符。N05 取得十個中繼資料檔及 44 分塊名稱／大小。 | Whole-cohort historical array identity and physical calibration remain open. / 全族群歷史陣列身分及實體電壓校準仍未建立。 [7, 8] |
| Micro-QC 03, Candidate C | Original locked N11 protocol digest matched the public Git blob; 144 of 144 overlapping recorded manifest entries matched. / N11 原始鎖定流程摘要與公開 Git blob 相符；重疊的清冊項目 144／144 筆一致。 | The exact training-referenced manifest and historical image bytes were not recovered by this check. / 實際訓練引用清冊及歷史影像位元組仍缺。 [8] |
| Micro-QC 04, synthetic posterior | 320,804,428 of 320,805,000 compared values agreed exactly and the archived audit found zero tolerance failures. / 320,805,000 個比較值中有 320,804,428 個完全一致，封存稽核的超限數為零。 | The numeric reconstruction has no paired measured V7–V9 reference. / 數值重建缺成對實測 V7–V9 參考。 [8] |
| Micro-QC 05–06, N14 and N15 | The N14 aggregate reconciliation checked 390 rows and 30 case–arm contrasts. In N15 the main saved-prediction comparison is separately reproduced. / N14 彙總查核 390 列及 30 個病例–組別對比；N15 另重現主要保存預測比較。 | N14 clinical morphology remains pending. Historical demographic matching lacks the original ordered ledger and implementation. / N14 臨床形態待審定。歷史人口學配對缺原始順序清單及實作。 [8, 10] |
| Micro-QC 07 and N16S | Six local and mounted OneDrive packages were checked. N16S compared 480 probabilities from 16 sampled ECGs across six arms and five labels in its fresh-run check. / 核對六個本機及掛載 OneDrive 封包；N16S 全新環境抽樣含 16 筆、六組、五個標籤，共 480 項機率比較。 | Local checks and reported sync do not document remote restoration. N16S sampled agreement does not establish retraining or generalization. / 本機核對與回報同步未證實遠端還原；N16S 抽樣一致未建立重訓及泛化。 [8, 11] |

## 11. Limitations and misconceptions / 限制與常見誤解

| Misconception / 常見誤解 | Better reading / 適當解讀 |
|---|---|
| A SHA-256 match proves that an ECG signal has the correct physical gain. / SHA-256 相符證明 ECG 實際增益正確。 | It supports bytes matching an expected artifact. Check source units and calibration independently. / 可支持與預期產物之位元組一致；來源單位與校準須獨立查核。 |
| A restored ZIP with a different digest means all its tables are different. / ZIP 復原後雜湊不同，代表所有表格都變了。 | Container metadata can change. Compare the actual member bytes or numerical content explicitly. / 封裝中繼資料可改變；應逐一核對成員位元組或數值內容。 |
| A value within tolerance is identical. / 值在容差內就是完全相等。 | Tolerance reports bounded numerical difference for the tested scope. Bitwise identity requires exact representation agreement. / 容許誤差報告在測試範圍內的差異；位元一致需底層表示完全相符。 |
| Technical readiness releases external inference. / 技術準備完成就可放行外部推論。 | Georgia remains on HOLD pending the specified technical, reference, ethics and statistical gates. / Georgia 仍維持暫緩，須待指定技術、參考、倫理及統計條件。 [7, 8] |

## 12. Chapter summary / 本章摘要

A digital fingerprint identifies observed bytes against a reference. A numerical check compares values using a declared alignment and tolerance. Reproduction checks a computation, and clinical validation asks how well the system answers a clinical question in an appropriate population. Name the evidence level each time you report a result.  
數位指紋用於將可見位元組與參考比對。數值核對依明確對齊及容許誤差比較數值。重現可檢驗運算，臨床驗證則問系統於適當群體能否回答臨床問題。報告結果時，請註明對應的證據層級。

## 13. Practice questions and answers / 練習題與解答

1. Two CSVs show the same table in a spreadsheet, but the file fingerprints differ. Which explanation is plausible? A. Different line endings. B. SHA-256 output has a random extra bit each run. C. A matching display guarantees matching bytes.  
   兩個 CSV 在試算表顯示相同資料，檔案指紋卻不同。何者可能？A. 換行符號不同。B. SHA-256 每次隨機加一個位元。C. 顯示相同保證位元組相同。  
   **Answer / 解答** · A. The actual bytes can change while displayed cells stay the same. / A。實際位元組可以改變而顯示一樣。
2. What can 480 sampled probability comparisons within tolerance establish? A. Agreement for those comparisons. B. Independent retraining. C. Clinical utility for new patients.  
   480 項抽樣機率比較皆符合容差，可支持何者？A. 該批比較數值一致。B. 獨立重訓。C. 新病人的臨床效益。  
   **Answer / 解答** · A. Report sample scope, models and tolerance before making a broader claim. / A。報告抽樣範圍、模型及容許誤差，再界定主張。
3. A hash matches for a stored synthetic posterior waveform. What reference would address its clinical waveform accuracy?  
   某條封存的合成後壁波形雜湊相符。什麼參考可釐清其實際波形準確度？  
   **Answer / 解答** · Paired, time-aligned and physically calibrated measurements of true posterior leads. / 成對、時間對齊且經實體校準的真實後壁導程量測。

## 14. Bilingual glossary / 雙語術語表

| Term / 術語 | Meaning / 意義 | Practical use / 用途 |
|---|---|---|
| SHA-256, Secure Hash Algorithm with a 256-bit digest / 256 位元安全雜湊演算法 | Deterministically summarizes bytes with a 256-bit digest. / 依確定性規則將位元組轉成 256 位元摘要。 | Compare copies against a recorded reference. / 按記錄基準比對副本。 |
| Manifest; provenance / 清冊；來源追溯 | Lists artifacts with version and identity evidence; documents where and how they were made. / 列出具版本與身分證據的產物，並記錄產地及產生方式。 | Link a model to a data or protocol version. / 連結模型與資料或流程版本。 |
| MAE; RMSE / 平均絕對誤差；均方根誤差 | Mean absolute error and root mean square error over paired values. / 配對值的平均絕對誤差與均方根誤差。 | Summarize numerical differences with scale and coverage. / 結合單位及涵蓋率，說明數值差異。 |
| Reproducibility; replicability / 運算可重現性；科學可重作性 | Consistency from the same data/analysis versus a separate study addressing the same question. / 以同資料及分析得到一致結果，或由獨立研究回答同一問題。 | Distinguish N15 recalculation from cross-cohort validation. / 區分 N15 重算與跨群體驗證。 |

## 15. Verified references and DOI links / 查核來源與 DOI

1. NIST. *Secure Hash Standard*, FIPS 180-4. [10.6028/NIST.FIPS.180-4](https://doi.org/10.6028/NIST.FIPS.180-4). / 官方標準全文，查核摘要長度及用途。
2. Python. [hashlib documentation](https://docs.python.org/3/library/hashlib.html). / 官方文件，查核雜湊輸入與輸出。
3. IEEE. [IEEE Standard for Floating-Point Arithmetic, IEEE 754-2019](https://standards.ieee.org/ieee/754/6210/). / 官方標準書目與摘要。
4. National Academies of Sciences, Engineering, and Medicine. *Reproducibility and Replicability in Science*. 2019. [10.17226/25303](https://doi.org/10.17226/25303). / 查核全文相關定義及解說。
5. Git. [git hash-object](https://git-scm.com/docs/git-hash-object) and [Git objects](https://git-scm.com/book/en/v2/Git-Internals-Git-Objects). / 官方文件及 Git 專書。
6. Collins et al. TRIPOD+AI. [10.1136/bmj-2023-078378](https://doi.org/10.1136/bmj-2023-078378). / 研究報告指引全文。
7. [N13H release gates / 放行條件](../../../notebook13h_post_qc_release_gates.md) and [voltage calibration provenance / 電壓校準來源](../../../calibration_provenance_qc.md).
8. [Micro-QC 01–07 / 微型品管](../../../micro_qc_20261231.md).
9. [Project reproducibility / 專案可重現性](../../../reproduction.md) and [data governance / 資料治理](../../../data_provenance.md).
10. [N14 XAI pilot / 可解釋性先導](../../../notebook14_xai.md) and [N15 synthesis / 證據整合](../../../notebook15_evidence.md).
11. [N16S supplementary recovery / 補充復原](../../../notebook16_supplementary_post_qc_audit.md).
