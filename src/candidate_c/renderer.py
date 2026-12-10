"""Candidate C rendering from the archived N12 evaluation cell.
來自 N12 評估程式的 Candidate C 影像繪製函式。
"""

import matplotlib.pyplot as plt
import numpy as np
from PIL import Image


LEAD_NAMES = [
    "I", "II", "III", "aVR", "aVL", "aVF",
    "V1", "V2", "V3", "V4", "V5", "V6",
]
LEAD_COLORS = [
    "#D55E00", "#0072B2", "#009E73", "#CC79A7",
    "#E69F00", "#56B4E9", "#332288", "#AA4499",
    "#117733", "#44AA99", "#882255", "#999933",
]


def render_candidate_c(ecg):
    """Reproduce Notebook 11 Candidate C color rendering."""
    ecg = np.asarray(ecg)
    if ecg.shape != (2500, 12) or not np.isfinite(ecg).all():
        raise ValueError("Unexpected waveform shape or non-finite values.")

    time_seconds = np.arange(2500, dtype=np.float32) / 250.0
    fig = plt.figure(figsize=(5.12, 3.84), dpi=100, facecolor="white")

    try:
        ax = fig.add_axes([0, 0, 1, 1])
        for boundary in range(1, 12):
            ax.axhline(
                boundary, color="#dddddd", linewidth=0.35, zorder=0
            )

        for lead_index in range(12):
            q1, q99 = np.percentile(ecg[:, lead_index], [1, 99])
            padding = 0.10 * (q99 - q1)
            lower, upper = q1 - padding, q99 + padding
            if upper <= lower:
                raise ValueError(
                    f"Invalid range for lead {LEAD_NAMES[lead_index]}."
                )

            scaled = np.clip(
                2.0 * (ecg[:, lead_index] - lower) / (upper - lower) - 1.0,
                -1.0,
                1.0,
            )
            y = lead_index + 0.5 - 0.42 * scaled
            ax.plot(
                time_seconds,
                y,
                color=LEAD_COLORS[lead_index],
                linewidth=0.75,
                solid_capstyle="round",
                zorder=2,
            )

        ax.set_xlim(0, 10)
        ax.set_ylim(12, 0)
        ax.set_axis_off()
        fig.canvas.draw()
        rgb = np.asarray(fig.canvas.buffer_rgba())[..., :3].copy()
    finally:
        plt.close(fig)

    if rgb.shape != (384, 512, 3) or rgb.dtype != np.uint8:
        raise RuntimeError(f"Unexpected rendered image: {rgb.shape}, {rgb.dtype}")
    return Image.fromarray(rgb)


def luminance_rgb(color):
    """Convert one color render to three equal channels / 轉為三個相同的亮度通道。"""
    return color.convert("L").convert("RGB")
