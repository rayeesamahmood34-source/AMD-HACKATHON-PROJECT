# AI Operating Layer

A modular, multi-input (voice, gesture, vision) AI operating layer with a
central brain (planning + reasoning + routing), pluggable LLM providers,
MCP server integration, and cross-platform (Windows/Linux/macOS) action
execution.

> **Status:** scaffold only — this repository currently contains placeholder
> files. See "Pending Work" below for what still needs to be implemented.

## Project Structure

```
AI-Operating-Layer/
├── src/
│   ├── brain/          # Central orchestrator (brain, planner, reasoning, router)
│   ├── memory/         # Short-term, long-term, vector memory
│   ├── gesture/        # Camera capture, hand detection, gesture classification
│   ├── vision/         # Screen capture, object detection
│   ├── voice/          # Speech-to-text, wake word, text-to-speech
│   ├── planner/        # Task planning/decomposition
│   ├── reasoning/       # Chain-of-thought reasoning
│   ├── router/         # Request routing
│   ├── actions/        # Action routing/registry + OS-specific executors
│   │   └── executors/{windows,linux,mac}/
│   ├── llm/            # LLM provider adapters (Ollama, Gemma, Qwen)
│   ├── mcp/            # MCP server manager
│   ├── api/            # HTTP API server + routes
│   ├── config/         # Settings/config loading
│   ├── utils/          # Shared helpers
│   └── logs/           # Log output (gitignored contents)
├── frontend/           # UI (not yet implemented)
├── backend/            # Backend service notes (logic lives in src/api for now)
├── tests/              # Test suite (not yet implemented)
├── assets/             # Static assets
├── docs/               # Documentation
├── docker/             # Dockerfile + docker-compose
├── scripts/            # Dev/ops scripts
├── main.py             # Entry point
├── requirements.txt
└── .env.example
```

## Getting Started

### 1. Clone and enter the project
```bash
git clone <your-repo-url>
cd AI-Operating-Layer
```

### 2. Create a virtual environment
```bash
python3 -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure environment
```bash
cp .env.example .env
# then edit .env with your local values
```

### 5. Run
```bash
python main.py
```

### (Optional) Run with Docker
```bash
docker compose -f docker/docker-compose.yml up --build
```

## Pending Work

Everything under `src/` is currently a **placeholder** (docstring + `raise
NotImplementedError` stubs). Nothing is functional yet. Rough build order:

1. **Config & entry point** — flesh out `src/config/settings.py` and `main.py` so the app boots.
2. **LLM providers** — implement `src/llm/ollama_provider.py` (start here — easiest to run locally), then Gemma/Qwen.
3. **Brain core** — implement `src/brain/brain.py`, `planner.py`, `reasoning.py`, `router.py` using the LLM provider.
4. **Memory** — implement short/long/vector memory stores.
5. **API layer** — implement `src/api/server.py` and `routes.py` to expose the brain over HTTP.
6. **Voice / Vision / Gesture** — implement input modalities (these depend on OS-level libraries like `pyaudio`, `opencv-python`, `mediapipe`).
7. **Actions & executors** — implement OS-specific executors so the brain can actually *do* things.
8. **MCP integration** — implement `src/mcp/manager.py` and register real servers.
9. **Frontend** — build the UI once the API is functional.
10. **Tests** — add tests as each module is implemented.
