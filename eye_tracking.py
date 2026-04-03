import mediapipe as mp
import cv2

mp_face_mesh = mp.solutions.face_mesh
face_mesh = mp_face_mesh.FaceMesh()

def detect_eye_movement(frame):
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = face_mesh.process(rgb)

    if not results.multi_face_landmarks:
        return "no_face"

    landmarks = results.multi_face_landmarks[0]

    # Simple logic: check eye landmarks
    left_eye_x = landmarks.landmark[33].x
    right_eye_x = landmarks.landmark[263].x

    if abs(left_eye_x - right_eye_x) < 0.01:
        return "looking_away"
    else:
        return "focused"