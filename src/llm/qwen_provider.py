"""
Qwen Provider
-------------

LLM provider adapter for Alibaba Qwen models.

STATUS: placeholder — not yet implemented.
"""

# TODO: implement qwen provider

class QwenProvider:
    def __init__(self, model: str = "qwen2"):
        self.model = model

    def generate(self, prompt, **kwargs):
        raise NotImplementedError

