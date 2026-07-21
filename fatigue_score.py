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

    def update(self, ear, mar, pitch, threshold):
        # --- Eye closure / microsleep, with blink filtering ---
        raw_closed = ear < threshold
        microsleep = self._duration_flag(raw_closed, "eye_closed_since", config.MICROSLEEP_SECONDS)

        if raw_closed and not self._was_closed:
            pass  # closure just started, timing handled above
        if (not raw_closed) and self._was_closed:
            # eye just reopened -- decide if it was a blink (short) rather than microsleep
            pass
        self._was_closed = raw_closed

        eye_closure_score = 1.0 if microsleep else 0.0

        # --- Yawning ---
        raw_yawn = mar > config.MAR_THRESHOLD
        real_yawn = self._duration_flag(raw_yawn, "yawn_since", config.YAWN_SECONDS)
        if real_yawn and not self._was_yawning:
            self.yawn_count += 1
        self._was_yawning = real_yawn
        yawn_score = 1.0 if real_yawn else 0.0

        # --- Head pose ---
        head_dropped = abs(pitch) > config.HEAD_DROP_DEGREES
        head_sustained = self._duration_flag(head_dropped, "head_drop_since", config.HEAD_DROP_SECONDS)
        head_score = 1.0 if head_sustained else 0.0

        fatigue = (
            config.WEIGHT_EYE_CLOSURE * eye_closure_score
            + config.WEIGHT_YAWN * yawn_score
            + config.WEIGHT_HEAD_POSE * head_score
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