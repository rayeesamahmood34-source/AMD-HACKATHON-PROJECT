"""
Hand Detector
-------------
Detects hand landmarks using MediaPipe Tasks HandLandmarker
(the legacy mp.solutions.hands API is broken in recent MediaPipe versions).
"""

import cv2
import mediapipe as mp

BaseOptions = mp.tasks.BaseOptions
HandLandmarker = mp.tasks.vision.HandLandmarker
HandLandmarkerOptions = mp.tasks.vision.HandLandmarkerOptions
VisionRunningMode = mp.tasks.vision.RunningMode


class HandDetector:
    def __init__(self, model_path: str = "assets/hand_landmarker.task", max_hands: int = 1):
        options = HandLandmarkerOptions(
            base_options=BaseOptions(model_asset_path=model_path),
            running_mode=VisionRunningMode.IMAGE,
            num_hands=max_hands,
        )
        self._landmarker = HandLandmarker.create_from_options(options)

    def detect(self, frame_bgr):
        frame_rgb = cv2.cvtColor(frame_bgr, cv2.COLOR_BGR2RGB)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=frame_rgb)
        result = self._landmarker.detect(mp_image)

        hands = []
        for hand_landmarks in result.hand_landmarks:
            landmarks = [(lm.x, lm.y, lm.z) for lm in hand_landmarks]
            hands.append(landmarks)
        return hands

    def close(self):
        self._landmarker.close()
