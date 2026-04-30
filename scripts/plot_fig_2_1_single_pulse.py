# Plot the time-domain characteristics of a single detector pulse.

from pathlib import Path
import sys

import numpy as np
import matplotlib.pyplot as plt

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))
from src.pulse_model import pulse_shape


def main():
    plt.rcParams["font.family"] = "Times New Roman"
    plt.rcParams["font.size"] = 12

    t_us = np.linspace(0, 10, 2000)
    t = t_us * 1e-6

    t0_us = 1.5
    t0 = t0_us * 1e-6

    amplitude = 1.0
    tau_p = 0.6e-6

    y = pulse_shape(t, t0=t0, a0=amplitude, tau_p=tau_p)

    peak_idx = np.argmax(y)
    t_peak_us = t_us[peak_idx]
    y_peak = y[peak_idx]

    level = 0.10 * y_peak
    indices = np.where(y >= level)[0]
    t_left = t_us[indices[0]]
    t_right = t_us[indices[-1]]

    fig, ax = plt.subplots(figsize=(10, 5.8))

    ax.axhline(0, linestyle="--", linewidth=1.2)
    ax.text(8.55, 0.03, "Baseline", ha="left", va="bottom")

    ax.plot(t_us, y, linewidth=2.5)

    ax.plot(t_peak_us, y_peak, "o", markersize=6)
    ax.annotate(
        "Peak value",
        xy=(t_peak_us, y_peak),
        xytext=(t_peak_us + 0.8, y_peak + 0.18),
        arrowprops=dict(arrowstyle="->", lw=1.2),
        ha="left",
    )

    t_rise_us = t0_us + 0.35
    y_rise = np.interp(t_rise_us, t_us, y)
    ax.annotate(
        "Rising edge",
        xy=(t_rise_us, y_rise),
        xytext=(0.8, 0.45),
        arrowprops=dict(arrowstyle="->", lw=1.2),
        ha="left",
    )

    t_decay_us = t_peak_us + 1.8
    y_decay = np.interp(t_decay_us, t_us, y)
    ax.annotate(
        "Decay tail",
        xy=(t_decay_us, y_decay),
        xytext=(7.2, 0.45),
        arrowprops=dict(arrowstyle="->", lw=1.2),
        ha="left",
    )

    ax.annotate(
        "",
        xy=(t_left, level),
        xytext=(t_right, level),
        arrowprops=dict(arrowstyle="<->", lw=1.4),
    )
    ax.text(
        (t_left + t_right) / 2,
        level + 0.05,
        "Pulse width",
        ha="center",
        va="bottom",
    )

    t_asym_us = t_peak_us + 0.9
    y_asym = np.interp(t_asym_us, t_us, y)
    ax.annotate(
        "Possible asymmetry",
        xy=(t_asym_us, y_asym),
        xytext=(6.3, 0.95),
        arrowprops=dict(arrowstyle="->", lw=1.2),
        ha="left",
    )

    ax.vlines(t_peak_us, 0, y_peak, linestyles=":", linewidth=1.0)

    ax.set_xlabel("Time (μs)")
    ax.set_ylabel("Amplitude")
    ax.set_xlim(0, 10)
    ax.set_ylim(-0.08, y_peak + 0.35)

    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.tick_params(direction="in")

    output_path = PROJECT_ROOT / "figures" / "fig_2_1_single_detector_pulse"
    output_path.parent.mkdir(parents=True, exist_ok=True)

    plt.tight_layout()
    plt.savefig(output_path, dpi=600, bbox_inches="tight")
    plt.show()


if __name__ == "__main__":
    main()