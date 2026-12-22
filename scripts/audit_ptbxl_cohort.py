"""Reconcile the original PTB-XL cohort using local data / 以本機檔案核對原始 PTB-XL 研究族群。"""

import argparse
import ast
import hashlib
import json
from pathlib import Path

import pandas as pd

TARGETS = ["NORM", "MI", "STTC", "CD", "HYP"]
FOLD_TO_SPLIT = {**dict.fromkeys(range(1, 9), "train"), 9: "validation", 10: "test"}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(path):
    with path.open("rb") as source:
        return hashlib.file_digest(source, "sha256").hexdigest()


def index(path):
    return pd.read_csv(path).set_index("ecg_id", verify_integrity=True)


def audit(paths):
    source = index(paths.source)
    decisions = index(paths.qc)
    ready = index(paths.ready)
    frozen = index(paths.split)
    scp = pd.read_csv(paths.scp, index_col=0)
    require(scp.index.is_unique, "Repeated SCP code / SCP 代碼重複")
    diagnostic = scp.loc[scp["diagnostic"].eq(1), "diagnostic_class"]
    require(set(diagnostic) == set(TARGETS), "Unexpected superclass mapping / 診斷大類映射不符")
    mapped = diagnostic.to_dict()

    require(set(source.index) == set(decisions.index), "Source and QC IDs differ / 來源與品管 ID 不符")
    require(source.loc[decisions.index, "patient_id"].eq(decisions["patient_id"]).all(),
            "QC patient links differ / 品管病人連結不符")
    use = decisions["use_for_model"].map(lambda value: str(value).strip().lower())
    require(use.isin(["true", "false"]).all(), "Invalid QC eligibility flag / 品管納入標記無效")
    require(set(decisions.index[use.eq("true")]) == set(ready.index), "QC and ready IDs differ / 品管與可用 ID 不符")
    excluded = decisions.loc[use.eq("false")]
    require(excluded.index.tolist() == [12722] and excluded.loc[12722, "min_lead_std"] == 0
            and excluded.loc[12722, "qc_reason"] == "LOW_VARIANCE_OR_FLAT_LEAD",
            "Unexpected signal-QC exclusions / 訊號品管排除結果不符")

    fields = ["patient_id", "strat_fold", "age", "sex"]
    pd.testing.assert_frame_equal(source.loc[ready.index, fields], ready[fields], check_dtype=False)
    pd.testing.assert_series_equal(source.loc[ready.index, "scp_codes"].map(ast.literal_eval),
                                   ready["scp_codes"].map(ast.literal_eval))
    # Code presence defines labels, including entries whose recorded likelihood is zero.
    # 依診斷碼是否出現建立標籤，保留記錄的可能性數值為零的代碼。
    classes = ready["scp_codes"].map(lambda value: {mapped[code] for code in ast.literal_eval(value) if code in mapped})
    labels = pd.DataFrame({target: classes.map(lambda row: int(target in row)) for target in TARGETS})
    eligible = labels.loc[labels.any(axis=1)]
    require(set(eligible.index) == set(frozen.index), "Mapped and frozen ECG IDs differ / 映射與凍結 ECG ID 不符")
    pd.testing.assert_frame_equal(eligible.loc[frozen.index], frozen[TARGETS], check_dtype=False)
    keys = ["patient_id", "strat_fold", "array_index"]
    pd.testing.assert_frame_equal(ready.loc[frozen.index, keys], frozen[keys], check_dtype=False)
    require(frozen["strat_fold"].map(FOLD_TO_SPLIT).eq(frozen["split"]).all(),
            "Frozen split disagrees with fold / 凍結切分與分折不符")
    require(frozen.groupby("patient_id")["split"].nunique().le(1).all(),
            "Patients span partitions / 病人跨越資料切分")

    counts = [len(source), len(ready), len(frozen)]
    require(counts == [21799, 21798, 21387], "Unexpected cohort counts / 研究族群筆數不符")
    return {
        "source_ecgs": counts[0],
        "preprocessing_ready_ecgs": counts[1],
        "supervised_ecgs": counts[2],
        "excluded_by_signal_qc": len(excluded),
        "without_mapped_diagnostic_superclass": len(ready) - len(eligible),
        "split_counts": frozen["split"].value_counts().to_dict(),
        "label_positive_counts": eligible.sum().to_dict(),
        "raw_age_300": {
            "source": int(source["age"].eq(300).sum()),
            "preprocessing_ready": int(ready["age"].eq(300).sum()),
            "supervised": int(ready.loc[frozen.index, "age"].eq(300).sum()),
        },
        "input_sha256": {name: digest(path) for name, path in vars(paths).items()},
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name, help_text in (
        ("source", "PTB-XL v1.0.3 metadata / 原始後設資料"),
        ("scp", "PTB-XL v1.0.3 SCP dictionary / SCP 字典"),
        ("qc", "Archived N03 final QC decisions / 封存 N03 品管決定"),
        ("ready", "Archived N03 model-ready index with metadata / 封存 N03 可用索引與後設資料"),
        ("split", "Frozen supervised split manifest / 凍結監督式切分清單"),
    ):
        parser.add_argument(f"--{name}", type=Path, required=True, help=help_text)
    args = parser.parse_args()
    try:
        result = audit(args)
    except (AssertionError, KeyError, OSError, ValueError, SyntaxError) as error:
        parser.exit(2, f"Cohort audit failed / 族群查核失敗 ({type(error).__name__})\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
