# Plot the exponential distribution of random event inter-arrival times.

from pathlib import Path
import sys

import numpy as np
import matplotlib.pyplot as plt

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))
from src.continuous_waveform_simulator import generate_event_times


def main():
    plt.rcParams["font.family"] = "Times New Roman"
    plt.rcParams["font.size"] = 12

    lambda_rate = 5e5
    num_samples = 5000
    T_total = 2.0 * num_samples / lambda_rate

    event_times = generate_event_times(
        n_true=lambda_rate,
        T_total=T_total,
        seed=42,
    )

    delta_t = np.diff(np.insert(event_times, 0, 0.0))
    delta_t = delta_t[:num_samples]

    delta_t_us = delta_t * 1e6

    x_us = np.linspace(0, np.percentile(delta_t_us, 99.5), 500)
    x_s = x_us * 1e-6

    pdf = lambda_rate * np.exp(-lambda_rate * x_s)
    pdf_us = pdf * 1e-6

    fig, ax = plt.subplots(figsize=(8.5, 5.2))

    ax.hist(
        delta_t_us,
        bins=40,
        density=True,
        alpha=0.7,
        edgecolor="black",
        label="Simulated inter-arrival times",
    )

    ax.plot(
        x_us,
        pdf_us,
        linewidth=2.2,
        label="Theoretical exponential PDF",
    )

    ax.set_xlabel("Inter-arrival time Δt (μs)")
    ax.set_ylabel("Probability density")
    ax.set_title("Distribution of inter-arrival times")

    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.tick_params(direction="in")
    ax.legend(frameon=False)

    output_path = PROJECT_ROOT / "figures" / "fig_2_3_inter_arrival_time_distribution"
    output_path.parent.mkdir(parents=True, exist_ok=True)

    plt.tight_layout()
    plt.savefig(
        output_path,
        dpi=600,
        bbox_inches="tight",
    )
    plt.show()


if __name__ == "__main__":
    main()