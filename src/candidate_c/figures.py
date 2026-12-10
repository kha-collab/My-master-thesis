"""Build the two public figures / 重建兩張公開圖。"""

import argparse
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import font_manager

from .renderer import luminance_rgb, render_candidate_c

ROOT = Path(__file__).resolve().parents[2]


def draw_intervals(table, dest):
    with table.open(encoding="utf-8", newline="") as handle:
        macro = {r["metric"]: r for r in csv.DictReader(handle) if r["target"] == "MACRO"}
    names = ("AUROC", "AP", "BCE", "Brier")
    fig, ax = plt.subplots(figsize=(8.6, 4.7))
    fig.subplots_adjust(left=0.12, right=0.97, top=0.78, bottom=0.22)
    fig.text(.12, .93, "Candidate C   |   Gray minus color   灰階減彩色",
             fontsize=18, weight="bold", color="#17354A")
    fig.text(.12, .847, "Paired differences in macro scores   宏平均分數的配對差異",
             fontsize=12, color="#365566")
    ax.axvline(0, color="#697E88", ls="--", lw=1.1)
    for k, metric in enumerate(names):
        row = macro[metric]
        mid, low, high = [float(row[col]) for col in ("gray_minus_color", "ci95_low", "ci95_high")]
        y = 3 - k
        ax.hlines(y, low, high, color="#22716F", lw=2.5)
        ax.vlines([low, high], y-.09, y+.09, color="#22716F", lw=1.7)
        ax.plot(mid, y, "o", color="#17354A", ms=7)
    ax.set_yticks([3, 2, 1, 0], names)
    ax.set_xlim(-.010, .010)
    ax.set_xticks([-.010, -.005, 0, .005, .010])
    ax.set_ylim(-.5, 3.5)
    ax.grid(axis="x", alpha=.12)
    ax.tick_params(length=0, pad=7)
    for sp in ax.spines.values():
        sp.set_visible(False)
    fig.text(.12,.075,"95% percentile intervals   百分位法 95% 信賴區間     ·     1,877 patients   1,877 位病人", fontsize=10)
    fig.savefig(dest, dpi=150, facecolor="white")
    plt.close(fig)


def draw_rendering(dest):
    # Invented analytic signals, with no physiological interpretation / 人工數學訊號。
    t = np.arange(2500, dtype=np.float32) / 250
    signal = np.stack([np.sin(2*np.pi*(.75+i/30)*t + i/8)
                       + .30*np.cos(2*np.pi*2.2*t) for i in range(12)], axis=-1)
    rgb = render_candidate_c(signal)
    fig, axes = plt.subplots(1, 2, figsize=(9.0, 4.0))
    fig.subplots_adjust(left=.02, right=.98, top=.82, bottom=.10, wspace=.04)
    for ax, label, img in zip(axes, ("Lead-coded RGB   導程著色", "Matched luminance   對應亮度灰階"),
                              (rgb, luminance_rgb(rgb)), strict=True):
        ax.imshow(img, interpolation="nearest")
        ax.set_title(label, fontsize=13, color="#17354A", weight="bold")
        ax.set_axis_off()
    fig.text(.5,.03,"Fabricated input signals   人工模擬訊號", ha="center", fontsize=10, color="#365566")
    fig.savefig(dest, dpi=150, facecolor="white")
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=ROOT/"docs"/"figures",
                        help="PNG directory / PNG 輸出目錄")
    args = parser.parse_args()
    available = font_manager.get_font_names()
    options = ("Noto Sans CJK TC", "PingFang TC", "Microsoft JhengHei", "Noto Sans CJK JP")
    font = next((f for f in options if f in available), None)
    if not font:
        parser.exit(2, "Install a Traditional Chinese font listed in the guide / 請安裝指南所列的中文字型。\n")
    with plt.rc_context({"font.family": font}):
        args.output_dir.mkdir(parents=True, exist_ok=True)
        draw_intervals(ROOT/"results/candidate_c/fold10_reported_4dp.csv", args.output_dir/"candidate-c-intervals.png")
        draw_rendering(args.output_dir/"candidate-c-rendering.png")


if __name__ == "__main__":
    main()
