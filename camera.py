import cv2

def start_camera():
    cap = cv2.VideoCapture(0)  # 0 = default webcam
    if not cap.isOpened():
        raise IOError("Cannot open webcam")
    return cap

def stop_camera(cap):
    cap.release()
    cv2.destroyAllWindows()
