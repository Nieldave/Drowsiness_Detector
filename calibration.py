"""Adaptive per-user calibration using mean/std of EAR over a baseline window."""
import time
import numpy as np
import config


class Calibrator:
    def __init__(self, seconds=config.CALIBRATION_SECONDS):
        self.seconds = seconds
        self.samples = []
        self.start_time = None
        self.done = False
        self.threshold = 0.25  # fallback default until calibration completes

    def update(self, ear_value):
        if self.done:
            return
        if self.start_time is None:
            self.start_time = time.time()
        self.samples.append(ear_value)
        if time.time() - self.start_time >= self.seconds and len(self.samples) > 10:
            self._finalize()

    def _finalize(self):
        mean = np.mean(self.samples)
        std = np.std(self.samples)
        self.threshold = mean - 2 * std
        self.done = True

    def is_calibrating(self):
        return not self.done

    def progress(self):
        if self.start_time is None:
            return 0.0
        return min(1.0, (time.time() - self.start_time) / self.seconds)