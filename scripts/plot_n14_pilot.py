"""Render the public Notebook 14 chart from aggregate pilot outputs."""

import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "results/candidate_c/n14_fold9_pilot_6dp.csv"
OUTPUT = ROOT / "docs/figures/n14-fold9-pilot.svg"


def main():
    with SOURCE.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    targets = [row["target"] for row in rows]
    if targets != ["NORM", "MI", "STTC", "CD", "HYP"] or any(
        row["paired_n"] != "3" for row in rows
    ):
        raise ValueError("Expected the frozen five-class pilot with three pairs per class.")

    installed = set(font_manager.get_font_names())
    fonts = ("Noto Sans CJK TC", "PingFang TC", "Heiti TC", "Noto Sans CJK JP")
    font = next((name for name in fonts if name in installed), None)
    if font is None:
        raise RuntimeError("Install a Traditional Chinese font such as Noto Sans CJK TC.")
    plt.rcParams.update({
        "font.family": [font, "DejaVu Sans"],
        "svg.fonttype": "path",
        "svg.hashsalt": "candidate-c-n14-pilot",
        "axes.spines.top": False,
        "axes.spines.right": False,
    })
    fig, (mask_ax, chroma_ax) = plt.subplots(1, 2, figsize=(11, 4.5), layout="constrained")
    fig.patch.set_facecolor("#ffffff")
    fig.suptitle("Candidate C · PTB-XL fold 9 pilot  /  第 9 折先導分析",
                 fontsize=16, fontweight="bold")
    x = list(range(len(rows)))
    for arm, offset, color, label in [
        ("color", -0.18, "#136F90", "Color / 彩色"),
        ("grayscale", 0.18, "#606A76", "Grayscale / 灰階"),
    ]:
        mask_ax.bar([position + offset for position in x],
                    [float(row[f"{arm}_logit_advantage"]) for row in rows],
                    width=0.34, color=color, label=label)
    mask_ax.set_title("A  Top mask vs matched random\n高歸因遮罩與配對隨機遮罩", loc="left")
    mask_ax.set_ylabel("Mean logit advantage / 平均 logit 優勢")
    mask_ax.legend(frameon=False, fontsize=9)
    mask_ax.set_ylim(-0.105, 0.275)

    chroma = [float(row["color_chroma_probability_change_pp"]) for row in rows]
    bars = chroma_ax.bar(x, chroma, width=0.62,
                        color=["#136F90" if value >= 0 else "#B4552D" for value in chroma])
    chroma_ax.bar_label(bars, labels=[f"{value:+.2f}" for value in chroma],
                        padding=3, fontsize=9)
    chroma_ax.set_title("B  Chroma removal · color arm\n色度移除 · 彩色組", loc="left")
    chroma_ax.set_ylabel("Mean probability change / 平均機率變化 (pp)")
    chroma_ax.set_ylim(-16, 32)

    for ax in (mask_ax, chroma_ax):
        ax.set_xticks(x, targets)
        ax.axhline(0, color="#313747", lw=0.9)
        ax.set_axisbelow(True)
        ax.grid(axis="y", color="#e4e7ec", linewidth=0.8)
        ax.set_xlabel("Three quantitative pairs per class / 每類三組量化配對")

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUTPUT, facecolor="white", metadata={"Date": None})
    plt.close(fig)


if __name__ == "__main__":
    main()
