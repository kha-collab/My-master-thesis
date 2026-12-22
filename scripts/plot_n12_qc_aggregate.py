"""Plot the final public N12 QC counts on CPU / 繪製 N12 最終公開品管筆數。"""

import csv
import os
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.font_manager import fontManager

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "results/supervisor-review/n12_qc_aggregate.csv"
OUTPUT = ROOT / "docs/figures/n12-final-qc.png"


def main():
    with SOURCE.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    thresholds = [row for row in rows if row["panel"] == "threshold"]
    tags = [row for row in rows if row["panel"] == "tag"]

    if font_file := os.environ.get("N12_CJK_FONT"):
        fontManager.addfont(font_file)
    has_tc = any(font.name == "Noto Sans CJK TC" for font in fontManager.ttflist)

    def bilingual(english, chinese):
        return f"{english}\n{chinese}" if has_tc else english

    ink = "#183047"
    teal = "#117687"
    blue = "#4b6688"
    with plt.rc_context({
        "font.family": "Noto Sans CJK TC" if has_tc else "DejaVu Sans",
        "font.size": 10,
        "text.color": ink,
        "axes.labelcolor": ink,
        "axes.titlecolor": ink,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "xtick.color": ink,
        "ytick.color": ink,
    }):
        figure, (screen, annotated) = plt.subplots(
            1, 2, figsize=(10.7, 4.65), layout="constrained",
            gridspec_kw={"width_ratios": [0.95, 1.2]},
        )
        figure.suptitle(bilingual("N12 · Synthetic posterior-lead quality control",
                                   "N12 · 合成後壁導程品質控管"), fontsize=16, weight="bold")
        screen.set_title(bilingual("Amplitude thresholds · Nested counts", "振幅門檻 · 筆數為包含關係"))
        counts = [int(row["records"]) for row in thresholds]
        bars = screen.bar([row["label_en"] for row in thresholds], counts,
                          width=0.52, color=teal, zorder=3)
        screen.bar_label(bars, padding=4)
        screen.set(ylim=(0, max(counts) * 1.17),
                   ylabel=bilingual("Records", "筆數"))
        screen.grid(axis="y", color="#dce4eb", linewidth=0.7)
        screen.set_xlabel(bilingual("38 flagged records retained", "38 筆標記紀錄全數保留"))

        annotated.set_title(bilingual("Source-trace tags · 38 reviewed", "來源波形標記 · 複核 38 筆"))
        labels = [bilingual(row["label_en"], row["label_zh"]) for row in tags]
        tag_counts = [int(row["records"]) for row in tags]
        bars = annotated.barh(labels, tag_counts, height=0.52, color=blue, zorder=3)
        annotated.bar_label(bars, padding=4)
        annotated.invert_yaxis()
        annotated.set(xlim=(0, max(tag_counts) * 1.19),
                      xlabel=bilingual("Records per tag · Tags can overlap", "各標記筆數 · 同筆可有多個標記"))
        annotated.grid(axis="x", color="#dce4eb", linewidth=0.7)
        OUTPUT.parent.mkdir(parents=True, exist_ok=True)
        figure.savefig(OUTPUT, dpi=170, facecolor="white")
        plt.close(figure)


if __name__ == "__main__":
    main()
