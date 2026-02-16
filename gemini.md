# Project Constitution (Gemini System Memory)

## 1. Data Schemas

### Core Interaction
**Input (User -> System)**
```json
{
  "user_input": "string", // The feature description or requirements from the user
  "model": "llama3.2"     // The specific model to use (default: llama3.2)
}
```

**Internal (System -> Ollama)**
```json
{
  "model": "llama3.2",
  "prompt": "string",     // Combined Template + User Input
  "stream": false
}
```

**Output (System -> User)**
```json
{
  "generated_test_cases": "string", // Markdown formatted test cases
  "status": "success | error",
  "metadata": {
    "model_used": "llama3.2",
    "execution_time": "number"
  }
}
```

## 2. Behavioral Rules

### System Behavior
1.  **Deterministic Wrapper**: The Python wrapper must handle Ollama connection errors gracefully (e.g., if Ollama is not running).
2.  **Template Enforcement**: All user input MUST be wrapped in the *Golden Prompt Template* before being sent to the LLM. No raw input is sent.
3.  **UI/UX**: The interface should be a clean, modern Chat UI. It must feel "premium" (vibrant colors, smooth transitions).
4.  **Model**: Strictly use `llama3.2` unless otherwise configured.

### Output Style
- Test cases must be distinct, numbered, and clear.
- Output should typically be in Markdown format for easy reading in the UI.

## 3. Architectural Invariants
- **Protocol**: B.L.A.S.T. (Blueprint, Link, Architect, Stylize, Trigger)
- **Architecture**: A.N.T. 3-Layer (Architecture, Navigation, Tools)
- **Priority**: Reliability > Speed
- **Tooling**: Atomic, testable Python scripts in `tools/`
- **Frontend**: HTML/JS/CSS (Vanilla) communicating with a lightweight Backend (Flask) to ensure separation of concerns.
