# Plot single pulse waveforms under different time constants.

from pathlib import Path
import sys

import numpy as np
import matplotlib.pyplot as plt

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))
from src.pulse_model import pulse_shape



def main():
    fs = 100e6
    T_total = 4.0e-6
    t0 = 0.2e-6
    a0 = 5.0

    tau_list = [0.15e-6, 0.23e-6, 0.50e-6]
    tau_labels = [
        r"$\tau_p = 0.15\ \mu s$",
        r"$\tau_p = 0.23\ \mu s$",
        r"$\tau_p = 0.50\ \mu s$"
    ]

    dt = 1 / fs
    t = np.arange(0, T_total, dt)
    t_us = t * 1e6

    plt.rcParams["font.family"] = "Times New Roman"
    plt.rcParams["axes.unicode_minus"] = False

    fig, ax = plt.subplots(figsize=(7.2, 4.8))

    for tau_p, label in zip(tau_list, tau_labels):
        y = pulse_shape(t, t0, a0, tau_p)
        ax.plot(t_us, y, linewidth=2.0, label=label)

    ax.set_xlabel("Time / μs", fontsize=13)
    ax.set_ylabel("Amplitude", fontsize=13)

    ax.set_xlim(0, T_total * 1e6)

    ax.grid(True, linestyle="--", linewidth=0.6, alpha=0.35)
    ax.tick_params(axis="both", labelsize=12)

    ax.legend(fontsize=11)

    output_path = PROJECT_ROOT / "figures" / "fig_4_6_single_pulse_compare_tau"
    output_path.parent.mkdir(parents=True, exist_ok=True)

    plt.tight_layout()
    plt.savefig(output_path, dpi=600, bbox_inches="tight")
    plt.show()


if __name__ == "__main__":
    main()