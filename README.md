# PTB-XL ECG Deep Learning — Master's Thesis

**A modelling-focused study of waveform, demographic-coloring and spatial ECG representations.**

Author: Kyaw Htin Aung (丘寶廷)  
Programme: Master Program of AI Application in Health Industry, Kaohsiung Medical University  
Thesis supervisor: Prof. Henry Horng-Shing Lu  
Clinical advisor: Dr. Tsai  
Documentation updated: 9 December 2026

> **Repository status:** This repository currently provides project documentation. Executable notebooks, trained weights, environments and evaluation artifacts have not yet been published here. Results below summarize author-supplied project records; they have not been independently reproduced from this repository.

## Modelling documentation

- [Model registry](docs/model_registry.csv): six recorded model entries and outstanding evidence gaps.
- [Reproduction guide](docs/reproduction.md): requirements for metric recalculation, inference reproduction and training reproduction.
- [Candidate C model card](docs/candidate_c_model_card.md): intended task, training settings and limitations.

## Research questions

The completed experimental core investigates five-class, multi-label ECG classification:

1. How do learned spatial representations compare with a direct 1D waveform baseline?
2. What does demographic-based coloring contribute, and how should it be compared with grayscale controls?
3. Does Candidate C color provide a measurable advantage over luminance grayscale under the documented shared architecture and training settings?
4. Which input regions influence the frozen models, and are their explanations faithful and stable?

Posterior-lead reconstruction and ECG-based potassium estimation are separate research branches. Classification results do not establish waveform reconstruction accuracy or potassium estimation performance. This project is not yet a validated unified multi-task clinical system.

## Data and prediction task

| Item | Project definition |
|---|---|
| Source | PTB-XL |
| Source records | 21,799 |
| Analytic cohort | 21,387 ECGs |
| Training | 17,083 ECGs; folds 1–8 |
| Validation | 2,146 ECGs; fold 9 |
| Held-out test | 2,158 ECGs from 1,877 patients; fold 10 |
| Processed waveform input | 12 leads × 2,500 samples at 250 Hz |
| Target order | NORM, MI, STTC, CD, HYP |
| Learning task | Multi-label classification with sigmoid outputs |

**HYP means hypertrophy/enlargement, not hyperkalemia.** Targets are not mutually exclusive softmax classes.

The historical label specification aggregates diagnostic SCP-code presence without a likelihood threshold, retains zero-likelihood codes and preserves NORM overlaps. Supervised eligibility requires at least one mapped superclass.

The documented cohort reconciliation attributes the 412-record difference to 411 records without mapped target classes and ECG 12722, excluded for a low-variance/flat-lead QC finding. Supporting reconciliation artifacts should accompany a future reproducible release.

Frozen split SHA-256:

```
935cbe9c3f51fcc664e816e4703062839a0bc46fc16882dc6a5049c0c43738ae
```

## Model families and experiment map

| Notebook | Model-building role | Documented status |
|---|---|---|
| N01–N05 | Early preparation, QC and pilot work | Exact notebook-by-notebook scope awaits source review |
| N06 | PTBXL_CompactResNet1D_v1 waveform baseline | Training and internal test evaluation reported complete |
| N07 | Age-color representation and grayscale control | Historical experiments reported; artifact reconciliation remains necessary |
| N08 | SpatialLeadTimeCNN using lead/time and view-coordinate information | Training and internal test evaluation reported complete |
| N09 | Statistical and demographic-matched comparisons | Evaluation work; not a new model |
| N10 | Original-coloring experiments, protocol and shared initialization artifacts | Full experiment inventory requires source review |
| N11 | Candidate C color versus luminance grayscale with legacy_xception | Both arms trained; test comparison completed through N12 |
| N12 | Synthetic posterior-lead exploration/QC and continuation of N11 evaluation | No measured V7–V9 validation established |
| N13 | Continuing internal/external validation framework | Georgia feasibility audited; external model evaluation not performed at the last confirmed update |

Notebook locations reflect the working history. Scientific comparisons are organized by experiment and artifact provenance rather than notebook number alone.

### N06: waveform baseline

The recorded configuration uses a compact residual 1D network with global average pooling and five outputs. Signals are scaled using a shared RMS value fitted on training data only. Training uses Adam, unweighted BCEWithLogitsLoss, validation-BCE checkpoint selection, learning-rate reduction and early stopping.

### N08: spatial representation

SpatialLeadTimeCNN evaluates a lead/time representation incorporating view-coordinate information. Because architecture and representation differ from N06, this is a **system comparison**, not an isolated test of color alone.

### N11: Candidate C color versus grayscale

| Component | Recorded configuration |
|---|---|
| Architecture | timm legacy_xception |
| Arms | Candidate C color and luminance grayscale |
| Render size | 384 × 512 pixels |
| Gray derivation | PIL RGB-to-L conversion of the same color render, replicated to three channels |
| Normalization | image / 127.5 − 1.0 |
| Initialization | Shared recorded initial checkpoint |
| Seed | 42 |
| Optimizer | Adam; learning rate 0.0001; weight decay 0 |
| Batch size | 8 |
| Training | Full fine-tuning; maximum 30 epochs |
| Loss | BCEWithLogitsLoss |
| Checkpoint selection | Lowest validation BCE |
| Early-stopping patience | 7 epochs |
| Precision | CUDA FP16 autocast with gradient scaling |

The grayscale arm completed 10 epochs and selected epoch 3. Later training loss decreased while validation loss increased, illustrating why evaluation uses the best-validation checkpoint rather than the final epoch.

A runnable release must preserve the exact renderer, model definition, dependencies and preprocessing implementation alongside these settings.

## Reported internal evaluation

Values are rounded summaries. Original machine-readable outputs remain the authority for exact calculations.

| Experiment | Macro AUROC ↑ | Macro AP ↑ | Macro Brier ↓ |
|---|---:|---:|---:|
| N06 waveform baseline | 0.932798 | 0.835431 | 0.078989 |
| N08 spatial representation | 0.926166 | 0.825882 | 0.081641 |
| N11 Candidate C color | 0.9127 | 0.7812 | 0.0891 |
| N11 Candidate C luminance gray | 0.9130 | 0.7822 | 0.0892 |

This describes the reported systems on the project test cohort. It does not isolate architecture, representation and demographic-input effects across all rows.

### N06 versus N08

The paired patient-cluster bootstrap reportedly produced 5,000 valid draws.

| Metric | N06 minus N08 | Reported 95% interval |
|---|---:|---|
| Macro AUROC | +0.006632 | [+0.003173, +0.010070] |
| Macro AP | +0.009549 | [+0.002117, +0.016886] |
| Macro Brier | −0.002652 | [−0.004705, −0.000576] |

The comparison favors the waveform baseline on these metrics. Demographic-matched analyses are post-hoc sensitivity analyses; the full cohort remains primary.

### Candidate C color versus grayscale

The paired patient-cluster bootstrap reportedly produced 2,000 valid draws.

| Metric | Color | Gray | Gray minus color | Reported 95% interval for difference |
|---|---:|---:|---:|---|
| Macro AUROC | 0.9127 | 0.9130 | +0.0002 | [−0.0031, +0.0035] |
| Macro AP | 0.7812 | 0.7822 | +0.0010 | [−0.0062, +0.0081] |
| Macro BCE | 0.2924 | 0.2947 | +0.0022 | [−0.0038, +0.0075] |
| Macro Brier | 0.0891 | 0.0892 | +0.0000 | [−0.0017, +0.0017] |

Differences were calculated before rounding; subtraction of displayed arm values may differ from displayed differences.

**Interpretation:** No clear overall color advantage was detected. These intervals do not establish equivalence. Patient resampling describes uncertainty for the evaluated frozen models; it does not quantify variability across independent training seeds.

## Provenance and reproducibility limitations

Both Candidate C best-validation checkpoints were verified against recorded hashes:

- Color: `a89c381ef859afa2cfde00a4291566d609640d9035634d323c81b8c54e932359`
- Luminance gray: `ea690131c536f2890edb624f95ba61e99d356a5bab6f850d4ded50c69dcdce71`

The original training-cache manifest with expected SHA-256 `7e72a862fd5655c347c527dca6451a0f865cd82eac9e039c5cf3830b6a3a656a` was not recovered exactly.

Evaluation completion and training-image provenance completion are separate statuses. Verified checkpoints and predictions do not prove that a rebuilt cache is identical to the original.

A future reproducible release should include:

- Exact source/configuration and dependency versions.
- Cohort, split and row-mapping manifests.
- Renderer and input-parity checks.
- Training histories and checkpoint selection.
- Evaluation code, attempted/valid bootstrap counts, seeds and confidence-interval definitions.
- Artifact hashes and instructions to regenerate permitted outputs.

## Next model-development work

### N14: frozen-model XAI

Planned work uses validation-set examples shared between the color and grayscale arms:

- Reproduce saved probabilities before interpreting explanations.
- Run a small pilot before a larger, bounded sample.
- Compare a gradient-based method with occlusion.
- Include randomization sanity checks and matched perturbation controls.
- Separate explanation faithfulness, stability and clinical plausibility.

### Posterior-lead branch

Generated V7–V9 remain synthetic. Visual QC and retention do not establish waveform fidelity. Reconstruction evaluation requires paired measured posterior leads; posterior-MI detection additionally requires a suitable diagnostic reference standard.

### Potassium branch

ECG–laboratory pairing feasibility comes before model development. Access, timing, specimen definitions, cohort size and patient-separated evaluation must be established. No potassium model or performance result is claimed here.

### Development boundaries

The previously evaluated PTB-XL fold-10 cohort will not be used for further tuning or model selection. Newly adapted models require a documented development and evaluation plan. Georgia classification feasibility does not substitute for posterior-lead or potassium validation.

## Publication plan and research use

The immediate goal is an understandable, auditable model-building record. Code and compact, shareable artifacts will be added after review. Large source datasets and credentialed patient data are not intended for redistribution here.

Until executable code and dependencies are published, this repository should not be described as a fully reproducible implementation.

This is an ongoing academic research project, not a clinical diagnostic product. Completed findings, exploratory work and planned extensions are distinguished throughout.

Project documentation was prepared with AI assistance from author-supplied experiment records. Source artifacts remain the authority for exact methods and results.
