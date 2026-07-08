"""
Wake Word
---------

Listens continuously for a configured wake word/phrase to activate the assistant.

STATUS: placeholder — not yet implemented.
"""

# TODO: implement wake word

class WakeWordDetector:
    def __init__(self, wake_word: str = "hey assistant"):
        self.wake_word = wake_word

    def listen(self):
        raise NotImplementedError

