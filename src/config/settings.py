"""
Settings
--------

Loads and exposes application configuration from environment variables / .env file.
"""

import os
from dotenv import load_dotenv

# Load variables from a .env file in the project root, if present.
load_dotenv()


class Settings:
    APP_NAME = os.getenv("APP_NAME", "AI-Operating-Layer")
    DEBUG = os.getenv("DEBUG", "false").lower() == "true"

    LLM_PROVIDER = os.getenv("LLM_PROVIDER", "ollama")
    OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434")
    OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3")

    API_HOST = os.getenv("API_HOST", "0.0.0.0")
    API_PORT = int(os.getenv("API_PORT", "8000"))


settings = Settings()

