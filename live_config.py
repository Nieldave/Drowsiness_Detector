"""Thread-safe container for values tunable at runtime from the settings panel."""
import threading
import config


class LiveConfig:
    def __init__(self):
        self._lock = threading.Lock()
        self.mar_threshold = config.MAR_THRESHOLD
        self.microsleep_seconds = config.MICROSLEEP_SECONDS
        self.yawn_seconds = config.YAWN_SECONDS
        self.head_drop_degrees = config.HEAD_DROP_DEGREES
        self.level1 = config.LEVEL1_SCORE
        self.level2 = config.LEVEL2_SCORE
        self.level3 = config.LEVEL3_SCORE
        self.weight_eye = config.WEIGHT_EYE_CLOSURE
        self.weight_yawn = config.WEIGHT_YAWN
        self.weight_head = config.WEIGHT_HEAD_POSE

    def set(self, name, value):
        with self._lock:
            setattr(self, name, value)

    def get(self, name):
        with self._lock:
            return getattr(self, name)