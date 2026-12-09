# Reproduction guide — evidence-first release plan
Updated: 2026-12-09

Status: documentation only. This is not yet an executable reproduction recipe.
Registry entries come from author-supplied records, not a fresh artifact audit.
PENDING means unknown or not inspected; it never means a successful check.

## Three different goals
1. Recalculate metrics from saved predictions: requires predictions, aligned labels, patient IDs and evaluation code.
2. Reproduce inference: additionally requires exact model source, checkpoint, preprocessing and environment.
3. Repeat training: additionally requires initialization, train data, sampling order, optimizer, precision and stopping rules.

Success at one level does not prove success at the next.

## First release: N06
Obtain original model-definition and inference/training source, run_config.json,
the frozen split, preprocessing code/configuration, scaling specification,
best checkpoint, test predictions and training history.
Extract original code into src/models/ only after inspecting it.
Preserve original configurations in configs/; label any migration separately.
Do not fabricate requirements.txt from package names mentioned in prose.

## Verification sequence
1. Inventory files, sizes, hashes and originating notebook/version.
2. Verify the frozen split against:
   935cbe9c3f51fcc664e816e4703062839a0bc46fc16882dc6a5049c0c43738ae
3. Verify ECG-to-array mappings and patient-separated splits.
4. Verify target order NORM, MI, STTC, CD, HYP.
5. Check signal units, lead order, resampling/filtering and model scaling.
6. Inspect architecture and load checkpoint with expected keys/shapes.
7. Reproduce a small fixed validation batch. Compare probabilities to saved
   outputs using an explicitly justified tolerance; investigate discrepancies.
8. Recalculate selected metrics from saved evaluation outputs.
9. Record discrepancies, environment and command sequence.
10. Publish only shareable reviewed artifacts and a tested quick-start.

No training is required merely to publish source or replot saved results.
Do not tune on the already evaluated fold-10 cohort.

## Candidate C follow-on release
Color: 384 x 512 RGB. Gray: PIL RGB-to-L then three equal channels.
Recorded normalization: image / 127.5 - 1.0.
Exact renderer, plotting dependencies and image geometry must be inspected.
Grayscale must derive from the same color rendering, not an independently
drawn waveform with altered geometry.

Historical checkpoints were reportedly verified; see model_registry.csv.
The original cache manifest expected hash is:
7e72a862fd5655c347c527dca6451a0f865cd82eac9e039c5cf3830b6a3a656a
It was not recovered exactly. Rebuilt files require new identifiers and a
recorded relationship to the historical run, not replacement provenance.

## Evaluation interpretation
Record attempted and valid bootstrap draws, random seed, interval construction
and the exact patient-cluster resampling procedure. Use identical resamples for
paired arms. Patient-bootstrap uncertainty does not estimate training-seed
variability. Full-cohort and post-hoc matched analyses remain separate.
Do not reconstruct exact differences from rounded README values.

## Release completion
- Source imported from original artifacts with attribution and permissions reviewed.
- Environment and commands actually tested.
- Inference parity documented.
- Data acquisition instructions provided without prohibited redistribution.
- Known limitations retained.
- Source, configs and compact outputs backed up and hash-verified.

Until those conditions are met, describe the release as documentation, not a
fully reproduced implementation.
