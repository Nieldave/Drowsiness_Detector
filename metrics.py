"""EAR / MAR calculations and the rolling sliding window buffer."""
from collections import deque
from utils import euclidean
import config


def eye_aspect_ratio(eye):
    # eye = 6 points, same convention as dlib's 68-point layout
    A = euclidean(eye[1], eye[5])
    B = euclidean(eye[2], eye[4])
    C = euclidean(eye[0], eye[3])
    return (A + B) / (2.0 * C)


def mouth_aspect_ratio(mouth):
    # vertical distances / horizontal distance
    vertical1 = euclidean(mouth[1], mouth[7])
    vertical2 = euclidean(mouth[2], mouth[6])
    horizontal = euclidean(mouth[0], mouth[4])
    return (vertical1 + vertical2) / (2.0 * horizontal)


class SlidingWindow:
    """Stores recent EAR / MAR / pitch / blink samples for smoothing."""

    def __init__(self, size=config.WINDOW_SIZE):
        self.size = size
        self.ear = deque(maxlen=size)
        self.mar = deque(maxlen=size)
        self.pitch = deque(maxlen=size)
        self.blink_flags = deque(maxlen=size)

    def push(self, ear, mar, pitch, blink_flag):
        self.ear.append(ear)
        self.mar.append(mar)
        self.pitch.append(pitch)
        self.blink_flags.append(blink_flag)

    def avg_ear(self):
        return sum(self.ear) / len(self.ear) if self.ear else 0.0

    def avg_mar(self):
        return sum(self.mar) / len(self.mar) if self.mar else 0.0

    def avg_pitch(self):
        return sum(self.pitch) / len(self.pitch) if self.pitch else 0.0

    def blinks_per_window(self):
        return sum(self.blink_flags)