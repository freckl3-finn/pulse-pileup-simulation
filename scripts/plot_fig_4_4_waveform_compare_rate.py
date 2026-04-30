# Plot continuous waveforms under different count rates.

from pathlib import Path
import sys

import numpy as np
import matplotlib.pyplot as plt

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))
from src.continuous_waveform_simulator import generate_continuous_waveform


def main():
    fs = 100e6
    tau_p = 0.23e-6
    T_total = 100e-6

    count_rates = [1.0e5, 2.5e5, 5.0e5]

    plot_start_us = 0
    plot_end_us = 40
    show_event_markers = True

    base_seed = 67

    results = []

    for i, n_true in enumerate(count_rates):
        np.random.seed(base_seed + i)

        t, y, event_times = generate_continuous_waveform(
            n_true=n_true,
            tau_p=tau_p,
            fs=fs,
            T_total=T_total
        )

        results.append((n_true, t, y, event_times))

    y_max_list = []

    for n_true, t, y, _ in results:
        t_us = t * 1e6
        mask = (t_us >= plot_start_us) & (t_us <= plot_end_us)
        y_max_list.append(np.max(y[mask]))

    global_y_max = max(y_max_list) if max(y_max_list) > 0 else 1.0

    plt.rcParams["font.family"] = "Times New Roman"
    plt.rcParams["axes.unicode_minus"] = False

    fig, axes = plt.subplots(3, 1, figsize=(8.0, 7.2), sharex=True, sharey=True)

    for ax, (n_true, t, y, event_times) in zip(axes, results):
        t_us = t * 1e6
        event_times_us = event_times * 1e6

        ax.plot(t_us, y, color="black", linewidth=1.0)

        if show_event_markers:
            mask = (event_times_us >= plot_start_us) & (event_times_us <= plot_end_us)
            visible_events = event_times_us[mask]
            ax.plot(visible_events, np.zeros_like(visible_events), "r^", markersize=4)

        ax.text(0.02, 0.86,
                rf"$n_{{true}}={n_true:.1e}\ \mathrm{{s}}^{{-1}}$",
                transform=ax.transAxes,
                fontsize=12)

        ax.set_ylabel("Amplitude", fontsize=12)
        ax.set_xlim(plot_start_us, plot_end_us)
        ax.set_ylim(0, global_y_max * 1.15)

        ax.grid(True, linestyle="--", linewidth=0.6, alpha=0.35)
        ax.tick_params(axis="both", labelsize=11)

    axes[-1].set_xlabel("Time / μs", fontsize=13)

    if show_event_markers:
        axes[0].legend(["Waveform", "Events"], fontsize=10, loc="upper right")

    output_path = PROJECT_ROOT / "figures" / "fig_4_4_waveform_compare_rate"
    output_path.parent.mkdir(parents=True, exist_ok=True)

    plt.tight_layout()
    plt.savefig(output_path, dpi=600, bbox_inches="tight")
    plt.show()


if __name__ == "__main__":
    main()