"""Chat with a Hermes model served by the host's Ollama.

Usage (inside the project container or on the host):
    python code/hermes_chat.py "Your prompt here"

Set OLLAMA_BASE_URL in variables.env to point at the host's Ollama
(e.g. http://172.18.0.1:11434 from the Workbench container network).
"""
import json
import os
import sys

import requests

# Inside the Workbench container, reach the host's Ollama via the relay on
# the workbench bridge gateway; on the host, use localhost.
_IN_CONTAINER = os.path.exists("/.dockerenv") or os.path.isdir("/project/.project")
OLLAMA_BASE_URL = os.environ.get(
    "OLLAMA_BASE_URL",
    "http://172.18.0.1:11434" if _IN_CONTAINER else "http://127.0.0.1:11434",
)
HERMES_MODEL = os.environ.get("HERMES_MODEL", "hermes3:8b")


def chat(prompt, system="You are Hermes, a helpful assistant.", stream=True):
    resp = requests.post(
        f"{OLLAMA_BASE_URL}/api/chat",
        json={
            "model": HERMES_MODEL,
            "messages": [
                {"role": "system", "content": system},
                {"role": "user", "content": prompt},
            ],
            "stream": stream,
        },
        stream=stream,
        timeout=600,
    )
    resp.raise_for_status()
    if not stream:
        return resp.json()["message"]["content"]
    out = []
    for line in resp.iter_lines():
        if not line:
            continue
        chunk = json.loads(line)
        piece = chunk.get("message", {}).get("content", "")
        print(piece, end="", flush=True)
        out.append(piece)
    print()
    return "".join(out)


if __name__ == "__main__":
    chat(" ".join(sys.argv[1:]) or "Introduce yourself in two sentences.")
