"""Score saved Candidate C predictions with paired patient resampling.
依病人成對重抽樣，計算 Candidate C 兩組預測的指標與信賴區間。
"""

import argparse
import csv
import hashlib
import json
import math
import sys
from pathlib import Path

import numpy as np
import pandas as pd

from .metrics import metric_vector

TARGETS = ("NORM", "MI", "STTC", "CD", "HYP")
METRICS = ("AUROC", "AP", "BCE", "Brier")
SEED = 20261020
DRAWS = 2000
SPLIT_SHA = "935cbe9c3f51fcc664e816e4703062839a0bc46fc16882dc6a5049c0c43738ae"
ARM_IDS = ("legacy_xception_candidate_c_color_seed42",
           "legacy_xception_candidate_c_luminance_gray_seed42")
SPLIT_COUNTS = {"train": 17083, "validation": 2146, "test": 2158}
KEYS = ["ecg_id", "target_row"]
PROB = [f"prob_{label}" for label in TARGETS]


def sha256(path):
    with Path(path).open("rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest()


def aligned_probabilities(frame, meta):
    """Align by both saved identifiers / 依兩個儲存的識別欄位對齊。"""
    if len(frame) != len(meta):
        raise ValueError("Prediction row count differs / 預測筆數不符")
    for name in KEYS:
        if frame[name].isna().any() or not frame[name].is_unique:
            raise ValueError(f"Missing or repeated prediction key / 預測鍵值缺漏或重複 ({name})")
    keys = pd.MultiIndex.from_frame(meta[KEYS])
    indexed = frame.set_index(KEYS)
    if not keys.is_unique or not keys.isin(indexed.index).all():
        raise ValueError("ECG and target-row identifiers differ / ECG 與標籤列未對齊")
    values = indexed.reindex(keys)[PROB].to_numpy(dtype=np.float64)
    if not np.isfinite(values).all() or np.any((values < 0) | (values > 1)):
        raise ValueError("Invalid probability / 機率值無效")
    return values


def read_historical(split_path, evaluation_path, color_path, gray_path):
    if sha256(split_path) != SPLIT_SHA:
        raise ValueError("Frozen split SHA-256 mismatch / 凍結切分檔雜湊不符")
    run = json.loads(Path(evaluation_path).read_text(encoding="utf-8"))
    if (run["status"] != "complete" or run["split_manifest_sha256"] != SPLIT_SHA
            or run["test_label_columns"] != list(TARGETS)):
        raise ValueError("Incompatible evaluation manifest / 評估清單與此實驗不符")
    arms = {arm["arm_id"]: arm for arm in run["arms"]}
    if set(arms) != set(ARM_IDS) or len(run["arms"]) != 2:
        raise ValueError("Expected the two Candidate C arms / 應包含兩個 Candidate C 實驗組")
    for arm, path in zip(ARM_IDS, (color_path, gray_path), strict=True):
        if sha256(path) != arms[arm]["predictions_sha256"]:
            raise ValueError(f"Prediction SHA-256 mismatch / 預測檔雜湊不符 ({arm})")

    meta = pd.read_csv(split_path, usecols=[*KEYS, "patient_id", "split"],
                       dtype={k: "int64" for k in [*KEYS, "patient_id"]}, skip_blank_lines=False)
    if len(meta) != sum(SPLIT_COUNTS.values()) or meta["split"].value_counts().to_dict() != SPLIT_COUNTS:
        raise ValueError("Unexpected split counts / 切分筆數不符")
    is_test = meta["split"].eq("test")
    test = meta.loc[is_test].reset_index(drop=True)
    if (any(not test[k].is_unique for k in KEYS) or test["patient_id"].nunique() != 1877
            or not set(test["patient_id"]).isdisjoint(meta.loc[~is_test, "patient_id"])):
        raise ValueError("Invalid test IDs or patient overlap / 測試識別碼或病人切分有誤")
    positions = set(np.flatnonzero(is_test.to_numpy()))
    truth = pd.read_csv(split_path, usecols=["target_row", *TARGETS], skip_blank_lines=False,
                        skiprows=lambda n: n > 0 and n - 1 not in positions)
    if not np.array_equal(test["target_row"], truth["target_row"]):
        raise ValueError("Label row order differs / 標籤列順序不符")
    y = truth[list(TARGETS)].to_numpy(dtype=np.float64)
    if not np.isin(y, [0, 1]).all():
        raise ValueError("Targets must be binary / 標籤須為二元值")

    predictions = []
    for path in (color_path, gray_path):
        frame = pd.read_csv(path, usecols=[*KEYS, *PROB], dtype={k: "int64" for k in KEYS})
        # Historical test CSVs store float32 values with nine significant digits.
        # 原始測試機率以九位有效數字儲存，評分前還原 float32。
        predictions.append(aligned_probabilities(frame, test).astype(np.float32))
    return y, *predictions, test["patient_id"].to_numpy()


def paired_results(y, color, gray, patients, draws=DRAWS, seed=SEED):
    """Percentile intervals for gray minus color / 灰階減彩色的百分位信賴區間。"""
    def score(probabilities, weights=None):
        result = metric_vector(y, probabilities, weights)
        if result is not None:
            return np.stack([result[m] for m in METRICS])
        return None

    c, g = score(color), score(gray)
    if c is None or g is None:
        raise ValueError("Each label needs both classes / 每個標籤皆須有陽性與陰性樣本")
    unique, inverse = np.unique(patients, return_inverse=True)
    rng = np.random.default_rng(seed)
    differences = []
    for _ in range(draws):
        sampled = rng.integers(0, len(unique), size=len(unique))
        weights = np.bincount(sampled, minlength=len(unique))[inverse].astype(np.float64)
        a, b = score(color, weights), score(gray, weights)
        if a is not None and b is not None:
            differences.append(b - a)
    if not differences:
        raise ValueError("No valid paired draw / 無有效成對抽樣")

    def add_macro(values):
        return np.concatenate([values, values.mean(axis=-1, keepdims=True)], axis=-1)

    low, high = np.percentile(add_macro(np.stack(differences)), [2.5, 97.5], axis=0)
    delta = add_macro(g - c)
    c, g = add_macro(c), add_macro(g)
    for m, metric in enumerate(METRICS):
        for j, target in enumerate((*TARGETS, "MACRO")):
            yield {"target": target, "metric": metric, "color": c[m, j],
                   "luminance_gray": g[m, j], "gray_minus_color": delta[m, j],
                   "ci95_low": low[m, j], "ci95_high": high[m, j],
                   "valid_bootstrap_draws": len(differences)}


def check_reported(rows):
    """Compare all 24 historical rows at published precision / 核對 24 列公開精度。"""
    table = Path(__file__).resolve().parents[2] / "results/candidate_c/fold10_reported_4dp.csv"
    keys = ("color", "luminance_gray", "gray_minus_color", "ci95_low", "ci95_high")
    with table.open(encoding="utf-8", newline="") as handle:
        expected = {(r["target"], r["metric"]): r for r in csv.DictReader(handle)}
    observed = {(r["target"], r["metric"]): r for r in rows}
    if set(expected) != set(observed) or len(rows) != 24 or len(expected) != 24:
        raise ValueError("Incomplete result grid / 結果列不完整")
    for pair, reference in expected.items():
        actual = observed[pair]
        for col in keys:
            if not math.isclose(actual[col], float(reference[col]), abs_tol=0.000050000001, rel_tol=0):
                raise ValueError(f"Rounded reference differs / 與已公布精度不符 ({pair}, {col})")
        if actual["valid_bootstrap_draws"] != int(reference["valid_bootstrap_draws"]):
            raise ValueError(f"Valid draw count differs / 有效抽樣次數不符 ({pair})")


def synthetic_example():
    """Deterministic invented rows with repeated subjects / 含重複受試者的虛構資料。"""
    rng = np.random.default_rng(251)
    patients = np.repeat(np.arange(10), [1, 1, 2, 1, 2, 1, 1, 2, 1, 2])
    y = np.stack([np.roll(np.arange(len(patients)) % 2, j) for j in range(5)], axis=1)
    color = 0.20 + 0.22 * y + 0.42 * rng.random(y.shape)
    gray = 0.18 + 0.23 * y + 0.46 * rng.random(y.shape)
    return y, color, gray, patients


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_subparsers(dest="mode", required=True)
    modes.add_parser("demo", help="Synthetic inputs, 40 draws / 虛構資料，抽樣 40 次")
    cli = modes.add_parser("score", help="Score the archived N12 exports / 重算 N12 歷史預測")
    for key, desc in [("split", "Frozen supervised split / 凍結資料切分表"),
                      ("evaluation-manifest", "N12 evaluation manifest / N12 評估清單"),
                      ("color", "Color probabilities / 彩色組機率"),
                      ("gray", "Gray probabilities / 灰階組機率")]:
        cli.add_argument("--" + key, type=Path, required=True, help=desc)
    cli.add_argument("--check-reported", action="store_true",
                     help="Check all results at published precision / 核對 24 列的公開精度")
    args = parser.parse_args(argv)
    try:
        if args.mode == "demo":
            inputs, draws, source = synthetic_example(), 40, "synthetic_demo"
        else:
            inputs = read_historical(args.split, args.evaluation_manifest, args.color, args.gray)
            draws, source = DRAWS, "N12_archived_predictions"
        rows = list(paired_results(*inputs, draws=draws))
        if args.mode == "score" and args.check_reported:
            check_reported(rows)
            print("24 rows agree to reported precision / 24 列均符合已公布精度", file=sys.stderr)
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(2, f"Input error / 輸入錯誤 — {exc}\n")
    writer = csv.DictWriter(sys.stdout, fieldnames=["source", *rows[0]], lineterminator="\n")
    writer.writeheader()
    writer.writerows(dict(source=source, **row) for row in rows)


if __name__ == "__main__":
    main()
