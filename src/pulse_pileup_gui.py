# GUI application for pulse pile-up simulation and waveform visualization.

import tkinter as tk
from tkinter import ttk, messagebox

from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk
from matplotlib.figure import Figure

import numpy as np
from .continuous_waveform_simulator import generate_continuous_waveform


class PileUpApp:

    def __init__(self, root):
        self.root = root
        self.root.title("Pulse Pile-up Simulation")
        self.root.geometry("1920x1080")

        self.side_panel = ttk.Frame(root, padding=10)
        self.side_panel.pack(side=tk.LEFT, fill=tk.Y)

        ttk.Label(
            self.side_panel,
            text="Parameter Settings",
            font=("Times New Roman", 16, "bold")
        ).pack(pady=(0, 10))

        self.entries = {}

        self.create_input("Count Rate (Hz)", "2.5e5")
        self.create_input("Pulse Tau (us)", "0.23")
        self.create_input("Sampling Rate (MHz)", "100")
        self.create_input("Total Time (us)", "100")
        self.create_input("Random Seed", "")

        ttk.Button(
            self.side_panel,
            text="Run Simulation",
            command=self.run_simulation
        ).pack(pady=20, fill=tk.X)

        self.plot_panel = ttk.Frame(root)
        self.plot_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        self.fig = Figure(figsize=(10, 6))
        self.ax = self.fig.add_subplot(111)

        self.ax.set_title("Waiting for simulation...")
        self.ax.set_xlabel("Time (us)")
        self.ax.set_ylabel("Amplitude")
        self.ax.grid(True, alpha=0.3)

        self.canvas = FigureCanvasTkAgg(self.fig, master=self.plot_panel)
        self.canvas.draw()
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

        NavigationToolbar2Tk(self.canvas, self.plot_panel)

    def create_input(self, label, default):
        frame = ttk.Frame(self.side_panel)
        frame.pack(fill=tk.X, pady=5)

        ttk.Label(frame, text=label).pack(anchor=tk.W)

        entry = ttk.Entry(frame)
        entry.insert(0, default)
        entry.pack(fill=tk.X)

        self.entries[label] = entry

    def run_simulation(self):
        try:
            n_true = float(self.entries["Count Rate (Hz)"].get())
            tau_p = float(self.entries["Pulse Tau (us)"].get()) * 1e-6
            fs = float(self.entries["Sampling Rate (MHz)"].get()) * 1e6
            T_total = float(self.entries["Total Time (us)"].get()) * 1e-6

            seed = self.entries["Random Seed"].get()
            if seed:
                np.random.seed(int(seed))

            t, y, event_times = generate_continuous_waveform(
                n_true=n_true,
                tau_p=tau_p,
                fs=fs,
                T_total=T_total
            )

            self.ax.clear()
            self.ax.plot(t * 1e6, y, linewidth=0.7)

            if len(event_times) < 500:
                self.ax.plot(event_times * 1e6,
                             np.zeros_like(event_times),
                             "r^", markersize=4)

            self.ax.set_title(f"Rate = {int(n_true)} cps")
            self.ax.set_xlabel("Time (us)")
            self.ax.set_ylabel("Amplitude")
            self.ax.grid(True, alpha=0.3)
            self.ax.set_xlim(0, min(15, T_total * 1e6))

            self.canvas.draw()

        except:
            messagebox.showerror("Error", "Invalid input.")


if __name__ == "__main__":
    root = tk.Tk()

    try:
        root.state("zoomed")
    except:
        pass

    app = PileUpApp(root)
    root.mainloop()