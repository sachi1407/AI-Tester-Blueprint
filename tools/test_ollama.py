import requests
import sys

def verify_ollama_connection(model="llama3.2"):
    """
    Simulates a connection to the local Ollama instance.
    """
    url = "http://localhost:11434/api/generate"
    payload = {
        "model": model,
        "prompt": "Hello! Reply with 'Connection Successful' if you can hear me.",
        "stream": False
    }

    print(f"Testing connection to Ollama ({model})...")
    
    try:
        response = requests.post(url, json=payload, timeout=60)
        response.raise_for_status()
        result = response.json()
        
        print("Response received:")
        print(f" > {result.get('response', 'No response text found').strip()}")
        print("\n[OK] Ollama Connection Verified!")
        return True
        
    except requests.exceptions.HTTPError as e:
        print("\n[ERROR] HTTP Error: Is the model pulled?")
        print(f"Details: {e}")
        return False
    except requests.exceptions.ConnectionError:
        print("\n[ERROR] Could not connect to Ollama at http://localhost:11434")
        print("Please ensure Ollama is running (`ollama serve`).")
        return False
    except requests.exceptions.ReadTimeout:
        print("\n[ERROR] Request timed out. Ollama might be loading the model.")
        return False
    except Exception as e:
        print(f"\n[ERROR] {e}")
        return False

if __name__ == "__main__":
    success = verify_ollama_connection()
    if not success:
        sys.exit(1)
