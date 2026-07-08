"""
Gemma Provider
--------------

LLM provider adapter for Google Gemma models.

STATUS: placeholder — not yet implemented.
"""

# TODO: implement gemma provider

class GemmaProvider:
    def __init__(self, model: str = "gemma2"):
        self.model = model

    def generate(self, prompt, **kwargs):
        raise NotImplementedError

