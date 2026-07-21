"""Draws the on-screen heads-up display."""
import cv2


def draw_hud(frame, ear, mar, pitch, blinks_per_min, yawn_count, fatigue_score, status_label):
    overlay_lines = [
        f"EAR        {ear:.2f}",
        f"MAR        {mar:.2f}",
        f"Pitch      {pitch:.0f} deg",
        f"Blink/min  {blinks_per_min:.0f}",
        f"Yawns      {yawn_count}",
        f"Fatigue    {fatigue_score * 100:.0f}%",
        f"Status     {status_label}",
    ]

    x, y0 = 10, 25
    box_color = (30, 30, 30)
    cv2.rectangle(frame, (5, 5), (260, 25 + 22 * len(overlay_lines)), box_color, -1)

    color = (0, 255, 0)
    if status_label in ("WARNING",):
        color = (0, 255, 255)
    elif status_label == "CRITICAL":
        color = (0, 0, 255)

    for i, line in enumerate(overlay_lines):
        y = y0 + i * 22
        cv2.putText(frame, line, (x, y), cv2.FONT_HERSHEY_SIMPLEX, 0.55, color, 1, cv2.LINE_AA)

    return frame