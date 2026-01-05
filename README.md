# ⏰ Timed Access Control System (Webcam Based)

An AI-powered **Timed Access Control & Encroachment Detection system** using **YOLOv8** and **Computer Vision**. This project monitors an office entry point via **webcam**, detects people crossing a virtual line, applies **time-based access rules**, counts employees inside, and captures snapshots of encroaching persons.

---

## ✨ Features

- 🎥 Real-time webcam monitoring
- 🧠 YOLOv8-based **person detection & tracking**
- 📏 Mouse-drawn **virtual entry line**
- ⏰ **Time-based encroachment logic**
- 🔢 Live **employee count display**
- 📸 Automatic **snapshot capture per person**
- 🗂️ Organized output folder structure

---

## 🗂️ Project Structure

```
Timed-Access-Control/
│
├── timedaccess.py          # Main webcam-based detection script
├── yolov8n.pt              # YOLOv8 pretrained model
├── outputs/                # Output videos (if enabled)
├── snapshots/              # Captured person snapshots
│   ├── person_1/
│   │   ├── snap_1.jpg
│   │   ├── snap_2.jpg
│   ├── person_2/
│       ├── snap_1.jpg
│       ├── snap_2.jpg
└── README.md
```

---

## 🛠️ Technologies Used

- **Python 3.x**
- **OpenCV** – video capture & visualization
- **Ultralytics YOLOv8** – person detection & tracking
- **NumPy** – numerical processing

---

## ⚙️ Installation

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/Timed-Access-Control.git
cd Timed-Access-Control
```

### 2️⃣ Install Dependencies

```bash
pip install opencv-python ultralytics numpy
```

> ⚠️ Ensure `yolov8n.pt` is present in the project root.

---

## ▶️ How to Run

```bash
python timedaccess.py
```

### Usage Steps

1. Webcam opens automatically
2. Draw an **entry line** using mouse left-click
3. After the configured time, crossings are flagged
4. Snapshots are saved per person
5. Press **q** to exit

---

## ⏰ Time-Based Access Rule

Encroachment alerts trigger **only after the configured time**:

```python
ENCROACHMENT_HOUR = 13
ENCROACHMENT_MINUTE = 0
```

---

## 📸 Outputs

- 📁 `snapshots/person_X/` – cropped images of detected persons
- 🖥️ Live employee count overlay on video
- 🔔 Console alerts for encroachment events

---

## 🔮 Future Enhancements

- RTSP / CCTV camera support
- Email / SMS alert notifications
- Database logging
- Web-based monitoring dashboard
- Face recognition for identity verification

---

## 👩‍💻 Author

**Vamsi Tejo**  
AI Engineer | Computer Vision | Video Analytics

---

## 📜 License

This project is intended for educational, research, and surveillance prototyping purposes.

---

⭐ If you like this project, don’t forget to **star the repository** on GitHub!

 