from ultralytics import YOLO

model = YOLO("yolov8n.pt")  # auto-downloads

def detect_environment(frame):
    results = model(frame)
    detected_objects = []

    for r in results:
        for box in r.boxes:
            cls = int(box.cls[0])
            label = model.names[cls]
            detected_objects.append(label)

    return detected_objects