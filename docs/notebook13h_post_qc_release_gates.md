# N13H post-QC calibration and release-gate register / N13H 品質審查後校準與放行登錄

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
