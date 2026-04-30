# Pulse Pile-up Simulation for Radiation Detector Signals

This repository contains the Python source code used for the thesis project:

**Analysis and Correction of Pulse Pile-Up Effects in Radiation Detectors Using Digital Signal Processing**

The project simulates pulse pile-up effects in radiation detector output signals. It models random radiation event arrivals, generates single detector pulse waveforms, superimposes multiple pulses on a continuous time axis, and provides scripts for reproducing the figures used in the thesis.

## Project Structure

```text
pulse-pileup-simulation/
│
├── README.md
├── requirements.txt
├── .gitignore
│
├── src/
│   ├── pulse_model.py
│   ├── continuous_waveform_simulator.py
│   └── pulse_pileup_gui.py
│
├── scripts/
│   ├── plot_fig_2_1_single_pulse.py
│   ├── plot_fig_2_3_inter_arrival_distribution.py
│   ├── plot_fig_2_4_pileup_cases.py
│   ├── plot_fig_4_1_single_pulse.py
│   ├── plot_fig_4_4_waveform_compare_rate.py
│   ├── plot_fig_4_5_pileup_ratio_vs_rate.py
│   ├── plot_fig_4_6_single_pulse_compare_tau.py
│   ├── plot_fig_4_7_waveform_compare_tau.py
│   └── plot_fig_4_8_local_zoom_compare_tau.py
│
└── figures/
    ├── fig_2_1_single_detector_pulse.png
    ├── fig_2_3_inter_arrival_time_distribution.png
    ├── fig_2_4_typical_pileup_cases.png
    ├── fig_4_1_single_pulse.png
    ├── fig_4_4_waveform_compare_rate.png
    ├── fig_4_5_pileup_ratio_vs_rate.png
    ├── fig_4_6_single_pulse_compare_tau.png
    ├── fig_4_7_waveform_compare_tau.png
    └── fig_4_8_local_zoom_compare_tau.png
```

## Main Modules

- `src/pulse_model.py`  
  Defines the single-pulse waveform model and random pulse amplitude generation.

- `src/continuous_waveform_simulator.py`  
  Generates random event arrival times and produces continuous-time pulse pile-up waveforms.

- `src/pulse_pileup_gui.py`  
  Provides a graphical interface for adjusting simulation parameters and visualizing pulse pile-up waveforms.

- `scripts/`  
  Contains plotting scripts for reproducing the figures used in the thesis.

- `figures/`  
  Stores the generated figure files.

## Installation

It is recommended to use a virtual environment.

```bash
python -m venv .venv
```

Activate the virtual environment:

On macOS or Linux:

```bash
source .venv/bin/activate
```

On Windows:

```bash
.venv\Scripts\activate
```

Install the required Python packages:

```bash
pip install -r requirements.txt
```

## Usage

### Run the GUI Program

From the project root directory, run:

```bash
python -m src.pulse_pileup_gui
```

The GUI allows the user to modify the following simulation parameters:

- Count rate
- Pulse time constant
- Sampling rate
- Total simulation time
- Random seed

The program then displays the simulated continuous-time pulse pile-up waveform and marks the generated event positions when the number of events is not too large.

### Generate Thesis Figures

Run the plotting scripts from the project root directory.

For example:

```bash
python scripts/plot_fig_2_1_single_pulse.py
python scripts/plot_fig_2_3_inter_arrival_distribution.py
python scripts/plot_fig_2_4_pileup_cases.py
```

To generate the Chapter 4 simulation figures:

```bash
python scripts/plot_fig_4_1_single_pulse.py
python scripts/plot_fig_4_4_waveform_compare_rate.py
python scripts/plot_fig_4_5_pileup_ratio_vs_rate.py
python scripts/plot_fig_4_6_single_pulse_compare_tau.py
python scripts/plot_fig_4_7_waveform_compare_tau.py
python scripts/plot_fig_4_8_local_zoom_compare_tau.py
```

Generated figures are saved in the `figures/` directory.

## Simulation Method

The simulation follows three main steps:

1. Generate random radiation event arrival times based on an exponential inter-arrival-time distribution.
2. Generate a detector pulse waveform for each event using the pulse model.
3. Superimpose all pulses on a global continuous time axis to obtain the final pulse pile-up waveform.

This structure allows the influence of count rate and pulse time constant on pile-up behavior to be observed through numerical simulation.

## Requirements

The main external dependencies are:

- NumPy
- Matplotlib

The GUI uses `tkinter`, which is included with most standard Python installations. On some Linux systems, `tkinter` may need to be installed separately through the system package manager.

## Notes

- Run all commands from the project root directory.
- The code is intended for academic simulation and thesis result reproduction.
- The figure scripts are designed to reproduce the figures used in the thesis and save the outputs into the `figures/` folder.

## Author

Wang Zile

## License

This project is provided for academic and educational use.
