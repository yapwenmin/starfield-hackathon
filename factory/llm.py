"""Model access. Any OpenAI-compatible endpoint works (OpenRouter, Together, Ollama, vLLM, LM Studio)."""
import json
import os
import urllib.request


class LLM:
    def __init__(self, model=None, base_url=None, api_key=None):
        self.model = model or os.environ.get("FACTORY_MODEL", "")
        self.base_url = (base_url or os.environ.get("FACTORY_BASE_URL", "http://localhost:11434/v1")).rstrip("/")
        self.api_key = api_key or os.environ.get("FACTORY_API_KEY", "none")

    def chat(self, system, user):
        body = json.dumps({"model": self.model, "temperature": 0.2,
                           "messages": [{"role": "system", "content": system},
                                        {"role": "user", "content": user}]}).encode()
        req = urllib.request.Request(self.base_url + "/chat/completions", body,
                                     {"Content-Type": "application/json",
                                      "Authorization": "Bearer " + self.api_key})
        with urllib.request.urlopen(req, timeout=300) as r:
            return json.load(r)["choices"][0]["message"]["content"]


class ScriptedLLM:
    """Offline stand-in for testing the loop. Replies come from a list of strings or callables."""

    def __init__(self, replies):
        self.replies = list(replies)

    def chat(self, system, user):
        r = self.replies.pop(0)
        return r(system, user) if callable(r) else r
