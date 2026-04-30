# Generate continuous pulse pile-up waveforms and random event arrival times.

import numpy as np
from .pulse_model import pulse_shape, sample_amplitude


def generate_event_times(n_true, T_total, seed=None):
    if seed is not None:
        np.random.seed(seed)

    event_times = []
    t_event = 0.0

    while True:
        dt_event = np.random.exponential(1 / n_true)
        t_event += dt_event

        if t_event >= T_total:
            break

        event_times.append(t_event)

    return np.array(event_times)


def generate_continuous_waveform(n_true, tau_p, fs, T_total, seed=None):
    if seed is not None:
        np.random.seed(seed)

    dt = 1 / fs
    t = np.arange(0, T_total, dt)
    y = np.zeros_like(t)

    event_times = generate_event_times(n_true, T_total)

    for t0 in event_times:
        a0 = sample_amplitude()
        y += pulse_shape(t, t0, a0, tau_p)

    return t, y, event_times