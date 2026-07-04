import requests
from config import MODEL, OLLAMA_URL

def ask_ai(prompt):
    print("Sending to Ollama...")

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "prompt": f"You are Jarvis. Reply in 2 short sentences.\nUser: {prompt}",
            "stream": False
        },
        timeout=120
    )

    print("Status:", response.status_code)

    data = response.json()

    print("Response received.")

    return data["response"]