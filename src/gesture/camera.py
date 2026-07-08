"""
Camera
------
Handles camera device access and frame capture for gesture input,
using OpenCV VideoCapture.
"""

import cv2


class Camera:
    def __init__(self, device_index: int = 0, width: int = 640, height: int = 480):
        self.device_index = device_index
        self.width = width
        self.height = height
        self._cap = None

    def start(self):
        self._cap = cv2.VideoCapture(self.device_index, cv2.CAP_DSHOW)
        self._cap.set(cv2.CAP_PROP_FRAME_WIDTH, self.width)
        self._cap.set(cv2.CAP_PROP_FRAME_HEIGHT, self.height)
        if not self._cap.isOpened():
            raise RuntimeError(
                f"Could not open camera at index {self.device_index}. "
                f"Check that a webcam is connected and not in use by another app."
            )

    def read_frame(self):
        if self._cap is None:
            raise RuntimeError("Camera not started - call start() first.")
        ok, frame = self._cap.read()
        if not ok:
            return None
        return frame

    def stop(self):
        if self._cap is not None:
            self._cap.release()
            self._cap = None
