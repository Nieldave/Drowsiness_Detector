"""Entry point: wires camera -> vision processing -> fatigue scoring -> alerts -> HUD."""
import time
import cv2
import threading
from live_config import LiveConfig
from settings_panel import launch_settings_panel
import config
from camera import CameraStream
from landmark_detector import LandmarkDetector
from metrics import eye_aspect_ratio, mouth_aspect_ratio, SlidingWindow
from calibration import Calibrator
from fatigue_score import FatigueScorer
from head_pose import estimate_pose
from alert_manager import AlertManager
from hud import draw_hud
from logger import FatigueLogger


def main():
    cam = CameraStream(0).start()
    detector = LandmarkDetector()
    live_cfg = LiveConfig()
    threading.Thread(target=launch_settings_panel, args=(live_cfg,), daemon=True).start()
    fatigue, microsleep, real_yawn = scorer.update(ear, mar, pitch, calibrator.threshold, live_cfg)
    level = scorer.level_for_score(fatigue, live_cfg)
    window = SlidingWindow()
    calibrator = Calibrator()
    scorer = FatigueScorer()
    alerts = AlertManager()
    logger = FatigueLogger()

    blink_count = 0
    last_log_time = 0
    fps_clock = time.time()

    print("Calibrating... please look at the camera normally.")

    try:
        while True:
            frame = cam.read()
            if frame is None:
                continue

            points = detector.process(frame)
            ear, mar, pitch = 0.3, 0.0, 0.0
            fatigue = 0.0
            status_label = "NO FACE"

            if points:
                left_eye, right_eye = detector.get_eye_points(points)
                mouth = detector.get_mouth_points(points)
                pose_points = detector.get_pose_points(points)

                ear = (eye_aspect_ratio(left_eye) + eye_aspect_ratio(right_eye)) / 2.0
                mar = mouth_aspect_ratio(mouth)
                pitch, yaw, roll = estimate_pose(pose_points, frame.shape)

                if calibrator.is_calibrating():
                    calibrator.update(ear)
                    status_label = f"CALIBRATING {int(calibrator.progress() * 100)}%"
                else:
                    fatigue, microsleep, real_yawn = scorer.update(ear, mar, pitch, calibrator.threshold)
                    window.push(ear, mar, pitch, blink_flag=1 if microsleep else 0)
                    status_label = scorer.label_for_score(fatigue)

                    level = scorer.level_for_score(fatigue)
                    alerts.set_level(level)

                    now = time.time()
                    if now - last_log_time > 1:
                        logger.log(ear, mar, pitch, fatigue, level)
                        last_log_time = now

            blinks_per_min = window.blinks_per_window() * (60 / max(1, config.WINDOW_SIZE / config.FPS))

            frame = draw_hud(frame, ear, mar, pitch, blinks_per_min, scorer.yawn_count, fatigue, status_label)
            cv2.imshow("Drowsiness Detection - Enhanced", frame)

            key = cv2.waitKey(1) & 0xFF
            if key == ord("q"):
                break
    finally:
        cam.stop()
        detector.close()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()