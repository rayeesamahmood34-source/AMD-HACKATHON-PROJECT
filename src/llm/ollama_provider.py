"""
Ollama Provider
----------------

LLM provider adapter for models served locally via Ollama
(https://ollama.com). Talks to Ollama's local HTTP API at
`OLLAMA_HOST` (default http://localhost:11434).

Requires Ollama to be installed and running locally, with at least
one model pulled, e.g.:

    ollama pull llama3
"""

import requests


class OllamaConnectionError(Exception):
    """Raised when Ollama isn't reachable at the configured host."""


class OllamaProvider:
    def __init__(self, model: str = "llama3", host: str = "http://localhost:11434"):
        self.model = model
        self.host = host.rstrip("/")

    def generate(self, prompt: str, system: str = None, **kwargs) -> str:
        """
        Send a prompt to the local Ollama server and return the generated text.

        Args:
            prompt: The user prompt / question.
            system: Optional system prompt to steer behavior.
            **kwargs: Extra Ollama options (e.g. temperature) passed through
                      under the "options" field.

        Returns:
            The model's text response.

        Raises:
            OllamaConnectionError: if Ollama isn't running / unreachable.
        """
        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": False,
        }
        if system:
            payload["system"] = system
        if kwargs:
            payload["options"] = kwargs

        try:
            response = requests.post(
                f"{self.host}/api/generate",
                json=payload,
                timeout=120,
            )
            response.raise_for_status()
        except requests.exceptions.ConnectionError as e:
            raise OllamaConnectionError(
                f"Could not reach Ollama at {self.host}. "
                f"Is Ollama installed and running? Start it with `ollama serve` "
                f"(or just open the Ollama app), and make sure you've pulled a "
                f"model with `ollama pull {self.model}`."
            ) from e
        except requests.exceptions.HTTPError as e:
            raise OllamaConnectionError(
                f"Ollama returned an error: {e}. "
                f"Double check that the model '{self.model}' has been pulled "
                f"(`ollama pull {self.model}`)."
            ) from e

        data = response.json()
        return data.get("response", "").strip()

    def is_available(self) -> bool:
        """Quick health check — returns True if Ollama is reachable."""
        try:
            requests.get(f"{self.host}/api/tags", timeout=3)
            return True
        except requests.exceptions.ConnectionError:
            return False
