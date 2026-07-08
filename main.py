"""
AI Operating Layer — entry point.

Runs a simple interactive command-line loop that forwards what you type
to the Brain (currently backed by a local Ollama model). Type "exit" or
"quit" to stop.
"""

from src.config.settings import settings
from src.brain.brain import Brain


def main():
    print(f"Starting {settings.APP_NAME} (debug={settings.DEBUG})")
    print(f"LLM provider: {settings.LLM_PROVIDER} | model: {settings.OLLAMA_MODEL}")
    print("Type 'exit' or 'quit' to stop.\n")

    brain = Brain()

    if not brain.provider.is_available():
        print(
            f"[warning] Could not reach Ollama at {settings.OLLAMA_HOST}.\n"
            f"          Make sure Ollama is installed and running (`ollama serve`),\n"
            f"          and that you've pulled a model (`ollama pull {settings.OLLAMA_MODEL}`).\n"
        )

    while True:
        try:
            user_input = input("you> ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nExiting.")
            break

        if not user_input:
            continue
        if user_input.lower() in ("exit", "quit"):
            print("Exiting.")
            break

        response = brain.think(user_input)
        print(f"brain> {response}\n")


if __name__ == "__main__":
    main()
