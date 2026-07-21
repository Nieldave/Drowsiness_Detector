"""CSV logging of fatigue metrics over time."""
import csv
import os
import time
import config


class FatigueLogger:
    def __init__(self, path=config.LOG_PATH):
        self.path = path
        os.makedirs(os.path.dirname(path), exist_ok=True)
        if not os.path.exists(path):
            with open(path, "w", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(["Timestamp", "EAR", "MAR", "Pitch", "Score", "Level"])

    def log(self, ear, mar, pitch, score, level):
        timestamp = time.strftime("%H:%M:%S")
        with open(self.path, "a", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([timestamp, f"{ear:.2f}", f"{mar:.2f}", f"{pitch:.0f}", f"{score:.2f}", level])