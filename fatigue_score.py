"""Combines eye closure, yawning and head pose into one weighted fatigue score."""
import time
import config


class FatigueScorer:
    def __init__(self):
        self.eye_closed_since = None
        self.yawn_since = None
        self.head_drop_since = None
        self.blink_count = 0
        self.yawn_count = 0
        self._was_closed = False
        self._was_yawning = False

    def _duration_flag(self, condition, state_attr, min_seconds):
        """Generic helper: returns True only if `condition` has held for >= min_seconds."""
        started_at = getattr(self, state_attr)
        now = time.time()
        if condition:
            if started_at is None:
                setattr(self, state_attr, now)
                started_at = now
            return (now - started_at) >= min_seconds
        else:
            setattr(self, state_attr, None)
            return False

    def update(self, ear, mar, pitch, threshold, live_cfg):
        raw_closed = ear < threshold
        microsleep = self._duration_flag(raw_closed, "eye_closed_since", live_cfg.get("microsleep_seconds"))
        ...
        raw_yawn = mar > live_cfg.get("mar_threshold")
        real_yawn = self._duration_flag(raw_yawn, "yawn_since", live_cfg.get("yawn_seconds"))
        ...
        head_dropped = abs(pitch) > live_cfg.get("head_drop_degrees")
        ...
        fatigue = (
            live_cfg.get("weight_eye") * eye_closure_score
            + live_cfg.get("weight_yawn") * yawn_score
            + live_cfg.get("weight_head") * head_score
        )
        return min(1.0, fatigue), microsleep, real_yawn

    @staticmethod
    def level_for_score(score):
        if score >= config.LEVEL3_SCORE:
            return 3
        elif score >= config.LEVEL2_SCORE:
            return 2
        elif score >= config.LEVEL1_SCORE:
            return 1
        return 0

    @staticmethod
    def label_for_score(score):
        if score > 0.75:
            return "CRITICAL"
        elif score > 0.55:
            return "WARNING"
        elif score > 0.30:
            return "SLIGHT FATIGUE"
        return "AWAKE"