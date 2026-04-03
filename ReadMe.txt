# MindMirror AI

MindMirror AI is an **AI-powered online interview proctoring system** designed to detect suspicious behavior during virtual interviews.  
It analyzes a candidate’s **face, eye movement, environment, and voice patterns** in real time to estimate whether the interviewee may be **cheating or behaving suspiciously**.

---

## Project Idea

In online interviews, it is difficult for recruiters or evaluators to ensure that the candidate is answering honestly without external help.

**MindMirror AI** attempts to solve this by monitoring:

- **Eye movement**
- **Face presence / facial behavior**
- **Environment / object detection**
- **Voice stress (basic implementation)**

It then generates a **trust score** and flags suspicious activity.

---

## Features

- **Real-time webcam monitoring**
- **Eye tracking** to detect if the user is looking away
- **Environment detection** using YOLOv8
- **Multiple person detection**
- **Phone detection**
- **Basic face presence analysis**
- **Simple decision engine** to calculate a suspiciousness score
- **Automatic report generation** in JSON format

---

## Tech Stack

- **Python**
- **OpenCV**
- **MediaPipe**
- **YOLOv8 (Ultralytics)**
- **Librosa**
- **NumPy**
- **SoundDevice**

---

## Project Structure

```bash
mindmirror/
│
├── app.py                     # Main application
├── decision_engine.py         # Suspicion score calculation
├── environment_detection.py   # Object detection using YOLOv8
├── eye_tracking.py            # Eye movement tracking
├── face_analysis.py           # Face presence / face analysis
├── voice_analysis.py          # Basic voice stress detection
├── report.json                # Output report after execution
├── requirements.txt           # Python dependencies
└── yolov8n.pt                 # YOLO model weights