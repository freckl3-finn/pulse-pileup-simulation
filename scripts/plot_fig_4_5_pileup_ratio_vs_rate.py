# Plot pile-up probability and simulated ratio versus count rate.

from pathlib import Path
import sys

import numpy as np
import matplotlib.pyplot as plt

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))
from src.continuous_waveform_simulator import generate_continuous_waveform


def calculate_pileup_ratio(event_times, pileup_window):
    if len(event_times) < 2:
        return 0.0

    intervals = np.diff(event_times)
    return np.sum(intervals < pileup_window) / len(intervals)


def main():
    fs = 100e6
    tau_p = 0.23e-6
    T_total = 100e-6

    pileup_window = 1.0e-6
    num_trials = 50
    base_seed = 67

    count_rates = np.array([
        0.5e5, 1.0e5, 2.0e5, 3.0e5,
        5.0e5, 7.5e5, 1.0e6, 1.5e6, 2.0e6
    ])

    theoretical_probs = []
    simulated_ratios = []

    for i, n_true in enumerate(count_rates):
        theoretical_probs.append(1 - np.exp(-n_true * pileup_window))

        ratios = []

        for trial in range(num_trials):
            np.random.seed(base_seed + i * 1000 + trial)

            _, _, event_times = generate_continuous_waveform(
                n_true=n_true,
                tau_p=tau_p,
                fs=fs,
                T_total=T_total
            )

            ratios.append(calculate_pileup_ratio(event_times, pileup_window))

        simulated_ratios.append(np.mean(ratios))

    theoretical_probs = np.array(theoretical_probs)
    simulated_ratios = np.array(simulated_ratios)

    plt.rcParams["font.family"] = "Times New Roman"
    plt.rcParams["axes.unicode_minus"] = False

    fig, ax = plt.subplots(figsize=(7.2, 4.8))

    ax.plot(count_rates, theoretical_probs,
            linewidth=2.0, marker="o", markersize=5,
            label=r"Theoretical $P(\Delta t<T_p)$")

    ax.plot(count_rates, simulated_ratios,
            linewidth=2.0, linestyle="--", marker="s", markersize=5,
            label="Simulated pile-up ratio")

    ax.set_xlabel("Count Rate / cps", fontsize=13)
    ax.set_ylabel("Pile-up Probability / Ratio", fontsize=13)

    ax.set_ylim(0, 1.05)
    ax.grid(True, linestyle="--", linewidth=0.6, alpha=0.35)
    ax.tick_params(axis="both", labelsize=12)

    ax.legend(fontsize=11)



    output_path = PROJECT_ROOT / "figures" / "fig_4_5_pileup_ratio_vs_rate"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    plt.tight_layout()
    plt.savefig(output_path, dpi=600, bbox_inches="tight")
    plt.show()


if __name__ == "__main__":
    main()