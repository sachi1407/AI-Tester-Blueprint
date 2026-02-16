# Generation Flow SOP

## Overview
This document outlines the standard operating procedure (SOP) for generating test cases using the Local LLM (Ollama).

## 1. Input Processing
- **Source**: User input from the Web UI.
- **Parameters**: `feature_description` (User's text), `model` (default: `llama3.2`).
- **Validation**: Ensure `feature_description` is not empty.

## 2. Prompt Construction (The Golden Prompt)
We wrap the user's input in a strict template to force the LLM into a specific persona.

**Template Structure:**
```
Output the response in **Markdown** format.
You are an expert QA Automation Engineer.
Your task is to generate comprehensive test cases for the following feature.

Feature Description:
{user_input}

Output Format:
1. **Title**: [Test Case Title]
2. **Pre-conditions**: [List]
3. **Steps**: [Numbered List]
4. **Expected Result**: [Outcome]
```

## 3. LLM Interaction (Ollama)
- **Endpoint**: `POST http://localhost:11434/api/generate`
- **Payload**:
    ```json
    {
      "model": "llama3.2",
      "prompt": "Constructed Prompt...",
      "stream": false
    }
    ```
- **Timeout**: 60 seconds (Local inference can be slow).

## 4. Output Handling
- **Success**: Return the raw Markdown response to the UI.
- **Failure**: Return a JSON error message explaining the issue (e.g., "Ollama not running", "Model not found").
