from flask import Flask, render_template, request, jsonify, Response, stream_with_context
import requests
import json

app = Flask(__name__)

OLLAMA_API_URL = "http://localhost:11434/api/generate"
DEFAULT_MODEL = "llama3.2"

# --- PROMPT TEMPLATE ---
GOLDEN_PROMPT_TEMPLATE = """
Output the response in **Markdown** format.
You are an expert QA Automation Engineer.
Your task is to generate comprehensive test cases for the following feature.

Feature Description:
{user_input}

Please generate at least 5 distinct test cases covering positive, negative, and edge scenarios.

Output Format for each test case:
### Test Case [Number]
**Title**: [Test Case Title]
**Description**: [Brief description]
**Pre-conditions**: [List]
**Steps**:
1. [Step 1]
2. [Step 2]
...
**Expected Result**: [Outcome]
"""

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate_test_cases():
    data = request.json
    user_input = data.get('feature_description', '')
    
    if not user_input:
        return jsonify({"error": "No feature description provided"}), 400

    # 1. Construct Prompt
    full_prompt = GOLDEN_PROMPT_TEMPLATE.format(user_input=user_input)

    # 2. Generator Function for Streaming
    def generate_stream():
        payload = {
            "model": DEFAULT_MODEL,
            "prompt": full_prompt,
            "stream": True  # Enable streaming from Ollama
        }
        
        try:
            print(f"Streaming from Ollama ({DEFAULT_MODEL})...")
            with requests.post(OLLAMA_API_URL, json=payload, stream=True, timeout=300) as response:
                response.raise_for_status()
                
                for line in response.iter_lines():
                    if line:
                        try:
                            json_response = json.loads(line)
                            chunk = json_response.get('response', '')
                            # Yield the chunk immediately
                            yield chunk
                            
                            if json_response.get('done', False):
                                break
                        except json.JSONDecodeError:
                            continue
                            
        except Exception as e:
            yield f"\n[Error: {str(e)}]"

    return Response(stream_with_context(generate_stream()), mimetype='text/plain')

if __name__ == '__main__':
    app.run(debug=True, port=5000)
