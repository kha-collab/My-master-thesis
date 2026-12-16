"""Check saved N07 fold-9 probabilities / 比對 N07 第 9 折封存預測機率。"""

import argparse
import csv
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

from .evaluate import KEYS, PROB, SPLIT_SHA, TARGETS, aligned_probabilities, sha256

VALIDATION_ECGS = 2146
VALIDATION_PATIENTS = 1917
P99_LIMIT = 0.0005
MAX_LIMIT = 0.001


def verify_hash(path, expected):
    actual = sha256(path)
    if actual != expected.lower():
        raise ValueError(f"SHA-256 mismatch / 雜湊不符 ({path.name})")
    return actual


def validation_rows(path):
    columns = [*KEYS, "patient_id", "strat_fold", "split"]
    split = pd.read_csv(path, usecols=columns,
                        dtype={col: "int64" for col in columns if col != "split"})
    if split["split"].isna().any() or not split["ecg_id"].is_unique or not split["target_row"].is_unique:
        raise ValueError("Invalid split identifiers / 切分識別欄位不符")
    validation = split["split"].eq("validation")
    if not validation.equals(split["strat_fold"].eq(9)):
        raise ValueError("Validation and fold 9 disagree / 驗證集與第 9 折不一致")
    rows = split.loc[validation].reset_index(drop=True)
    if (len(rows) != VALIDATION_ECGS or rows["patient_id"].nunique() != VALIDATION_PATIENTS
            or not set(rows["patient_id"]).isdisjoint(split.loc[~validation, "patient_id"])):
        raise ValueError("Invalid validation cohort / 驗證集筆數或病人切分不符")
    return rows


def read_predictions(path, meta):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        header = next(csv.reader(handle), [])
    if len(header) != len(set(header)):
        raise ValueError("Duplicate CSV headers / CSV 欄名重複")
    found = [[f"{prefix}{target}" for target in TARGETS]
             for prefix in ("prob_", "probability_")]
    schemas = [columns for columns in found if set(columns).issubset(header)]
    if "ecg_id" not in header or len(schemas) != 1:
        raise ValueError("Expected ECG ID and one probability schema / 須有 ECG ID 與單一機率欄位格式")
    columns = schemas[0]
    keys = KEYS if "target_row" in header else ["ecg_id"]
    frame = pd.read_csv(path, usecols=[*keys, *columns],
                        dtype={key: "int64" for key in keys},
                        float_precision="round_trip", skip_blank_lines=False)
    if "target_row" not in frame:
        frame["target_row"] = frame["ecg_id"].map(meta.set_index("ecg_id")["target_row"])
    frame = frame.rename(columns=dict(zip(columns, PROB, strict=True)))
    return aligned_probabilities(frame, meta)


def compare_arm(args, arm, meta):
    reference = getattr(args, f"{arm}_reference")
    reproduced = getattr(args, f"{arm}_reproduced")
    reference_sha = verify_hash(reference, getattr(args, f"{arm}_reference_sha256"))
    differences = np.abs(read_predictions(reproduced, meta) - read_predictions(reference, meta))
    p99s = np.quantile(differences, 0.99, axis=0, method="linear")
    maxima = differences.max(axis=0)
    exceedances = (differences > MAX_LIMIT).sum(axis=0)
    results = {
        target: {
            "p99_absolute_difference": float(p99s[index]),
            "max_absolute_difference": float(maxima[index]),
            "above_max_tolerance": int(exceedances[index]),
            "pass": bool(p99s[index] <= P99_LIMIT and maxima[index] <= MAX_LIMIT),
        }
        for index, target in enumerate(TARGETS)
    }
    return {
        "reference_sha256_verified": reference_sha,
        "reproduced_sha256_observed": sha256(reproduced),
        "matched_ecgs": len(meta),
        "classes": results,
        "pass": all(row["pass"] for row in results.values()),
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--split", required=True, type=Path, help="Frozen split CSV / 凍結切分 CSV")
    parser.add_argument("--split-sha256", default=SPLIT_SHA,
                        help="Trusted split digest / 可信的切分檔 SHA-256")
    for arm in ("age-color", "grayscale"):
        parser.add_argument(f"--{arm}-reference", required=True, type=Path)
        parser.add_argument(f"--{arm}-reference-sha256", required=True)
        parser.add_argument(f"--{arm}-reproduced", required=True, type=Path)
    args = parser.parse_args(argv)
    try:
        split_sha = verify_hash(args.split, args.split_sha256)
        meta = validation_rows(args.split)
        arms = {arm.replace("_", "-"): compare_arm(args, arm, meta)
                for arm in ("age_color", "grayscale")}
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(2, f"Input error / 輸入錯誤 — {exc}\n")
    passed = all(arm["pass"] for arm in arms.values())
    print(json.dumps({"scope": "N07 validation fold 9", "split_sha256_verified": split_sha,
                      "validation_ecgs": len(meta), "validation_patients": VALIDATION_PATIENTS,
                      "p99_limit": P99_LIMIT, "max_limit": MAX_LIMIT, "arms": arms,
                      "pass": passed}, indent=2))
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
