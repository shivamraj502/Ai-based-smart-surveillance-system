import requests
import os

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "qwen:4b"

FILE_PATH = "tests/test_detection.py"

def read_file(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

def write_file(path, content):
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

def generate_prompt(code):
    return f"""
You are a senior Python developer.

Fix this pytest file.

Rules:
- Modify existing code (do not rewrite structure)
- Fix imports using src/
- Remove fake placeholders
- Add proper mocks
- Ensure pytest runs

Return ONLY corrected file.

Code:
{code}
"""

def call_ollama(prompt):
    response = requests.post(OLLAMA_URL, json={
        "model": MODEL,
        "prompt": prompt,
        "stream": False
    })
    return response.json()["response"]

def main():
    print("Reading file...")
    code = read_file(FILE_PATH)

    print("Sending to Ollama...")
    prompt = generate_prompt(code)
    fixed_code = call_ollama(prompt)

    print("Writing fixed file...")
    write_file(FILE_PATH, fixed_code)

    print("Done! File updated.")

if __name__ == "__main__":
    main()