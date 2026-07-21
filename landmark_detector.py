"""Wraps MediaPipe's Tasks API (FaceLandmarker) - replaces the legacy
mp.solutions.face_mesh API, which is unreliable/removed in recent
MediaPipe releases on Windows."""
import time
import mediapipe as mp
from mediapipe.tasks import python as mp_python
from mediapipe.tasks.python import vision as mp_vision

# Landmark indices are unchanged from the old FaceMesh topology
LEFT_EYE = [33, 160, 158, 133, 153, 144]
RIGHT_EYE = [362, 385, 387, 263, 373, 380]
MOUTH = [78, 81, 13, 311, 308, 402, 14, 178]
POSE_LANDMARKS = {
    "nose_tip": 1,
    "chin": 152,
    "left_eye_corner": 33,
    "right_eye_corner": 263,
    "left_mouth": 61,
    "right_mouth": 291,
}


class LandmarkDetector:
    def __init__(self, model_path="models/face_landmarker.task", max_faces=1):
        base_options = mp_python.BaseOptions(model_asset_path=model_path)
        options = mp_vision.FaceLandmarkerOptions(
            base_options=base_options,
            running_mode=mp_vision.RunningMode.VIDEO,
            num_faces=max_faces,
        )
        self.landmarker = mp_vision.FaceLandmarker.create_from_options(options)
        self._start_time = time.time()

    def process(self, frame_bgr):
        """Returns list of (x, y) pixel landmarks for the first detected face, or None."""
        h, w = frame_bgr.shape[:2]
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=frame_bgr[:, :, ::-1])
        timestamp_ms = int((time.time() - self._start_time) * 1000)
        result = self.landmarker.detect_for_video(mp_image, timestamp_ms)

        if not result.face_landmarks:
            return None
        face = result.face_landmarks[0]
        return [(int(lm.x * w), int(lm.y * h)) for lm in face]

    def get_eye_points(self, points):
        return [points[i] for i in LEFT_EYE], [points[i] for i in RIGHT_EYE]

    def get_mouth_points(self, points):
        return [points[i] for i in MOUTH]

    def get_pose_points(self, points):
        return {name: points[idx] for name, idx in POSE_LANDMARKS.items()}

    def close(self):
        self.landmarker.close()