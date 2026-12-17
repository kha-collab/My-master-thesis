"""Regenerate the public N14 figures from aggregate data / 以彙總資料重製 N14 公開圖表。"""

import csv
import os
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.font_manager import fontManager

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "results/notebook14/pilot_aggregate.csv"
OUTPUT = ROOT / "docs/figures"
COLOR = "#086c80"
GRAY = "#77869b"
NEGATIVE = "#9e4b35"
INK = "#172b42"


def plot():
    with SOURCE.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    labels = [row["target"] for row in rows]
    positions = list(range(len(rows)))
    quantitative_count = sum(int(row["n_pairs"]) for row in rows)
    illustration_count = 3

    if font_path := os.environ.get("N14_CJK_FONT"):
        fontManager.addfont(font_path)
    fonts = {font.name for font in fontManager.ttflist}
    bilingual = "Noto Sans CJK TC" in fonts

    def label(english, chinese):
        return f"{english}\n{chinese}" if bilingual else english

    plt.rcParams.update({
        "font.family": "Noto Sans CJK TC" if bilingual else "DejaVu Sans",
        "text.color": INK, "axes.labelcolor": INK, "axes.spines.top": False,
        "axes.spines.right": False, "axes.spines.left": False,
        "xtick.color": INK, "ytick.color": INK, "font.size": 10,
    })
    OUTPUT.mkdir(parents=True, exist_ok=True)

    figure, axes = plt.subplots(1, 2, figsize=(11, 4.5), layout="constrained")
    figure.suptitle(label("N14 pilot · Three selected ECGs per target",
                          "N14 先導分析 · 每類三筆選定心電圖"), weight="bold")
    masking, chroma = axes
    for field, offset, color, caption in (
        ("color_logit_advantage", -0.18, COLOR, "Color 彩色" if bilingual else "Color"),
        ("gray_logit_advantage", 0.18, GRAY, "Gray 灰階" if bilingual else "Gray"),
    ):
        masking.bar([p + offset for p in positions], [float(r[field]) for r in rows],
                    width=0.34, color=color, label=caption, zorder=3)
    masking.set_title(label("Top mask vs matched random masks", "高歸因遮罩與配對隨機遮罩"))
    masking.set_ylabel(label("Mean difference in logit drop", "平均 logit 降幅差"))
    masking.legend(frameon=False, loc="upper left", ncols=2)
    masking.set_ylim(-0.1, 0.29)

    values = [float(r["color_chroma_change_pp"]) for r in rows]
    bars = chroma.bar(positions, values, width=0.57,
                      color=[COLOR if v >= 0 else NEGATIVE for v in values], zorder=3)
    for bar, value in zip(bars, values, strict=True):
        chroma.annotate(f"{value:+.2f}", (bar.get_x() + bar.get_width() / 2, value),
                        xytext=(0, 4 if value >= 0 else -4), textcoords="offset points",
                        ha="center", va="bottom" if value >= 0 else "top", fontsize=9)
    chroma.set_title(label("Chroma removal · Color model", "移除色度 · 彩色模型"))
    chroma.set_ylabel(label("Mean probability change (pp)", "平均機率變化（百分點）"))
    chroma.set_ylim(-17, 32)

    for axis in axes:
        axis.set_xticks(positions, labels)
        axis.axhline(0, color=INK, linewidth=0.9)
        axis.grid(axis="y", color="#dce4eb", linewidth=0.7)
    figure.savefig(OUTPUT / "n14-pilot-effects.png", dpi=160, facecolor="white")
    plt.close(figure)

    figure, axis = plt.subplots(figsize=(6.4, 3.8), layout="constrained")
    wedges, _ = axis.pie(
        [quantitative_count, illustration_count], startangle=90,
        colors=[COLOR, "#b5cadb"], wedgeprops={"width": 0.28, "edgecolor": "white"},
    )
    axis.text(0, 0, label(f"{quantitative_count + illustration_count} pairs", f"{quantitative_count + illustration_count} 組配對"),
              ha="center", va="center", fontsize=16, weight="bold")
    axis.set_title(label("N14 completed pairs by role", "N14 已完成配對的用途"), weight="bold")
    axis.legend(wedges, [label(f"{quantitative_count} quantitative", "量化分析"),
                         label(f"{illustration_count} illustrations", "圖例展示")],
                loc="center left", bbox_to_anchor=(0.92, 0.5), frameon=False)
    figure.savefig(OUTPUT / "n14-pilot-pair-roles.png", dpi=160, facecolor="white")
    plt.close(figure)


if __name__ == "__main__":
    plot()
