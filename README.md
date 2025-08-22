# 📏 Object Measurement using OpenCV

This project allows you to measure real-world objects using a webcam.  
By placing a **reference object of known width** (e.g., A4 paper or credit card) in the frame, the system calculates a scale factor (pixels → cm) and measures other objects accordingly.

---

## 🚀 Features
- Live webcam feed
- Detects objects & draws bounding boxes
- Uses reference object for scale calibration
- Displays real-world width in centimeters
- Simple & extendable

---

## 📂 Folder Structure
object_measurement/
│── main.py
│── camera.py
│── detector.py
│── measurement.py
│── utils.py
│── requirements.txt
│── README.md


---

## ⚙️ Installation
```bash
pip install -r requirements.txt
