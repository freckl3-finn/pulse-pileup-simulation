# Plot zoomed-in waveforms under different pulse time constants.

from pathlib import Path
import sys

import numpy as np
import matplotlib.pyplot as plt

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))
from src.continuous_waveform_simulator import generate_continuous_waveform


def find_densest_window(event_times_us, window_width_us=2.0):
    if len(event_times_us) == 0:
        return 0.0, window_width_us

    best_count = 0
    best_start = event_times_us[0]

    left = 0
    for right in range(len(event_times_us)):
        while event_times_us[right] - event_times_us[left] > window_width_us:
            left += 1

        count = right - left + 1
        if count > best_count:
            best_count = count
            best_start = event_times_us[left]

    return best_start, best_start + window_width_us


def main():
    n_true = 2.5e5
    fs = 100e6
    T_total = 100e-6

    tau_list = [0.15e-6, 0.23e-6, 0.50e-6]
    tau_labels = [
        r"$\tau_p = 0.15\ \mu s$",
        r"$\tau_p = 0.23\ \mu s$",
        r"$\tau_p = 0.50\ \mu s$"
    ]

    random_seed = 67
    zoom_width_us = 2.0

    show_event_lines = True
    show_event_markers = True

    np.random.seed(random_seed)
    _, _, event_times_ref = generate_continuous_waveform(
        n_true=n_true,
        tau_p=tau_list[0],
        fs=fs,
        T_total=T_total
    )

    event_times_ref_us = event_times_ref * 1e6
    plot_start_us, plot_end_us = find_densest_window(event_times_ref_us, zoom_width_us)

    results = []

    for tau_p, label in zip(tau_list, tau_labels):
        np.random.seed(random_seed)

        t, y, event_times = generate_continuous_waveform(
            n_true=n_true,
            tau_p=tau_p,
            fs=fs,
            T_total=T_total
        )

        results.append((label, t, y, event_times))

    y_max_list = []

    for _, t, y, _ in results:
        t_us = t * 1e6
        mask = (t_us >= plot_start_us) & (t_us <= plot_end_us)
        if np.any(mask):
            y_max_list.append(np.max(y[mask]))

    global_y_max = max(y_max_list) if y_max_list else 1.0

    plt.rcParams["font.family"] = "Times New Roman"
    plt.rcParams["axes.unicode_minus"] = False

    fig, axes = plt.subplots(3, 1, figsize=(8.0, 7.2), sharex=True, sharey=True)

    for ax, (label, t, y, event_times) in zip(axes, results):
        t_us = t * 1e6
        y_us = y
        event_times_us = event_times * 1e6

        mask = (t_us >= plot_start_us) & (t_us <= plot_end_us)
        ax.plot(t_us[mask], y_us[mask], color="black", linewidth=1.3)

        visible_events = event_times_us[
            (event_times_us >= plot_start_us) & (event_times_us <= plot_end_us)
        ]

        if show_event_lines:
            for x in visible_events:
                ax.axvline(x=x, color="gray", linestyle="--", linewidth=0.8, alpha=0.8)

        if show_event_markers:
            ax.plot(visible_events, np.zeros_like(visible_events), "r^", markersize=5)

        ax.text(0.02, 0.84, label, transform=ax.transAxes, fontsize=12)

        ax.set_ylabel("Amplitude", fontsize=12)
        ax.set_xlim(plot_start_us, plot_end_us)
        ax.set_ylim(0, global_y_max * 1.15)

        ax.grid(True, linestyle="--", linewidth=0.6, alpha=0.35)
        ax.tick_params(axis="both", labelsize=11)

    axes[-1].set_xlabel("Time / μs", fontsize=13)

    if show_event_markers:
        axes[0].legend(["Waveform", "Events"], fontsize=10, loc="upper right")

    output_path = PROJECT_ROOT / "figures" / "fig_4_8_local_zoom_compare_tau"
    output_path.parent.mkdir(parents=True, exist_ok=True)

    plt.tight_layout()
    plt.savefig(output_path, dpi=600, bbox_inches="tight")
    plt.show()


if __name__ == "__main__":
    main()