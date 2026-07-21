"""Central configuration for the drowsiness detection system."""

# Camera / performance
FPS = 30
FRAME_WIDTH = 640
FRAME_HEIGHT = 480
REDETECT_EVERY_N_FRAMES = 30   # re-run full face detection if tracking is lost

# Calibration
CALIBRATION_SECONDS = 5

# Sliding window
WINDOW_SIZE = 60               # ~2 seconds at 30 FPS

# Eye closure / microsleep
MICROSLEEP_SECONDS = 0.8       # min duration below threshold to count as real closure
BLINK_MIN_MS = 100
BLINK_MAX_MS = 300

# Yawn
YAWN_SECONDS = 1.3
MAR_THRESHOLD = 0.6

# Head pose
HEAD_DROP_DEGREES = 22
HEAD_DROP_SECONDS = 2.0

# Fatigue score weights
WEIGHT_EYE_CLOSURE = 0.45
WEIGHT_YAWN = 0.30
WEIGHT_HEAD_POSE = 0.25

# Escalation thresholds
LEVEL1_SCORE = 0.35
LEVEL2_SCORE = 0.60
LEVEL3_SCORE = 0.80

# Paths
SHAPE_PREDICTOR_PATH = "models/shape_predictor_68_face_landmarks.dat"  # unused w/ mediapipe, kept for reference
LOG_PATH = "logs/fatigue_log.csv"
ALARM_SOUND = "assets/alarm.wav"
CAUTION_SOUND = "assets/caution.wav"
FACE_LANDMARKER_MODEL_PATH = "models/face_landmarker.task"