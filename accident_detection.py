from ultralytics import YOLO
import cv2

# Load model once
model = YOLO("best (4).pt")
print(model.names)
def detect_accident(frame):
    class_names = model.names
    results = model(frame, conf=0.5)

    boxes = results[0].boxes
    accident_detected = False

    if boxes is not None and len(boxes) > 0:
        for box in boxes:
            cls_id = int(box.cls[0].item())
            cls_name = class_names[cls_id]

            if cls_name.lower() == "accident":
                accident_detected = True
                break

    annotated_frame = results[0].plot()
    return accident_detected, boxes, annotated_frame