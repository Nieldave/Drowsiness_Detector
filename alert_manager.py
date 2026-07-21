"""Escalating alert system: banner -> beep -> alarm -> TTS emergency message."""
import threading
import time
import pyttsx3


class AlertManager:
    def __init__(self):
        self.current_level = 0
        self._lock = threading.Lock()
        self._tts_engine = None
        self._last_tts_time = 0

    def _get_tts(self):
        if self._tts_engine is None:
            self._tts_engine = pyttsx3.init()
        return self._tts_engine

    def set_level(self, level):
        with self._lock:
            if level == self.current_level:
                return
            self.current_level = level
        if level == 3:
            self._speak_async("Please take a break. You appear fatigued.")
        elif level >= 4:
            self._speak_async("Warning. Please pull over safely. Fatigue detected.")

    def _speak_async(self, message):
        now = time.time()
        if now - self._last_tts_time < 5:
            return  # avoid overlapping/spammy speech
        self._last_tts_time = now

        def _run():
            engine = self._get_tts()
            engine.say(message)
            engine.runAndWait()

        threading.Thread(target=_run, daemon=True).start()

    def level_label(self):
        return {
            0: "OK",
            1: "LEVEL 1 - Yellow banner",
            2: "LEVEL 2 - Short beep",
            3: "LEVEL 3 - Continuous alarm",
            4: "LEVEL 4 - Emergency",
        }.get(self.current_level, "OK")