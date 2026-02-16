# Findings & Research

## Discoveries
- **Model**: Using `llama3.2` via **Ollama**.
- **Requirement**: A "Proper Template" will be hardcoded into the system.
- **Interface**: A Chat UI is required.

## Constraints
- **Local Environment**: Dependent on the user's local machine having Ollama running.
- **Model Availability**: The user must have `llama3.2` pulled. We should add a check for this.

## Tech Stack Decisions
- **Backend**: Flask (Python) - Lightweight, easy to wrap Ollama.
- **Frontend**: Vanilla HTML/CSS/JS - Maximum control over design (Aesthetics).
- **LLM Interface**: `ollama` Python library or direct HTTP requests to `http://localhost:11434`.
