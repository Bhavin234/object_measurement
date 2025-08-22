import cv2
from camera import start_camera, stop_camera
from detector import detect_objects
from measurement import calculate_scale, measure_object
from utils import draw_box, draw_measurement_line

# Known reference object width (A4 paper width = 21 cm)
KNOWN_WIDTH_CM = 21.0

def main():
    cap = start_camera()
    pixels_per_cm = None
    ref_box = None   # to lock the reference object

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        boxes = detect_objects(frame)

        for (x, y, w, h) in boxes:
            draw_box(frame, x, y, w, h)

            # If reference is locked, highlight it
            if ref_box and (x, y, w, h) == ref_box:
                draw_box(frame, x, y, w, h, label="REFERENCE")
                pixels_per_cm = calculate_scale(w, KNOWN_WIDTH_CM)

            # If reference exists, measure other objects
            elif ref_box and pixels_per_cm:
                obj_cm = measure_object(w, pixels_per_cm)
                draw_measurement_line(frame, x, y, w, h, obj_cm)

        cv2.putText(frame, "Press 'r' to set REF, 'q' to quit",
                    (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7,
                    (255, 255, 255), 2)

        cv2.imshow("Object Measurement", frame)

        key = cv2.waitKey(1) & 0xFF

        # Lock reference object with 'r'
        if key == ord('r') and boxes:
            ref_box = boxes[0]  # pick the FIRST detected box as reference
            print("Reference object locked!")

        # Quit
        elif key == ord('q'):
            break

    stop_camera(cap)

if __name__ == "__main__":
    main()
