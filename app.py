import cv2
import json
import datetime
from face_analysis import analyze_face
from environment_detection import detect_environment
from decision_engine import generate_score
from eye_tracking import detect_eye_movement

cap = cv2.VideoCapture(0)

print("Starting MindMirror... Press 'q' to quit")

all_scores = []
all_alerts = []

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # 🔍 Face Analysis
    emotion, _ = analyze_face(frame)

    # 🌍 Environment Detection
    objects = detect_environment(frame)

    # 👁️ Eye Tracking
    eye_state = detect_eye_movement(frame)

    # 🎤 Voice (placeholder for now)
    voice_state = "calm"

    # 🧠 Decision Engine
    score, alerts = generate_score(emotion, voice_state, objects, eye_state)

    all_scores.append(score)
    all_alerts.extend(alerts)

    # 🎨 Score Color Logic (Step 4)
    if score > 70:
        color = (0, 255, 0)      # Green
        status = "SAFE"
    elif score > 40:
        color = (0, 165, 255)    # Orange
        status = "SUSPICIOUS"
    else:
        color = (0, 0, 255)      # Red
        status = "HIGH RISK"

    # 📺 Display Info
    cv2.putText(frame, f"Emotion: {emotion}", (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255,255,255), 2)

    cv2.putText(frame, f"Eye: {eye_state}", (10, 60),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255,255,0), 2)

    cv2.putText(frame, f"Score: {score}", (10, 100),
                cv2.FONT_HERSHEY_SIMPLEX, 1, color, 3)

    cv2.putText(frame, f"Status: {status}", (10, 140),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)

    # 🚨 Alerts
    y = 180
    for alert in alerts:
        cv2.putText(frame, alert, (10, y),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0,0,255), 2)
        y += 25

    cv2.imshow("MindMirror AI", frame)

    # ❌ Quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# 📁 STEP 5: SAVE REPORT
cap.release()
cv2.destroyAllWindows()

avg_score = sum(all_scores) / len(all_scores) if all_scores else 0

import datetime

report = {
    "timestamp": str(datetime.datetime.now()),
    "average_score": avg_score,
    "final_score": all_scores[-1] if all_scores else 0,
    "total_alerts": len(all_alerts),
    "alerts": list(set(all_alerts))
}
with open("report.json", "w") as f:
    json.dump(report, f, indent=4)

print("\n✅ Report Saved as report.json")