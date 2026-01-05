# ============================================
# timed access
# ============================================


import cv2
import time
from ultralytics import YOLO
import numpy as np
from collections import defaultdict
import os
from datetime import datetime

# ================== CONFIG ==================
CAMERA_INDEX = 0  # Webcam
WINDOW_NAME = "Office Entry Monitoring"
YOLO_MODEL = "yolov8n.pt"
SNAPSHOT_DIR = "snapshots"
SNAPSHOT_COUNT = 5

# ⏰ Manual encroachment trigger time (24h format)
ENCROACHMENT_HOUR = 13
ENCROACHMENT_MINUTE = 0
# ============================================

# ------------- Load YOLO -----------------
model = YOLO(YOLO_MODEL)

# --------- Line drawing + counting ----------
pt1 = None
pt2 = None
drawing_line = False
object_tracks = defaultdict(list)
employee_inside_count = 0

# Person snapshot tracking
person_snapshots = {}
next_person_id = 1

os.makedirs(SNAPSHOT_DIR, exist_ok=True)

def draw_line(event, x, y, flags, param):
    global pt1, pt2, drawing_line
    if event == cv2.EVENT_LBUTTONDOWN:
        pt1 = (x, y)
        pt2 = (x, y)
        drawing_line = True
    elif event == cv2.EVENT_MOUSEMOVE and drawing_line:
        pt2 = (x, y)
    elif event == cv2.EVENT_LBUTTONUP:
        pt2 = (x, y)
        drawing_line = False
        print(f"Encroachment line set from {pt1} to {pt2}")

def point_side(px, py, x1, y1, x2, y2):
    return (px - x1) * (y2 - y1) - (py - y1) * (x2 - x1)

def save_person_snapshot(person_id, frame, box):
    x1, y1, x2, y2 = map(int, box)
    crop = frame[y1:y2, x1:x2]
    if crop.size == 0:
        return

    folder = os.path.join(SNAPSHOT_DIR, f"person_{person_id}")
    os.makedirs(folder, exist_ok=True)
    count = len(os.listdir(folder))

    if count < SNAPSHOT_COUNT:
        filename = os.path.join(folder, f"snap_{count+1}.jpg")
        cv2.imwrite(filename, crop)
        print(f"[INFO] Saved snapshot: {filename}")

# ------------- Start Webcam --------------
cap = cv2.VideoCapture(CAMERA_INDEX)

cv2.namedWindow(WINDOW_NAME)
cv2.setMouseCallback(WINDOW_NAME, draw_line)

try:
    while True:
        ret, frame = cap.read()
        if not ret:
            print("❌ Webcam not accessible")
            break

        if pt1 and pt2:
            cv2.line(frame, pt1, pt2, (0, 0, 255), 2)
            cv2.circle(frame, pt1, 5, (255, 0, 0), -1)
            cv2.circle(frame, pt2, 5, (255, 0, 0), -1)

        if pt1 and pt2 and not drawing_line:
            results = model.track(frame, persist=True, classes=[0])
            if results and results[0].boxes.id is not None:
                boxes = results[0].boxes.xyxy.cpu().numpy()
                ids = results[0].boxes.id.cpu().numpy()

                for box, track_id in zip(boxes, ids):
                    x1, y1, x2, y2 = box
                    cx = int((x1 + x2) / 2)
                    cy = int((y1 + y2) / 2)

                    object_tracks[track_id].append((cx, cy))

                    if len(object_tracks[track_id]) >= 2:
                        prev_pos = object_tracks[track_id][-2]
                        curr_pos = object_tracks[track_id][-1]

                        prev_side = point_side(prev_pos[0], prev_pos[1], pt1[0], pt1[1], pt2[0], pt2[1])
                        curr_side = point_side(curr_pos[0], curr_pos[1], pt1[0], pt1[1], pt2[0], pt2[1])

                        if prev_side * curr_side < 0:
                            now = datetime.now()
                            if (now.hour > ENCROACHMENT_HOUR or
                               (now.hour == ENCROACHMENT_HOUR and now.minute >= ENCROACHMENT_MINUTE)):

                                if curr_side < 0:
                                    employee_inside_count += 1
                                    if track_id not in person_snapshots:
                                        person_snapshots[track_id] = {
                                            "person_id": next_person_id,
                                            "snap_count": 0,
                                            "last_saved": 0
                                        }
                                        print(f"[ALERT] Person {next_person_id} ENCROACHED at {now.strftime('%H:%M:%S')}")
                                        next_person_id += 1
                                else:
                                    employee_inside_count -= 1
                                    employee_inside_count = max(0, employee_inside_count)

                    if track_id in person_snapshots:
                        data = person_snapshots[track_id]
                        if data["snap_count"] < SNAPSHOT_COUNT:
                            if time.time() - data["last_saved"] > 0.5:
                                save_person_snapshot(data["person_id"], frame, box)
                                data["snap_count"] += 1
                                data["last_saved"] = time.time()

        cv2.putText(frame, f"Employees inside: {employee_inside_count}",
                    (10, 40), cv2.FONT_HERSHEY_SIMPLEX, 1,
                    (0, 255, 255), 2)

        cv2.imshow(WINDOW_NAME, frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

finally:
    cap.release()
    cv2.destroyAllWindows()


