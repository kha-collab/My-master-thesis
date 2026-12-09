# Candidate C — model-development card
Updated: 2026-12-09
Evidence status: author-reported records; original source not yet published here.

## Intended research task
Five-superclass multilabel classification of PTB-XL ECG representations.
Targets: NORM, MI, STTC, CD, HYP. HYP denotes hypertrophy, not hyperkalemia.
Not validated for clinical decisions, posterior-lead reconstruction or potassium.

## Paired arms
Both use timm legacy_xception and seed 42 with recorded shared initialization.
Color input is a 384 x 512 RGB render. The luminance control is PIL convert("L")
of that render, replicated across three channels. Recorded normalization is
x / 127.5 - 1.0.

Adam; learning rate 0.0001; weight decay 0; batch size 8.
Full fine-tuning; BCEWithLogitsLoss; maximum 30 epochs.
Best checkpoint selected by validation BCE; patience 7.
CUDA FP16 autocast and gradient scaling were recorded.
Exact library versions and renderer source remain release requirements.

## Cohort
17,083 training ECGs; 2,146 validation; 2,158 test ECGs from 1,877 patients.
See the registry and repository overview for split/checkpoint identifiers.

## Main reported result
Gray minus color macro AUROC difference: +0.0002,
reported 95% interval [-0.0031, +0.0035], with 2,000 valid paired
patient-bootstrap draws reported.
No clear overall color advantage was detected; equivalence was not established.

## Limitations
- Single recorded training seed per arm.
- Internal PTB-XL evaluation; external generalization not established.
- Original training-cache manifest not recovered exactly.
- No executable source or weights currently released in this repository.
- Explanations and clinical plausibility remain to be investigated.
- Repeated patient records require appropriate clustered uncertainty.

## Planned analysis
Verify validation-prediction parity, then run a bounded XAI pilot on the same
records in both arms. Define target score, perturbation baseline and evaluation
rules before scaling up. Include randomization and matched perturbation
controls. Do not select methods using fold-10 results.
