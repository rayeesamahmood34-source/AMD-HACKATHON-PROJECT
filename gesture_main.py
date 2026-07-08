"""
Gesture recognition + screen control entry point.
Run with venv-gesture (Python 3.11) - NOT the main chat venv.

Gesture -> action mapping:
    pointing      -> move cursor (tracks your index fingertip)
    pinch         -> click
    swipe_left    -> scroll up
    swipe_right   -> scroll down

SAFETY: slam your cursor into the extreme top-left corner of the screen
to trigger pyautogui failsafe and immediately stop cursor control.
"""

import cv2
import time

from src.gesture.camera import Camera
from src.gesture.hand_detector import HandDetector
from src.gesture.gesture_classifier import GestureClassifier, MotionGestureDetector
from src.gesture.gesture_events import GestureEvent, GestureEventBus
from src.gesture.cursor_controller import CursorController

INDEX_TIP = 8


def main():
    camera = Camera()
    detector = HandDetector(max_hands=1)
    classifier = GestureClassifier()
    motion_detector = MotionGestureDetector()
    cursor = CursorController()
    bus = GestureEventBus()
    bus.subscribe(lambda event: print(event.to_json()))

    last_static_gesture = None
    last_change_time = 0.0
    debounce_seconds = 0.6

    print("Starting camera. Press 'q' in the preview window to quit.\n")
    camera.start()

    try:
        while True:
            frame = camera.read_frame()
            if frame is None:
                print("Failed to read frame from camera.")
                break

            hands = detector.detect(frame)
            display_label = "no_hand"

            if hands:
                landmarks = hands[0]

                swipe = motion_detector.update(landmarks)
                if swipe:
                    bus.publish(GestureEvent(name=swipe))
                    display_label = swipe
                    last_static_gesture = None
                    if swipe == "swipe_left":
                        cursor.scroll("up")
                    elif swipe == "swipe_right":
                        cursor.scroll("down")
                else:
                    static_gesture = classifier.classify(landmarks)
                    display_label = static_gesture

                    if static_gesture == "pointing":
                        x_norm, y_norm, _ = landmarks[INDEX_TIP]
                        cursor.move_to_normalized(x_norm, y_norm)

                    if static_gesture == "pinch":
                        if cursor.click():
                            print('{"action": "click"}')

                    now = time.time()
                    if static_gesture != last_static_gesture and \
                            (now - last_change_time) > debounce_seconds:
                        last_static_gesture = static_gesture
                        last_change_time = now
                        if static_gesture != "unknown":
                            bus.publish(GestureEvent(name=static_gesture))

            cv2.putText(
                frame, f"Gesture: {display_label}", (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2,
            )
            cv2.imshow("Gesture Recognition (press q to quit)", frame)

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    finally:
        camera.stop()
        detector.close()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
