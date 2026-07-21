"""Wraps MediaPipe FaceMesh and exposes just the landmark indices we need."""
import mediapipe as mp
import numpy as np

# MediaPipe FaceMesh landmark indices
LEFT_EYE = [33, 160, 158, 133, 153, 144]
RIGHT_EYE = [362, 385, 387, 263, 373, 380]
MOUTH = [78, 81, 13, 311, 308, 402, 14, 178]   # outer+inner points for MAR
# 3D model reference points for head pose (nose tip, chin, eye corners, mouth corners)
POSE_LANDMARKS = {
    "nose_tip": 1,
    "chin": 152,
    "left_eye_corner": 33,
    "right_eye_corner": 263,
    "left_mouth": 61,
    "right_mouth": 291,
}


class LandmarkDetector:
    def __init__(self, max_faces=1, refine_landmarks=True,
                 min_detection_confidence=0.5, min_tracking_confidence=0.5):
        self.mp_face_mesh = mp.solutions.face_mesh
        self.face_mesh = self.mp_face_mesh.FaceMesh(
            max_num_faces=max_faces,
            refine_landmarks=refine_landmarks,
            min_detection_confidence=min_detection_confidence,
            min_tracking_confidence=min_tracking_confidence,
        )
        self.last_result = None

    def process(self, frame_bgr):
        """Returns list of (x, y) pixel landmarks for the first detected face, or None."""
        h, w = frame_bgr.shape[:2]
        rgb = frame_bgr[:, :, ::-1]
        results = self.face_mesh.process(rgb)
        self.last_result = results
        if not results.multi_face_landmarks:
            return None
        face_landmarks = results.multi_face_landmarks[0]
        points = [(int(lm.x * w), int(lm.y * h)) for lm in face_landmarks.landmark]
        return points

    def get_eye_points(self, points):
        left_eye = [points[i] for i in LEFT_EYE]
        right_eye = [points[i] for i in RIGHT_EYE]
        return left_eye, right_eye

    def get_mouth_points(self, points):
        return [points[i] for i in MOUTH]

    def get_pose_points(self, points):
        return {name: points[idx] for name, idx in POSE_LANDMARKS.items()}

    def close(self):
        self.face_mesh.close()