"""Call an Ollama model with a raw HTTP request (no SDK).

Uses the local Ollama server's OpenAI-compatible endpoint. ":cloud" models
are forwarded to Ollama's cloud using your `ollama signin`, so no API key is needed.
"""
import json
import urllib.request

# Prepare request
data = json.dumps(
    {
        "model": "gemma4:cloud",
        "messages": [{"role": "user", "content": "Hi! How's life?"}]
    }
).encode("utf-8")

# Post request
req = urllib.request.Request(
    url="http://localhost:11434/v1/chat/completions",
    data=data,
    headers={"Content-Type": "application/json"}
)

# Parse response
with urllib.request.urlopen(req) as response:
    result = json.loads(response.read())

# Print response
print(result["choices"][0]["message"]["content"])
