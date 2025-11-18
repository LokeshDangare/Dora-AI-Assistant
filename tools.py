import cv2
import base64
from dotenv import load_dotenv

load_dotenv()

def capture_image() -> str:
    """
    Captures one frame from the default webcam, resizes it,
    encodes it as Base64 JPEG (raw string) and returns it.
    """
    backends = [cv2.CAP_DSHOW, cv2.CAP_ANY]

    for backend in backends:
        for idx in range(4):
            cap = cv2.VideoCapture(idx, backend)
            if cap.isOpened():
                for _ in range(10):
                    cap.read()
                ret, frame = cap.read()
                cap.release()
                if ret:
                    # Resize the frame (e.g., to 640x480 for efficiency)
                    frame = cv2.resize(frame, (640, 480))
                    # Optional: Save to file for debugging
                    cv2.imwrite("sample.jpg", frame)
                    # Encode as JPEG and Base64
                    ret, buf = cv2.imencode('.jpg', frame)
                    if ret:
                        return base64.b64encode(buf).decode('utf-8')
                else:
                    print(f"Failed to read frame from camera {idx} with backend {backend}")
            else:
                print(f"Failed to open camera {idx} with backend {backend}")
    
    raise RuntimeError("Could not open any webcam (tried indices 0-3 with DirectShow and default backends)")

capture_image()