"""
Object Detection
----------------

Runs object detection models over captured frames/screenshots.

STATUS: placeholder — not yet implemented.
"""

# TODO: implement object detection

class ObjectDetector:
    def __init__(self, model_name: str = "default"):
        self.model_name = model_name

    def detect(self, image):
        raise NotImplementedError

