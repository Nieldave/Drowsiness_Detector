"""Head pose (pitch/yaw/roll) estimation via solvePnP against a generic 3D face model."""
import numpy as np
import cv2

# Generic 3D model points (mm), matching landmark_detector.POSE_LANDMARKS order
MODEL_POINTS = np.array([
    (0.0, 0.0, 0.0),        # nose tip
    (0.0, -330.0, -65.0),   # chin
    (-225.0, 170.0, -135.0),  # left eye corner
    (225.0, 170.0, -135.0),   # right eye corner
    (-150.0, -150.0, -125.0), # left mouth corner
    (150.0, -150.0, -125.0),  # right mouth corner
], dtype=np.float64)


def estimate_pose(pose_points, frame_shape):
    h, w = frame_shape[:2]
    image_points = np.array([
        pose_points["nose_tip"],
        pose_points["chin"],
        pose_points["left_eye_corner"],
        pose_points["right_eye_corner"],
        pose_points["left_mouth"],
        pose_points["right_mouth"],
    ], dtype=np.float64)

    focal_length = w
    center = (w / 2, h / 2)
    camera_matrix = np.array([
        [focal_length, 0, center[0]],
        [0, focal_length, center[1]],
        [0, 0, 1],
    ], dtype=np.float64)
    dist_coeffs = np.zeros((4, 1))

    success, rotation_vector, _ = cv2.solvePnP(
        MODEL_POINTS, image_points, camera_matrix, dist_coeffs,
        flags=cv2.SOLVEPNP_ITERATIVE,
    )
    if not success:
        return 0.0, 0.0, 0.0

    rotation_matrix, _ = cv2.Rodrigues(rotation_vector)
    proj_matrix = np.hstack((rotation_matrix, np.zeros((3, 1))))
    euler_angles = cv2.decomposeProjectionMatrix(proj_matrix)[6]
    pitch, yaw, roll = [float(a) for a in euler_angles]
    return pitch, yaw, roll