"""Threaded camera capture so vision processing never blocks frame grabbing."""
import threading
import cv2
import config


class CameraStream:
    def __init__(self, source=0):
        self.cap = cv2.VideoCapture(source)
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, config.FRAME_WIDTH)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, config.FRAME_HEIGHT)
        self.frame = None
        self.stopped = False
        self._lock = threading.Lock()
        self._thread = threading.Thread(target=self._update, daemon=True)

    def start(self):
        self._thread.start()
        return self

    def _update(self):
        while not self.stopped:
            ret, frame = self.cap.read()
            if not ret:
                continue
            with self._lock:
                self.frame = frame

    def read(self):
        with self._lock:
            return None if self.frame is None else self.frame.copy()

    def stop(self):
        self.stopped = True
        self._thread.join(timeout=1)
        self.cap.release()