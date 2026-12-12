import config
import requests

def ask_ollama(message):
    try:
        response = requests.post(
            config.OLLAMA_BASE_URL + "/api/chat",
            json = {
                "model": config.OLLAMA_MODEL,
                "messages": [
                    {"role": "system", "content": config.SYSTEM_PROMPT},
                    {"role": "user", "content": message}
                ],
                "stream": False
            },
            timeout=120
        )
    except requests.exceptions.ConnectionError:
        raise RuntimeError(
            "Could not reach Ollama."
        )
    response.raise_for_status()
    return response.json()["message"]["content"]