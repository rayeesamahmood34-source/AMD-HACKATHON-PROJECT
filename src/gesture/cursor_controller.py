"""
Cursor Controller
-----------------
Maps hand gestures/position to real on-screen mouse control
(move, click, scroll) using pyautogui.
"""

import time
import pyautogui

pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0


class CursorController:
    def __init__(self, smoothing: float = 0.5, click_cooldown: float = 0.6):
        self.screen_w, self.screen_h = pyautogui.size()
        self.smoothing = smoothing
        self.click_cooldown = click_cooldown
        self._last_x = None
        self._last_y = None
        self._last_click_time = 0.0

    def move_to_normalized(self, x_norm: float, y_norm: float, mirror: bool = True):
        if mirror:
            x_norm = 1.0 - x_norm

        target_x = int(x_norm * self.screen_w)
        target_y = int(y_norm * self.screen_h)

        if self._last_x is None:
            smoothed_x, smoothed_y = target_x, target_y
        else:
            smoothed_x = int(self._last_x + (target_x - self._last_x) * self.smoothing)
            smoothed_y = int(self._last_y + (target_y - self._last_y) * self.smoothing)

        self._last_x, self._last_y = smoothed_x, smoothed_y
        pyautogui.moveTo(smoothed_x, smoothed_y)

    def click(self) -> bool:
        now = time.time()
        if now - self._last_click_time < self.click_cooldown:
            return False
        self._last_click_time = now
        pyautogui.click()
        return True

    def scroll(self, direction: str, amount: int = 300):
        if direction == "up":
            pyautogui.scroll(amount)
        elif direction == "down":
            pyautogui.scroll(-amount)
