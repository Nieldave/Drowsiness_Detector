"""Tkinter panel for live-tuning thresholds. Runs in its own thread so it
doesn't block the OpenCV video loop."""
import tkinter as tk
from tkinter import ttk


SLIDERS = [
    ("MAR threshold", "mar_threshold", 0.2, 1.0, 0.01),
    ("Microsleep secs", "microsleep_seconds", 0.2, 2.0, 0.05),
    ("Yawn secs", "yawn_seconds", 0.5, 3.0, 0.1),
    ("Head drop deg", "head_drop_degrees", 5, 45, 1),
    ("Level 1 score", "level1", 0.1, 0.9, 0.01),
    ("Level 2 score", "level2", 0.1, 0.95, 0.01),
    ("Level 3 score", "level3", 0.2, 1.0, 0.01),
    ("Weight: eye", "weight_eye", 0.0, 1.0, 0.01),
    ("Weight: yawn", "weight_yawn", 0.0, 1.0, 0.01),
    ("Weight: head", "weight_head", 0.0, 1.0, 0.01),
]


def launch_settings_panel(live_cfg):
    root = tk.Tk()
    root.title("Fatigue Detector - Live Tuning")
    root.geometry("340x520")

    for label, attr, lo, hi, step in SLIDERS:
        frame = ttk.Frame(root, padding=5)
        frame.pack(fill="x")
        ttk.Label(frame, text=label, width=16).pack(side="left")

        var = tk.DoubleVar(value=live_cfg.get(attr))

        def on_change(value, attr=attr, var=var):
            live_cfg.set(attr, float(value))

        scale = ttk.Scale(frame, from_=lo, to=hi, variable=var,
                           command=on_change, orient="horizontal")
        scale.pack(side="left", fill="x", expand=True)

    root.mainloop()