"""Compare regenerated N14 probabilities with the N11 fold-9 archive.
以 N11 第 9 折的封存結果比對 N14 重新產生的驗證機率。
"""

import argparse
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

from .evaluate import ARM_IDS, KEYS, PROB, SPLIT_SHA, TARGETS, aligned_probabilities, sha256

ROOT = Path(__file__).resolve().parents[2]
ARMS = dict(zip(("color", "gray"), ARM_IDS, strict=True))


def read_keys(path, extra=()):
    return pd.read_csv(path, usecols=[*KEYS, *extra], dtype={k: "int64" for k in KEYS})


def compare(args):
    if not np.isfinite(args.atol) or not 0 <= args.atol <= 1:
        raise ValueError("Tolerance must be a finite probability difference / 容許差須為有限機率差值")
    arm_id = ARMS[args.arm]
    run = json.loads(args.validation_manifest.read_text(encoding="utf-8"))
    protocol = ROOT / "configs/notebook11_candidate_c_protocol_locked_v1_20261018T162842Z.json"
    if (run["test_evaluation_performed"] is not False or run["protocol_sha256"] != sha256(protocol)
            or run["split_manifest_sha256"] != SPLIT_SHA or sha256(args.split) != SPLIT_SHA):
        raise ValueError("Validation manifest, protocol or split mismatch / 驗證清單、流程或切分檔不符")
    records = {r["arm_id"]: r for r in run["arms"]}
    if len(run["arms"]) != 2 or set(records) != set(ARM_IDS):
        raise ValueError("Unexpected validation arms / 驗證組別不符")
    record = records[arm_id]
    registry = pd.read_csv(ROOT / "docs/model_registry.csv").set_index("model_id")
    if (record["checkpoint_sha256"] != registry.at[arm_id, "checkpoint_sha256"]
            or record["predictions_sha256"] != sha256(args.reference)
            or record["probability_columns"] != PROB or record["test_evaluation_performed"] is not False):
        raise ValueError("Archived reference differs for this arm / 此組封存參照檔不符")
    split = read_keys(args.split, ["split"])
    meta = split.loc[split["split"].eq("validation"), KEYS].reset_index(drop=True)
    if len(meta) != 2146 or any(not meta[k].is_unique for k in KEYS):
        raise ValueError("Invalid frozen validation IDs / 驗證集識別碼不符")
    reference = aligned_probabilities(read_keys(args.reference, PROB), meta)
    if args.subset is not None:
        selected = read_keys(args.subset)
        indices = pd.MultiIndex.from_frame(meta).get_indexer(pd.MultiIndex.from_frame(selected))
        if len(indices) == 0 or (indices < 0).any() or len(np.unique(indices)) != len(indices):
            raise ValueError("Subset must contain unique validation pairs / 子集須為不重複的驗證集鍵值")
        meta, reference = selected, reference[indices]
    fresh = aligned_probabilities(read_keys(args.reproduced, PROB), meta)
    errors = np.abs(fresh - reference)
    return {"arm_id": arm_id, "validation_ecgs": len(meta), "atol": args.atol,
            "all_within_tolerance": bool(np.all(errors <= args.atol)),
            "max_absolute_error": dict(zip(TARGETS, errors.max(axis=0).tolist(), strict=True)),
            "values_above_tolerance": dict(zip(TARGETS, (errors > args.atol).sum(axis=0).tolist(), strict=True))}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    for key, desc in (("split", "Frozen split / 凍結切分表"), ("validation-manifest", "N11 validation manifest / N11 驗證清單"),
                      ("reference", "Original validation CSV / 原始驗證檔"), ("reproduced", "Fresh probabilities / 重算機率檔")):
        parser.add_argument("--" + key, required=True, type=Path, help=desc)
    parser.add_argument("--arm", choices=ARMS, required=True, help="Model arm / 模型組別")
    parser.add_argument("--atol", type=float, required=True, help="Prespecified absolute tolerance / 預先指定的絕對容許差")
    parser.add_argument("--subset", type=Path, help="Prespecified validation keys / 預選驗證集鍵值表")
    args = parser.parse_args(argv)
    try:
        result = compare(args)
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(2, f"Input error / 輸入錯誤 — {exc}\n")
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["all_within_tolerance"] else 1


if __name__ == "__main__":
    sys.exit(main())
