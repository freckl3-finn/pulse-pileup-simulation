# Generate single pulse waveform and random amplitude samples.

import numpy as np


def pulse_shape(t, t0, a0, tau_p):
    y = np.zeros_like(t)

    mask = t >= t0
    tt = t[mask] - t0

    y[mask] = 4 * a0 * (1 - np.exp(-tt / tau_p)) * np.exp(-tt / tau_p)

    return y


def sample_amplitude():
    return max(0.1, np.random.normal(5.0, 0.1))