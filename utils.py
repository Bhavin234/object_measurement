import cv2

def draw_box(frame, x, y, w, h, label=None):
    cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
    if label:
        cv2.putText(frame, label, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX,
                    0.6, (0, 0, 255), 2)

def draw_measurement_line(frame, x, y, w, h, measurement):
    # horizontal line
    cv2.line(frame, (x, y + h // 2), (x + w, y + h // 2), (255, 0, 0), 2)
    cv2.putText(frame, f"{measurement:.2f} cm", (x, y + h // 2 - 10),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 0, 0), 2)
