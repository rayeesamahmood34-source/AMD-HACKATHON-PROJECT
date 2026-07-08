"""
Gesture Events
--------------
Defines gesture event types and a publish/subscribe bus. Events can be
serialized to JSON matching the project spec, e.g. {"gesture": "pinch"}.
"""

import json
import time


class GestureEvent:
    def __init__(self, name: str, confidence: float = 1.0, metadata: dict = None):
        self.name = name
        self.confidence = confidence
        self.metadata = metadata or {}
        self.timestamp = time.time()

    def to_dict(self) -> dict:
        data = {"gesture": self.name}
        if self.metadata:
            data.update(self.metadata)
        return data

    def to_json(self) -> str:
        return json.dumps(self.to_dict())

    def __repr__(self):
        return f"GestureEvent(name={self.name!r}, confidence={self.confidence:.2f})"


class GestureEventBus:
    def __init__(self):
        self._subscribers = []

    def subscribe(self, callback):
        self._subscribers.append(callback)

    def publish(self, event: GestureEvent):
        for callback in self._subscribers:
            callback(event)
