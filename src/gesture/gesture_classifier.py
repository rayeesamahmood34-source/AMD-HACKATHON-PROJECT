"""
Gesture Classifier
------------------
Classifies a hand's 21 MediaPipe landmarks into a named gesture.

Handles two kinds of gestures:
  - Static pose gestures (single frame): fist, open_palm, thumbs_up,
    pointing, peace, pinch.
  - Motion gestures (across frames): swipe_left, swipe_right - see
    MotionGestureDetector below, since these can't be determined from
    a single frame alone.
"""

import time
from collections import deque

WRIST = 0
THUMB_TIP, THUMB_IP = 4, 3
INDEX_TIP, INDEX_PIP = 8, 6
MIDDLE_TIP, MIDDLE_PIP = 12, 10
RING_TIP, RING_PIP = 16, 14
PINKY_TIP, PINKY_PIP = 20, 18

PINCH_DISTANCE_THRESHOLD = 0.06


def _distance(p1, p2):
    return ((p1[0] - p2[0]) ** 2 + (p1[1] - p2[1]) ** 2) ** 0.5


class GestureClassifier:
    def classify(self, landmarks):
        if not landmarks or len(landmarks) < 21:
            return "unknown"

        if _distance(landmarks[THUMB_TIP], landmarks[INDEX_TIP]) < PINCH_DISTANCE_THRESHOLD:
            return "pinch"

        index_up = landmarks[INDEX_TIP][1] < landmarks[INDEX_PIP][1]
        middle_up = landmarks[MIDDLE_TIP][1] < landmarks[MIDDLE_PIP][1]
        ring_up = landmarks[RING_TIP][1] < landmarks[RING_PIP][1]
        pinky_up = landmarks[PINKY_TIP][1] < landmarks[PINKY_PIP][1]

        thumb_extended = abs(landmarks[THUMB_TIP][0] - landmarks[WRIST][0]) > \
            abs(landmarks[THUMB_IP][0] - landmarks[WRIST][0])

        num_up = sum([index_up, middle_up, ring_up, pinky_up])

        if num_up == 0 and not thumb_extended:
            return "fist"
        if num_up == 0 and thumb_extended and landmarks[THUMB_TIP][1] < landmarks[WRIST][1]:
            return "thumbs_up"
        if num_up == 4 and thumb_extended:
            return "open_palm"
        if index_up and not middle_up and not ring_up and not pinky_up:
            return "pointing"
        if index_up and middle_up and not ring_up and not pinky_up:
            return "peace"

        return "unknown"


class MotionGestureDetector:
    def __init__(self, window_seconds: float = 0.4, min_distance: float = 0.25,
                 cooldown_seconds: float = 0.8):
        self.window_seconds = window_seconds
        self.min_distance = min_distance
        self.cooldown_seconds = cooldown_seconds
        self._history = deque()
        self._last_swipe_time = 0.0

    def update(self, landmarks):
        now = time.time()

        if not landmarks or len(landmarks) < 21:
            return None

        wrist_x = landmarks[WRIST][0]
        self._history.append((now, wrist_x))

        while self._history and (now - self._history[0][0]) > self.window_seconds:
            self._history.popleft()

        if now - self._last_swipe_time < self.cooldown_seconds:
            return None

        if len(self._history) < 2:
            return None

        oldest_x = self._history[0][1]
        dx = wrist_x - oldest_x

        if abs(dx) >= self.min_distance:
            self._last_swipe_time = now
            self._history.clear()
            return "swipe_right" if dx > 0 else "swipe_left"

        return None
