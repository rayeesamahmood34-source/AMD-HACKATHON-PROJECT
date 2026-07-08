"""
Brain
-----

Top-level orchestrator that ties together the LLM provider, memory, and
(eventually) planning/reasoning/routing/actions into a single cognitive loop.

This is a minimal working version: it holds a short conversation history
and forwards prompts to the configured LLM provider. Planning, reasoning,
routing, and action-taking are not yet wired in — see the TODOs below and
the project README's "Pending Work" section for the intended build order.
"""

from src.llm.ollama_provider import OllamaProvider, OllamaConnectionError
from src.memory.short_memory import ShortMemory
from src.config.settings import settings

SYSTEM_PROMPT = (
    "You are the AI Operating Layer's brain: a helpful, concise assistant. "
    "Answer clearly and directly."
)


class Brain:
    """Central orchestrator for the AI Operating Layer."""

    def __init__(self, provider=None):
        self.provider = provider or OllamaProvider(
            model=settings.OLLAMA_MODEL,
            host=settings.OLLAMA_HOST,
        )
        self.memory = ShortMemory()

    def think(self, input_data: str) -> str:
        """
        Process a single piece of input (text) and return a response.

        Current flow: memory -> LLM provider -> memory.
        TODO: insert planner -> reasoning -> router -> actions once implemented.
        """
        self.memory.add({"role": "user", "content": input_data})

        try:
            response = self.provider.generate(
                prompt=input_data,
                system=SYSTEM_PROMPT,
            )
        except OllamaConnectionError as e:
            return f"[Brain error] {e}"

        self.memory.add({"role": "assistant", "content": response})
        return response
