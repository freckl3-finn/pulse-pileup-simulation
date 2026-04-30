# Plot a single pulse waveform for figure generation.

from pathlib import Path
import sys

import numpy as np
import matplotlib.pyplot as plt

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))
from src.pulse_model import pulse_shape


def main():
    fs = 100e6
    tau_p = 0.23e-6
    T_total = 3e-6
    t0 = 0.2e-6
    a0 = 5.0

    dt = 1 / fs
    t = np.arange(0, T_total, dt)

    y = pulse_shape(t, t0, a0, tau_p)

    t_us = t * 1e6
    t0_us = t0 * 1e6

    peak_idx = np.argmax(y)
    peak_time = t_us[peak_idx]
    peak_amp = y[peak_idx]

    plt.rcParams["font.family"] = "Times New Roman"
    plt.rcParams["axes.unicode_minus"] = False

    fig, ax = plt.subplots(figsize=(7.2, 4.8))

    ax.plot(t_us, y, linewidth=2.0, color="black")

    ax.plot(peak_time, peak_amp, "o", markersize=5, color="black")

    ax.annotate("Peak",
                xy=(peak_time, peak_amp),
                xytext=(peak_time + 0.25, peak_amp * 0.92),
                arrowprops=dict(arrowstyle="->", linewidth=1.0),
                fontsize=12)

    ax.annotate("Rising edge",
                xy=(t0_us + 0.08, peak_amp * 0.45),
                xytext=(t0_us + 0.35, peak_amp * 0.35),
                arrowprops=dict(arrowstyle="->", linewidth=1.0),
                fontsize=12)

    ax.annotate("Decay tail",
                xy=(peak_time + 0.75,
                    y[min(peak_idx + int(0.75e-6 * fs), len(y) - 1)]),
                xytext=(peak_time + 1.05, peak_amp * 0.35),
                arrowprops=dict(arrowstyle="->", linewidth=1.0),
                fontsize=12)

    ax.axvline(x=t0_us, linestyle="--", linewidth=1.0, color="gray", alpha=0.8)

    ax.text(t0_us + 0.03, peak_amp * 0.08, r"$t_0$", fontsize=12)

    ax.set_xlabel("Time / μs", fontsize=13)
    ax.set_ylabel("Amplitude", fontsize=13)

    ax.set_xlim(0, T_total * 1e6)
    ax.set_ylim(0, peak_amp * 1.15)

    ax.grid(True, linestyle="--", linewidth=0.6, alpha=0.35)
    ax.tick_params(axis="both", labelsize=12)

    output_path = PROJECT_ROOT / "figures" / "fig_4_1_single_pulse"
    output_path.parent.mkdir(parents=True, exist_ok=True)

    plt.tight_layout()
    plt.savefig(output_path, dpi=600, bbox_inches="tight")
    plt.show()


if __name__ == "__main__":
    main()