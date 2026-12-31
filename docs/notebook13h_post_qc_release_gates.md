# N13H post-QC calibration and release-gate register / N13H 品質審查後校準與放行登錄

> **Micro-QC follow-up (31 December):** Evidence recovery and preservation are complete within the bounded scope, not technical or clinical release. The additional sampled N03 and N05 metadata evidence supports historical pathway provenance; full original-array and chunk identity are not established. No Georgia inference is authorized by this update. [Closeout](micro_qc_20261231.md).  
> **微型品管追加（12 月 31 日）：** 限定範圍內證據復原及保存完成，非技術或臨床放行。追加 N03 抽樣及 N05 中繼資料證據支持歷史途徑來源；原始完整陣列與分塊身分未建立。本更新不授權 Georgia 推論。[結案](micro_qc_20261231.md)。

> **31 December 2026 — calibration QC:** All 13 labeled audit stages are accounted for through saved outputs and recovered conversation transcripts. The researcher reported local checksum parity and completed cloud sync; remote restoration and raw-log identity are not independently established. No gate is released by evidence preservation. [Scope and dependency matrix](calibration_provenance_qc.md).  
> **2026 年 12 月 31 日 — 校準品管：** 13 個標識稽核階段皆有保存輸出或復原對話紀錄。研究者回報本機雜湊一致及完成雲端同步；遠端還原與原始紀錄身分未獨立建立。證據保存不等同放行。 [範圍與相依性矩陣](calibration_provenance_qc.md)。

**2026-12-30 (Taipei) — Conditional PASS; external inference HOLD / 有條件通過；外部推論暫緩。**

This is a supplemental evidence register, not a new model evaluation. QC GPT supplied the assignments; Validator checked the official changelog against the author-reported Cell 08 list and inspected the current repository's source/documentation. Historical Mac/Kaggle files that were not directly available are explicitly distinguished from directly inspected sources. / 本文件為補充證據登錄，非新增模型評估。QC GPT 提供任務；Validator 將官方變更紀錄與研究者回報第 08 格清單逐筆核對，並檢查現有儲存庫之程式／文件。未直接取得之 Mac／Kaggle 歷史檔案與直接審查來源明確區別。

## 1. Evidence and cohort reconciliation / 證據與族群核對

| Check / 檢查 | Result and evidence level / 結果與證據層級 |
|---|---|
| Extra directory IDs vs official v1.0.3 cumulative removal list / 額外目錄識別碼與官方累計移除清單 | **PASS**: direct set comparison of the 38 author-reported Cell 08 IDs and official changelog; intersection 38; both directional differences 0; no public IDs. / **通過**：研究者回報 38 筆與官方清單集合核對；交集 38、雙向差集 0；不公開識別碼。 |
| Release changes / 版本修訂 | Official release notes: 36 removals in v1.0.2, two further removals in v1.0.3, and consensus annotation revisions. / 官方發行說明：1.0.2 移除 36 筆，1.0.3 再移除兩筆，並修訂共識標註。 |
| Metadata CSV / 中繼資料 | Cell 08 SHA-256 matches the documented Dec 22 official-file digest exactly: `7600de9c1b27d181d850b3c6038a35d7c3ddb6bb33b702e3a20252a6859d216b`. Reuse historical evidence; direct official checksum-manifest verification pending this follow-up. Byte identity, when established, covers annotation contents as well. / 第 08 格雜湊與 12 月 22 日記錄官方檔案雜湊一致；沿用歷史證據；本次直接核對官方清單待完成。位元組一致亦涵蓋標註內容。 |
| Source → ready → supervised / 來源 → 可用 → 監督式 | Dec 22 documented archive audit and inspected [audit script](../scripts/audit_ptbxl_cohort.py) (Git blob `2d128b9759f7621f4b0c97e0581912279ef70e5e`) verify eligibility logic, patient/fold/array index and labels; current physical manifest bytes not independently opened. / 12 月 22 日封存稽核文件及已檢查程式支持資格、病人／分折／陣列索引及標籤核對；本次未獨立開啟實際清單檔案。 |
| Frozen split / 凍結分割 | Cell 08 reported SHA PASS `935cbe9c3f51fcc664e816e4703062839a0bc46fc16882dc6a5049c0c43738ae`; 21,387; all header/MAT filenames present. Filename membership is not waveform byte identity. / 第 08 格回報雜湊通過，21,387 筆標頭及 MAT 檔名全數存在；檔名非波形位元組證明。 |
| QC and ready manifests / 品管及可用清單 | Historical documented digests: QC `28725a2e8937674c83d1f1dcd7c0b920094f43dc00596e73c25c09c6361a2147`; ready `f27341090e40bba3cf2e96db05c8647055af44a4241a6809dd9fd07547a37714`. Re-hash the mounted intended copies only; do not recalculate labels if these and source/SCP/split match earlier audited inputs. / 歷史記錄雜湊如上；僅核對指定掛載副本。若與原稽核輸入一致，無須再產生標籤。 |
| N06 config / 設定 | Author Cell 08 SHA-256 `e4fbb829f819d8736025cf9b082463e5077bac61b2986e06da3d3606fc20db26`; exact RMS `0.2066801650809059` mV. / 研究者回報設定雜湊及精確 RMS。 |
| N06 checkpoint / 權重 | Historical expected SHA-256 `fa5b12d3ac914eb00812ef7884cc8ef914b93a40744029c0879ef9f4f9e097fd`; prior strict load and sampled prediction parity preserved; current direct file hash and embedded contract comparison pending. / 歷史預期雜湊；保留先前嚴格載入與抽樣預測一致性；本次直接雜湊與內嵌設定核對待完成。 |
| Original array / 原始陣列 | QC GPT reports original export `signal_array_hashed: False`. N03 uses WFDB physical signals, N05 explicit digital/1,000; N06 loads an NPY array; N08 loads 44 Kaggle NPZ chunks. Exact N06 producer/assembly provenance remains unresolved. A new digest cannot retroactively prove the original training file. / QC GPT 回報原始匯出未雜湊訊號陣列；N03、N05、N06 與 N08 的讀取方式不同；N06 確切生產／組裝來源待確認，新雜湊不可回溯證明原訓練檔案。 |

```mermaid
flowchart TD
 A["Historical directory / 歷史目錄 21,837"] --> B["Recovered source metadata / 來源 21,799"]
 A --> X["Official removed IDs / 官方移除 38"]
 B --> C["Signal QC ready / 訊號品管可用 21,798"]
 B --> Y["Signal QC exclusion / 訊號品管排除 1"]
 C --> D["Frozen supervised / 凍結監督式 21,387"]
 C --> Z["Outside superclass task / 任務外 411"]
 D --> T["Train / 訓練 17,083"]
 D --> V["Validation / 驗證 2,146"]
 D --> E["Test / 測試 2,158"]
```

Counts 21,799 → 21,798 → 21,387 are supported by previously documented actual QC/ready/split and five-label audit, not freshly executed here. The official removed IDs are outside the frozen cohort; the unrelated 38 N13B flagged ECGs are inside it. No change to exclusions, labels, or splits. / 此三階段計數由先前品管／可用／分割及五標籤核對文件支持，非本次重跑。官方移除紀錄位於凍結族群之外，N13B 的 38 筆振幅標記則位於族群之內，兩集合互不重疊。不修改排除、標籤或分割。

## 2. Downstream dependency matrix / 下游校準相依矩陣

Status is specific to the calibration question, not a verdict on overall model validity. **POTENTIALLY_AFFECTED** means amplitude-sensitive or an inherited risk, not that a changed result has been observed. **PROVENANCE_UNRESOLVED** means input lineage cannot yet be closed. **CONFIRMED_AFFECTED** is restricted to demonstrated sampled/historical calibration discrepancy. **VERIFIED_UNAFFECTED** requires actual scope-specific artifact evidence; no complete experiment is assigned that status here. / 狀態僅指校準問題，非整體模型效度判決。潛在影響不代表已觀察到結果改變；來源未明表示尚不能閉合追溯；確認影響限於已證實之尺度差異；驗證無影響須有實際範圍限定的產物證據，本次不將任何完整實驗列為此狀態。

| Experiment / 實驗 | Dependencies and evidence / 相依性與證據 | Status / 狀態 |
|---|---|---|
| N06 1D | Frozen 250 Hz NPY; shared training RMS; sampled preprocessing and prediction parity; producer identity unresolved. / 凍結 NPY、共同訓練 RMS；抽樣一致性支持，來源未明。 | POTENTIALLY_AFFECTED |
| N07 age-color/gray | Historical images, likely amplitude transformation, exact renderer/data manifests not established in this review. / 歷史影像；振幅處理及清單待確認。 | PROVENANCE_UNRESOLVED |
| N08 spatial | Directly examined N08 saved source excerpt: 44 Kaggle NPZ chunks, N06 experiment-config scale, channel 0 signal.T / SCALE_MV, coordinates independent of amplitude. No per-lead rescaling; chunk hashes and N05 producer linkage still need reconciliation. / 直接查看 N08 保存程式片段：44 個 Kaggle 分塊、沿用 N06 RMS、訊號通道以 RMS 縮放，座標通道不依振幅；仍需核對產物。 | POTENTIALLY_AFFECTED |
| N09 statistics | Saved prediction and patient-cluster comparisons, inherits N06/N08/N07 limitations; no new calibration computations. / 保存預測與病人群集比較，承接模型限制。 | PROVENANCE_UNRESOLVED (underlying models / 基礎模型) |
| N10 original coloring | Historical protocol and cache provenance require exact source review, including absolute versus adaptive display range. / 歷史流程及快取來源需核對，含固定或自適應振幅。 | PROVENANCE_UNRESOLVED |
| N11 Candidate C & N12 v9 evaluation | Inspected [renderer](../src/candidate_c/renderer.py) (Git blob `e8242aee4350ac6106240a28590f907c27d5ea39`): per-lead 1st/99th percentile range with 10% padding, normalized clipping, fixed geometry; grayscale PIL L. Positive uniform gain cancels algebraically in ideal arithmetic, not proof of bitwise pixel or score invariance. Original training-image manifest not recovered exactly. / 已檢查每導程百分位自適應縮放程式；理想算術下正比例增益會抵銷，非像素或分數完全一致證明；訓練影像快取清單仍缺。 | PROVENANCE_UNRESOLVED |
| N12 synthetic posterior / 合成後壁 | Header-based decoding, linear eight-lead projection; 40 sampled fivefold discrepancy; historical N13B cache numerical reconstruction preserved. / 標頭解碼與線性轉換；40 筆抽樣五倍差異；保存數值稽核。 | CONFIRMED_AFFECTED (sampled physical scale / 抽樣物理尺度 only) |
| N13B cache audit | Numerical bound/parity as historically decoded; absolute mV flags inherit N12 sampled scale issue; no measured V7–V9 comparison. / 依歷史尺度數值界限與重現；絕對 mV 標記承接抽樣尺度問題；無實測比較。 | CONFIRMED_AFFECTED (interpretation of sampled scale / 抽樣尺度解讀; not computational parity / 非數值重現) |
| N13C Georgia | Legacy header gain 4,880 vs official 1,000; official-header QC supersedes initial legacy pilot; no model performance. / 舊標頭增益 4,880、官方 1,000；官方品管取代舊試驗；無模型效能。 | CONFIRMED_AFFECTED (legacy pilot / 舊試驗 only) |
| N14 XAI | Candidate C per-lead renderer, fixed checkpoints; v2 mounted array digest recorded and figure rebuild checked, v1 exact identity unresolved. Faithfulness and clinical plausibility distinct. / 承接 Candidate C 自適應縮放；v2 陣列雜湊與重繪已記錄，v1 未明；忠實度與臨床合理性獨立。 | PROVENANCE_UNRESOLVED |
| N15 synthesis | Reuses historical results; saved-prediction scoring reproduced Candidate C 24 aggregate rows as reported. This supports numerical scoring, not calibration of upstream artifacts. / 沿用歷史結果；回報 Candidate C 24 彙總列重算相符；非上游校準證明。 | PROVENANCE_UNRESOLVED (inherited / 承接) |
| N16 D0/D1/D2/D3/D4/D5 | Shared median-centered fixed nominal ±2 mV rendering; potential clipping sensitivity. D1/D5 algorithm-derived PTB-XL+ fiducials; D2/D3 quantitative feature codes and missingness; D4 demographics; N16 documentation says official PTB-XL+ byte parity unresolved. / 固定 ±2 mV 顯示與截幅潛在敏感性；D1/D5 特徵點、D2/D3 定量特徵與缺失、D4 人口學；PTB-XL+ 官方位元組一致未明。 | POTENTIALLY_AFFECTED |
| N16S supplement | Same frozen N16 inputs/checkpoints; reported 480/480 sampled recovery parity is engineering reproducibility, not independent calibration or retraining. / 相同 N16 輸入與權重，480/480 復原為工程重現，非獨立校準。 | POTENTIALLY_AFFECTED (inherited / 承接) |

Sources: [N06–N08 project description](../README.md), N08 saved notebook source excerpt, [N12 paths](notebook12_qc.md), [Candidate C QC](candidate_c_qc.md), [N14](notebook14_xai.md), [N15](notebook15_evidence.md), [N16](notebook16_physiological_coloring.md), [N16S](notebook16_supplementary_post_qc_audit.md). This is a first-pass risk matrix, not proof of calibration invariance. / 以上為第一輪風險矩陣，非校準不變性證明。

## 3. Proposed frozen N06 / Georgia technical contract / 擬凍結 N06／Georgia 技術規格

**HOLD until all release gates are signed off.** No adaptation or inference. / **所有放行條件核准前暫緩。** 不適應訓練、不推論。

| Component / 項目 | Proposed frozen specification / 擬凍結規格 |
|---|---|
| Input release / 來源 | PhysioNet Challenge 2021 v1.0.3 Georgia; use previously checksum-verified official headers + byte-identical MAT files, verify exact mounted input identities before use. / 使用先前已核對官方標頭與 MAT，使用前確認掛載身分。 |
| Physical conversion / 實體換算 | Official per-lead gain/baseline: (digital − baseline)/gain; reported 1,000 counts/mV and zero baseline throughout Georgia. Never decode with legacy 4,880. / 官方逐導程增益及基線；不可用舊 4,880。 |
| Geometry / 幾何 | Canonical I, II, III, aVR, aVL, aVF, V1–V6; 500 Hz, 5,000 samples, 10 seconds; proposed exclude 52 five-second recordings rather than pad. / 12 導程、500 Hz、5,000 點、10 秒；建議排除 52 筆五秒紀錄而非填補。 |
| Historical signal processing / 歷史前處理 | [Protocol](preprocessing.md): zero-phase Butterworth high-pass 0.5 Hz order 2; low-pass 100 Hz order 4; 50 Hz notch Q=30 with zero-phase filtfilt; polyphase resample 1/2; historical Float64 processing then Float32 output (2,500 × 12). Confirm exact code/environment/padding from original recovery runner; do not change filtering for Georgia. / 核對原始程式、環境及邊界處理；不為 Georgia 更改濾波。 |
| Frozen model stage / 模型階段 | Divide Float32 waveform by Float32 representation of saved shared training RMS 0.2066801650809059 mV; no mean subtraction, clipping, per-lead or per-record scaling. Transpose to 12 × 2,500 as historical model loader. Verify checkpoint embedded scaling against saved config. / 依歷史 Float32 運算及導程時間布局，核對內嵌設定。 |
| Integrity and quality / 完整性與品質 | Explicit reject/quarantine missing files, invalid dimensions/lead order/units, nonfinite or missing sentinels; freeze interpretation before outcomes. Exact MAT duplicates: proposed one deterministic representative per eligible hash after confirm diagnosis/duration consistency; record group counts and unresolved metadata conflicts. 10,292 ten-second → 10,201 unique hashes. Patient independence not established. / 明確處理缺檔、不合法規格、非有限值與缺失哨兵；去重規則先凍結，不證明病人獨立。 |
| Signal QC / 訊號品管 | Proposed transfer frozen low-variance rule min processed lead SD <0.005 mV (9 unique flags); >5 mV is review-only (81 unique flagged), not automatic exclusion. Review unresolved issues blind to scores; 10,192 is hypothetical after dedup and low-variance exclusion, not final cohort. / 建議沿用低變異排除；極端振幅僅審查，不自動刪除；最終族群待凍結。 |
| Clinical comparator / 臨床比較組 | Restricted review coordinated with Survey GPT: broad CD probability versus specifically prespecified annotation/reference endpoint; not BBB/IVCD subtype-specific probabilities. Unmapped/uncertain cases not confirmed negatives. Two reviewers and adjudication as approved; no clinical label generation now. / 廣義 CD 機率非 BBB／IVCD 亞型機率；未對應或不確定非確定陰性；依核准審查流程。 |
| Statistics / 統計 | Freeze endpoint, comparator, missingness, exclusions, primary metric, uncertainty unit/method, multiplicity and threshold rules before performance. Use historical development-only thresholds if justified and available; else threshold-free metrics only. No tuning or adaptation. / 先凍結終點、比較組、缺失、排除、指標、不確定性、多重比較及閾值規則。 |

Release gates / 放行條件:

- **Technical:** official checksum and checkpoint/config equality, preprocessing source and frozen cohort/QC; no unreviewed amplitude-flag disposition. / 技術：官方雜湊與模型設定一致、固定前處理及品管。
- **Clinical:** approved endpoint/comparator and uncertain labels protocol; reviewer/adjudication plan. / 臨床：核准終點、比較組、不確定標籤及複核。
- **Statistical:** approved pre-inference analysis plan; record-level uncertainty identified if no patient IDs. / 統計：核准推論前計畫；無病人識別碼則明示紀錄層級。
- **Institutional:** applicable IRB/consent/data governance determination documented before recruitment or clinical annotation activity, plus supervisory authorization for inference. / 機構：招募／臨床標註前確認適用倫理與資料治理，並取得模型推論授權。

## 4. Posterior boundary and preservation / 後壁導程界線與保存

Retain original N12 cache, N13B original 20,873 exact matches and 514 supplemental tolerance checks, and historical absolute-amplitude flags as decoded. No corrected cache or new measured posterior waveform/MI claim. Uniform fivefold discrepancy in all eight inputs would propagate by linearity; the full-cohort physical discrepancy and actual waveform fidelity are not established. / 保留快取、原始精確雜湊與 514 筆補充容許誤差檢查及歷史振幅標記。不建立校正快取或實測／梗塞診斷新主張；五倍傳遞為條件式線性推論。

Original N13H Cells 01–04 archive reportedly backed up and verified, SHA-256 `0c8dac33606f5681bd58498c6e5502a6b290151c56ccae80b3f41067ebd153f3`. Cells 05–08 include Mac source inspections; save their original logs with executed N13H/Kaggle notebook and source, and the private future verification results in one separate combined evidence archive. Preserve original archive bytes, record payload SHA-256, test ZIP and both independent offline/Mac and OneDrive copy hashes. Do not claim that the original archive covers Cells 05–08. / 初始證據只涵蓋第 01–04 格；第 05–08 格包含 Mac 程式稽核，須另行整合紀錄及執行筆記本、來源與後續驗證；保留原始壓縮檔，核對內部雜湊及離線／OneDrive 副本。不得宣稱原壓縮檔包含後續格。

**Next bounded execution:** official manifest checksum match for recovered CSV and SCP, compare existing archive QC/ready/split digests, verify N06 checkpoint hash and embedded scaling using safe weights-only loading without model construction; preserve private removal set verification. If files not mounted, report missing rather than substituting. / 下次有限執行：官方清單及復原 CSV／SCP 雜湊、QC／可用／分割雜湊、檢查權重及尺度設定，不建構模型；私下保存移除集合核對。缺檔則回報。

## 5. Official references / 官方參考

- [PTB-XL v1.0.3, release notes and data](https://physionet.org/content/ptb-xl/1.0.3/)
- [v1.0.2 changelog](https://physionet.org/content/ptb-xl/1.0.3/ptbxl_v102_changelog.txt)
- [v1.0.3 changelog (cumulative removed IDs and consensus revisions)](https://physionet.org/content/ptb-xl/1.0.3/ptbxl_v103_changelog.txt)
- [Challenge 2021 v1.0.3](https://physionet.org/content/challenge-2021/1.0.3/)
- [N13H predecessor pinned report](https://github.com/kha-collab/My-master-thesis/blob/3a6355bc2f93d5a649601076fd2d34f0d73b1226/docs/notebook13_validation.md)

No raw waveforms, clinical labels, private archives, or record-level identifiers published by this addendum. No training, inference, fold-10 waveforms, or cache changes. / 本增補未公開原始波形、臨床標籤、私人封存或紀錄識別碼；無訓練、推論、fold 10 波形存取或快取更改。


## 6. Cell 09 — completed official-release and N06 contract verification / 第 09 格官方版本與 N06 規格核對完成

**30 December 2026 — author-reported executed Kaggle output; this dated follow-up supersedes the pending Cell 09 checks in Sections 1, 3 and 4, but not the full release HOLD.** / **2026 年 12 月 30 日 — 研究者提供 Kaggle 執行輸出；本日期追蹤更新第 1、3、4 節內待完成第 09 格事項，但不解除整體放行暫緩。**

| Check / 檢查 | Executed result / 執行結果 |
|---|---|
| Archived official PTB-XL checksum manifest / 封存官方雜湊清單 | Recovered from original combined-40 ZIP; SHA-256 PASS / 復原自原始合併 40 筆 ZIP，雜湊通過 |
| Historical artifacts / 歷史產物 | 7/7 expected SHA-256: metadata CSV, SCP dictionary, final QC decisions, ready index, frozen split, N06 run config, best checkpoint / 7/7 預期雜湊一致 |
| Official metadata and SCP dictionary / 官方中繼資料及 SCP 字典 | 2/2 official checksum matches, including metadata annotation contents as released / 2/2 官方雜湊一致，涵蓋發布版標註內容 |
| Official cumulative removals / 官方累計移除 | 38 extra local IDs = 38 official removed IDs; both directional differences zero; official changelog checksum verification passed in executed cell / 38 筆額外識別碼與官方 38 筆移除清單相同；雙向差集為零；執行格核對官方變更紀錄雜湊通過 |
| Historical December 22 cohort audit inputs / 12 月 22 日族群稽核輸入 | All five input digests match prior audited inputs (source, SCP, QC, ready and split); reuse documented reconciliation, not a fresh label generation / 五項輸入雜湊皆與先前稽核一致（來源、SCP、品管、可用及分割）；沿用既有證據，非重新建立標籤 |
| Embedded N06 scaling configuration / 權重內嵌尺度設定 | 13/13 saved configuration fields match; checkpoint loaded with weights-only CPU deserialization after hash verification; no model construction / 13/13 保存設定欄位一致，核對雜湊後僅載入權重及設定至 CPU，未建立模型 |

The recorded SHA-256 values match Section 1 and the previous audit. SCP dictionary: `ad05b0b1fcae83bb1230755ad9cfc7c96f303feddc08a4a9ad5bdc9ca63bac8f`. Official checksum manifest: `b7224b92b341511ec3ceb13dc6652079b2c36a06504bcb49506f157f51dc695d`. N06 checkpoint: `fa5b12d3ac914eb00812ef7884cc8ef914b93a40744029c0879ef9f4f9e097fd`. N06 run configuration: `e4fbb829f819d8736025cf9b082463e5077bac61b2986e06da3d3606fc20db26`. / 所記錄雜湊與第 1 節及先前稽核一致。

The embedded and saved scaling fields matched: method, formula, scale_mV, fit_split, fit_folds, fit_ecgs, fit_values, accumulation_dtype, output_dtype, mean_subtraction, clipping, per_lead_scaling, per_record_scaling. Exact training-only RMS: `0.2066801650809059` mV; folds 1–8, 17,083 ECGs, 512,490,000 values; Float64 accumulation, historical Float32 transformation. / 內嵌及保存尺度設定之 13 欄位一致；精確訓練集 RMS 如上；fold 1–8、17,083 筆及 512,490,000 值；Float64 累加、歷史 Float32 轉換。

**Disposition / 判定:** historical cohort-input identity and frozen N06 checkpoint-scaling contract are supported by the reported executed checks. Exact original training array identity, N03/N05 producer and assembly lineage, downstream calibration effects, and full-cohort calibration remain unresolved. No new waveform contents accessed, model constructed, inference, labels generated or historical files modified. Georgia inference remains **HOLD** pending all gates. / 歷史族群輸入身分與凍結 N06 權重尺度規格由研究者執行核對支持；原始訓練陣列身分、N03/N05 生產組裝來源、下游校準影響及全族群校準仍未建立。未存取波形內容、建立模型、推論、產生標籤或修改歷史檔案。Georgia 推論須待所有條件核准，仍暫緩。

Cell 09 evidence was reviewed as an author-provided execution transcript; private mounted files were not directly accessed by Validator in this update. Preserve the executed notebook and Cells 05–09 logs separately from the original verified Cells 01–04 ZIP before travel. / 本次依研究者提供之執行紀錄審核第 09 格；Validator 未直接存取私人掛載檔案。出發前另行保存第 05–09 格紀錄及執行筆記本，並保留原始第 01–04 格核對通過之 ZIP。


## 7. Version 8 preservation and downstream source audit (Cells 10A–11B) / 第 8 版保存與下游來源稽核

**2026-12-30 Taipei — bounded source audit, conditional PASS; Georgia inference HOLD. / 台北時間 2026-12-30 — 範圍受限之來源稽核，有條件通過；Georgia 推論暫緩。**

Evidence level: Validator reviewed author-supplied Mac execution transcripts, including uploaded Cell 10B and 11B logs; the underlying private notebook files and historical training arrays were not independently opened in this follow-up. N16 and N16S repository documentation was directly inspected, but their private executed source was not part of this inventory. The following updates supersede source-discovery uncertainties in Section 2 without asserting original file identity. / 證據層級：Validator 審閱研究者提供之 Mac 執行紀錄，含第 10B、11B 格上傳紀錄；本次未直接開啟私人筆記本與歷史訓練陣列。直接查閱 N16 與 N16S 儲存庫文件，但其私人執行程式不在此次清冊中。下列更新僅補充第 2 節的來源探索，非原檔一致性證明。

| Evidence / 證據 | Result / 結果 |
|---|---|
| N13 v8 executed notebook / 執行筆記本 | Author reports 49 cells, six saved-output markers present; source SHA-256 `2ae8c86111c60a2fefe36ed94b7d5acb5a42db48669ca7d2f483d2ab88c49013`. / 研究者回報 49 格、6 項保存輸出標記一致。 |
| Consolidated private backup / 私人整合備份 | Author reports 2/2 payloads, 3/3 verified local copies (Downloads, OneDrive local, independent offline Mac); archive SHA-256 `95a7c21b4ae7f0965d3338e7d7d488718be6a7c556b05edb865e6603d26b487c`. Remote sync not established by this log; separate Terminal transcripts not included. / 2/2 內容、3/3 本機副本通過；此紀錄未證明遠端同步，亦未包含獨立終端機紀錄。 |
| N03 → N06 / 生產與使用端 | Same historical base directory, processed subdirectory and NPY filename explicitly configured. Surviving OneDrive copy 2,615,880,128 bytes, consistent with 21,799 × 2,500 × 12 Float32 values plus 128 bytes overhead; original training-time digest absent. / 歷史設定路徑與檔名相同；現存檔案大小符合陣列規格及 128 位元組額外資料；原始訓練雜湊缺失。 |
| N05 → N08 / 分塊途徑 | N05 source explicitly divides digital values by 1,000 and produces NPZ chunks and final manifests; N08 points to the corresponding Kaggle preprocessing directory and uses its QC/manifest. Original chunk byte identity unresolved; loose manifests not located in bounded local inventory. / N05 明確除以 1,000 並產生分塊與清單；N08 指向對應前處理目錄；歷史分塊位元組一致性未明，有限本機清冊未找到獨立清單。 |
| N10 source copies / 程式副本 | Two surviving notebooks have equal computed SHA-256; redundant source inspection skipped. Six downstream files fingerprinted, five distinct byte contents; this is not verification against six historical expected digests. / 兩份 N10 計算雜湊相同，略過重複審查；六檔共五種位元組內容，非與六個歷史預期雜湊核對。 |

### Updated dependency register / 更新相依性登錄

| Experiment / 實驗 | Updated evidence and scope / 更新證據與範圍 | Status / 狀態 |
|---|---|---|
| N03 | WFDB physical signals; NPY producer path reconciled with N06. Historical local source calibration not established. / WFDB 實體訊號；生產路徑已核對，但歷史來源校準未明。 | PROVENANCE_UNRESOLVED |
| N05 | Explicit digital/1,000 conversion source agrees with sampled official convention; exact original chunks unresolved. / 明確除以 1,000 與抽樣官方慣例一致；原始分塊未明。 | PROVENANCE_UNRESOLVED (chunk identity / 分塊身分) |
| N06 / N08 | Different storage pathways, shared frozen RMS. N06 original export omitted waveform-array hash; N08 chunk identities remain unresolved. Preserve recorded comparisons as complete-pipeline comparisons, not architecture-only causality. / 不同儲存途徑及共用 RMS；N06 原匯出未雜湊陣列，N08 分塊身分未明。保留完整流程比較，不主張僅架構造成差異。 | PROVENANCE_UNRESOLVED |
| N07 | Chunk loaders and shared RMS references in historical source; renderer includes percentile and axis-limit logic. Exact final renderer/cache lineage and gain invariance not established. / 分塊讀取、RMS 參照及百分位／座標範圍程式已定位；最終繪圖與快取來源及增益不變性未明。 | PROVENANCE_UNRESOLVED |
| N09 / N15 | Inherit input-provenance qualifications; saved statistical results preserved. / 承接上游來源限制，保留既有統計結果。 | PROVENANCE_UNRESOLVED |
| N10 | Uses Kaggle preprocessing/pre-existing age-color and grayscale caches; source references cache manifests and checkpoint hashes. Equal notebook copies do not establish original cache identity. / 使用 Kaggle 前處理及既有年齡色彩與灰階快取；程式參照清單及權重雜湊；副本相等非快取一致性證明。 | PROVENANCE_UNRESOLVED |
| N11 Candidate C and N12 classification evaluation | Rebuilt source references N06 recovery NPY, percentile-based rendering and expected missing historical training-cache manifest. Previously verified frozen test results retained; ideal positive uniform scaling cancellation is conditional and not bitwise equivalence. / 重建程式參照復原 NPY、百分位繪圖及缺失歷史訓練快取清單；保留已核對測試結果，理想正比例增益抵銷非位元組等同。 | PROVENANCE_UNRESOLVED |
| N12 posterior and N13B | Sampled fivefold scale issue in header-decoding pathway; original cache numerical reproduction preserved; physical amplitude interpretation qualified, full-cohort correction and measured posterior fidelity not established. / 標頭解碼途徑抽樣五倍差異；保留快取數值重現，限定振幅解讀；全族群校正及實測忠實度未建立。 | CONFIRMED_AFFECTED (sampled pathway only / 僅抽樣途徑) |
| N14 v2/v4 | Both recovered sources reference processed NPY, per-lead percentiles, clipping/normalized geometry and Candidate C checkpoints. No additional inference; inherits cache and source limitations. / 兩版均參照陣列、逐導程百分位、截幅／正規化幾何及 Candidate C 權重；承接快取來源限制。 | PROVENANCE_UNRESOLVED |
| N16 / N16S | Directly inspected public documents describe median-centered nominal fixed ±2 mV display, PTB-XL+ ECGDeli fiducials and quantitative feature codes; official mirror byte parity unverified. Historical clipping >1%: 389/17,083 train and 39/2,146 development-validation. Fresh-runtime 480/480 probability tolerance passes establish sampled reproducibility only. N12 fivefold discrepancy has not been demonstrated in N16. / 直接查閱文件：中位數置中名目固定 ±2 mV、PTB-XL+ 特徵點及定量代碼，官方鏡像位元組一致未明；歷史截幅與抽樣重現不證明校準；N16 未證實繼承五倍偏差。 | POTENTIALLY_AFFECTED |

No entire model experiment is classified VERIFIED_UNAFFECTED; no new training, inference, waveforms, label generation, fold-10 selection or cache modification took place. This bounded source investigation can be closed with limitations rather than repeatedly seeking an unrecorded training-time hash. Private Terminal transcripts should be preserved separately alongside Version 8; no raw signals, record IDs or private packages are published. / 未將任何完整模型實驗列為已驗證無影響；無新增訓練、推論、波形、標籤、fold-10 選模或快取修改。有限來源稽核可帶限制結案，不反覆尋找未記錄的訓練時雜湊；私下另存終端機紀錄，不公開訊號、紀錄識別碼或私人封存。

**Release decision / 放行判定:** preserve all historical artifacts and existing results with these qualifications. Georgia remains **HOLD** until the technical, clinical, statistical and institutional release gates are met. N14/N15/N16S documentation can continue independently. / 保留歷史產物與結果並加註限制；Georgia 仍須待技術、臨床、統計及機構條件滿足方可放行；N14/N15/N16S 文件工作可獨立進行。


## 8. Recovered transcript QC dispositions / 復原執行紀錄品管判定

**2026-12-31 (Taipei).** The researcher supplied QC GPT's assessment of the recovered historical chat transcripts for N13H Cells 07, 10A and 11A. The following are reported QC dispositions for these supplied transcripts and source evidence, not a new independent execution of the historical notebooks. / **台北時間 2026-12-31。** 研究者提供 QC GPT 對復原之 N13H 第 07、10A、11A 格歷史對話執行紀錄的評估。以下為回報之紀錄與來源證據品管判定，非重新獨立執行歷史筆記本。

| Check / 檢查 | Reported QC verdict / 回報品管判定 |
|---|---|
| Cell 07 N05 historical header inventory: all 21,837 headers reported gain 200 ADC counts/mV, zero baselines and ADC offsets, no header-reading errors. Uniform metadata is not proof of physical calibration. / 歷史標頭清冊顯示全數增益 200、基線及偏移為零、無讀取錯誤；中繼資料一致不證明實體校準。 | PASS |
| Cell 07 N06 training-only shared RMS transformation: 17,083 training ECGs; no validation/test values used to fit scaling. / 僅訓練集擬合 RMS，未使用驗證或測試值。 | PASS |
| Cell 10A N03 WFDB physical-signal and NPY producer source / N03 讀取實體訊號與 NPY 產生程式 | PASS |
| Cell 10A N05 digital/1,000 and NPZ producer source / N05 除以 1,000 與 NPZ 分塊產生程式 | PASS |
| Cell 10A N06 NPY input and frozen RMS, original array unhashed / N06 陣列與凍結 RMS，原陣列未雜湊 | Conditional PASS / 有條件通過 |
| Cell 10A N08 NPZ input and shared RMS / N08 分塊輸入及共用 RMS | Conditional PASS / 有條件通過 |
| Cell 11A six surviving source candidates across N07/N10/N11/N14 / 六份歷史程式候選檔 | PASS |

All three requested transcripts were recovered from the conversation (not byte-identical Terminal log files); no rerun is required for these transcript-level checks. The private Version 8 cell extraction was reported to contain all 49 source cells, six saved-output cells and 43 without saved outputs; four of the latter have potential source-matched outputs from a later partial rerun, not original historical outputs. Missing notebook display output is separate from missing structured experiment results. Retain known evidence packages and source/epoch distinctions; do not fabricate missing output, overwrite earlier artifacts, or rerun the whole notebook to fill display gaps. / 三份紀錄皆自對話復原，非原始終端機檔位元組一致；上述檢查無須重跑。私人第 8 版格子抽取回報 49 份來源、6 格保存輸出、43 格無保存輸出；其中四格後續部分重跑有來源相符的候選結果，非原始歷史輸出。顯示輸出缺失與結構化研究結果缺失不同；保留證據來源及歷史與後續執行區別，不捏造、不覆寫、不因補顯示而全本重跑。

**Disposition / 判定:** the three transcript-level checks are accepted as reported, subject to their stated provenance limits. No full-cohort physical voltage correction, original training-array identity, measured posterior fidelity, clinical diagnostic validity, or external performance is established by this assessment. Georgia inference remains HOLD. / 三份執行紀錄層級之檢查依回報通過，仍受所列來源限制；不證明全族群電壓校正、原訓練陣列身分、實測後壁忠實度、臨床診斷效度或外部效能。Georgia 推論仍暫緩。
