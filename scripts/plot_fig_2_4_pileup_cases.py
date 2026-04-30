# Plot typical peak pile-up and tail pile-up cases.

import numpy as np
import matplotlib.pyplot as plt

from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))
from src.pulse_model import pulse_shape


def main():
    plt.rcParams["font.family"] = "Times New Roman"
    plt.rcParams["font.size"] = 12

    t_us = np.linspace(0, 3.2, 2000)
    t = t_us * 1e-6

    tau_p = 0.20e-6

    t1_peak_us = 0.45
    t2_peak_us = 0.58

    pulse1_peak = pulse_shape(t, t1_peak_us * 1e-6, 1.0, tau_p)
    pulse2_peak = pulse_shape(t, t2_peak_us * 1e-6, 0.95, tau_p)
    sum_peak = pulse1_peak + pulse2_peak

    t1_tail_us = 0.45
    t2_tail_us = 1.05

    pulse1_tail = pulse_shape(t, t1_tail_us * 1e-6, 1.0, tau_p)
    pulse2_tail = pulse_shape(t, t2_tail_us * 1e-6, 0.95, tau_p)
    sum_tail = pulse1_tail + pulse2_tail

    fig, axes = plt.subplots(1, 2, figsize=(12, 4.8), sharey=True)

    ax = axes[0]
    ax.plot(t_us, pulse1_peak, "--", linewidth=2.0, label="Pulse 1")
    ax.plot(t_us, pulse2_peak, "--", linewidth=2.0, label="Pulse 2")
    ax.plot(t_us, sum_peak, linewidth=2.5, label="Summed waveform")

    ax.axhline(0, color="black", linewidth=1.0)

    y_arrow_peak = 0.16
    ax.annotate(
        "",
        xy=(t1_peak_us, y_arrow_peak),
        xytext=(t2_peak_us, y_arrow_peak),
        arrowprops=dict(arrowstyle="<->", lw=1.2),
    )
    ax.text(
        (t1_peak_us + t2_peak_us) / 2,
        y_arrow_peak + 0.03,
        "Short arrival interval",
        ha="center",
        va="bottom",
        fontsize=11,
    )

    ax.vlines([t1_peak_us, t2_peak_us], 0, 0.08, linestyles=":", linewidth=1.0)
    ax.text(t1_peak_us, -0.06, r"$t_1$", ha="center", va="top")
    ax.text(t2_peak_us, -0.06, r"$t_2$", ha="center", va="top")

    ax.text(
        0.03,
        0.93,
        "(a) Peak pile-up",
        transform=ax.transAxes,
        ha="left",
        va="top",
        fontsize=12,
    )

    ax.set_xlabel("Time (μs)")
    ax.set_ylabel("Amplitude")
    ax.set_xlim(0, 3.2)
    ax.legend(frameon=False, loc="upper right")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.tick_params(direction="in")

    ax = axes[1]
    ax.plot(t_us, pulse1_tail, "--", linewidth=2.0, label="Pulse 1")
    ax.plot(t_us, pulse2_tail, "--", linewidth=2.0, label="Pulse 2")
    ax.plot(t_us, sum_tail, linewidth=2.5, label="Summed waveform")

    ax.axhline(0, color="black", linewidth=1.0)

    y_arrow_tail = 0.16
    ax.annotate(
        "",
        xy=(t1_tail_us, y_arrow_tail),
        xytext=(t2_tail_us, y_arrow_tail),
        arrowprops=dict(arrowstyle="<->", lw=1.2),
    )
    ax.text(
        (t1_tail_us + t2_tail_us) / 2,
        y_arrow_tail + 0.03,
        "Interval shorter than pulse width",
        ha="center",
        va="bottom",
        fontsize=11,
    )

    ax.vlines([t1_tail_us, t2_tail_us], 0, 0.08, linestyles=":", linewidth=1.0)
    ax.text(t1_tail_us, -0.06, r"$t_1$", ha="center", va="top")
    ax.text(t2_tail_us, -0.06, r"$t_2$", ha="center", va="top")

    ax.text(
        0.03,
        0.93,
        "(b) Tail pile-up",
        transform=ax.transAxes,
        ha="left",
        va="top",
        fontsize=12,
    )

    ax.set_xlabel("Time (μs)")
    ax.set_xlim(0, 3.2)
    ax.legend(frameon=False, loc="upper right")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.tick_params(direction="in")

    y_max = max(np.max(sum_peak), np.max(sum_tail))
    axes[0].set_ylim(-0.12, y_max + 0.2)

    output_path = PROJECT_ROOT / "figures" / "fig_2_4_typical_pileup_cases"
    output_path.parent.mkdir(parents=True, exist_ok=True)

    plt.tight_layout()
    plt.savefig(output_path, dpi=600, bbox_inches="tight")
    plt.show()


if __name__ == "__main__":
    main()