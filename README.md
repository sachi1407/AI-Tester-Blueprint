# ⚡ Test Case Generator (Local LLM Powered)

[![GitHub](https://img.shields.io/badge/GitHub-Repository-blue?logo=github)](https://github.com/sachi1407/AI-Tester-Blueprint)
[![Python](https://img.shields.io/badge/Python-3.8+-blue?logo=python)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Framework-Flask-lightgrey?logo=flask)](https://flask.palletsprojects.com/)
[![Ollama](https://img.shields.io/badge/LLM-Ollama-orange)](https://ollama.ai/)

A high-performance, locally-hosted AI solution for generating comprehensive QA test cases. Built using the **B.L.A.S.T.** protocol and the **A.N.T.** (Architecture, Navigation, Tools) 3-layer architecture.

---

## 🏗️ How It Works (System Architecture)

The system follows a strict separation of concerns to ensure reliability and speed. It leverages **Streaming Responses** to provide near-instant feedback even while running on local hardware.

```mermaid
graph TD
    User([User]) -->|Inputs Feature Description| UI[Web Interface / Glassmorphism UI]
    UI -->|Async Fetch / Streaming| API[Flask Backend / Navigation Layer]
    
    subgraph Architecture Layer
        SOP[Generation Flow SOP]
        Prompt[Golden Prompt Template]
    end
    
    API -.->|Reads| SOP
    API -->|Wraps Input| Prompt
    
    subgraph Tool Layer
        Prompt -->|Local Request| Ollama[Ollama API / Llama 3.2]
        Ollama -->|Stream Chunks| API
    end
    
    API -->|Real-time Markdown| UI
    UI -->|Renders| View[Final Test Cases]
```

---

## ✨ Features

- **Local & Private**: No data leaves your machine. Powered by Ollama.
- **Real-time Streaming**: Watch test cases being generated word-by-word.
- **Premium UI**: Cyberpunk-inspired dark mode with glassmorphism effects.
- **Expert QA Persona**: Hardcoded "Golden Prompt" ensures high-quality, professional test cases.
- **Markdown Support**: Beautifully formatted output including titles, steps, and expected results.

---

## 🚀 Getting Started

### Prerequisites
1.  **Ollama**: Install from [ollama.ai](https://ollama.ai/) and run `ollama pull llama3.2`.
2.  **Python 3.8+**: Ensure Python is installed.

### Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/sachi1407/AI-Tester-Blueprint.git
   cd AI-Tester-Blueprint
   ```
2. Install dependencies:
   ```bash
   pip install flask requests
   ```

### Running the App
1. Ensure Ollama is running in the background.
2. Start the Flask server:
   ```bash
   python app.py
   ```
3. Open your browser and navigate to:
   **`http://127.0.0.1:5000`**

---

## 📂 Project Structure

- `app.py`: The heart of the application (Flask server).
- `static/`: Frontend logic (`app.js`) and premium styling (`style.css`).
- `templates/`: HTML structure.
- `architecture/`: Technical SOPs and logic definitions.
- `tools/`: Diagnostic scripts for connectivity testing.

---

## 📜 Professional Protocol
This project was developed using the **B.L.A.S.T.** protocol:
- **B**lueprint: Vision & Logic definition.
- **L**ink: Hardware/API connectivity verification.
- **A**rchitect: A.N.T 3-layer build.
- **S**tylize: Premium UI/UX refinement.
- **T**rigger: Final deployment and verification.
