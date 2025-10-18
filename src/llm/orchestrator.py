import os
import json
import requests

class Orchestrator:
    def __init__(self):
        self.openai_key = os.getenv("OPENAI_API_KEY")

    def _safety_check(self, prompt):
        disallowed = ["harm", "kill", "weapon", "illegal"]
        low = prompt.lower()
        for term in disallowed:
            if term in low:
                return False, f"Blocked: contains '{term}'"
        return True, "ok"

    def safe_query(self, prompt, context=None):
        ok, msg = self._safety_check(prompt)
        if not ok:
            return msg
        if self.openai_key:
            try:
                headers = {"Authorization": f"Bearer {self.openai_key}", "Content-Type": "application/json"}
                data = {"model":"gpt-4o-mini","messages":[{"role":"user","content":prompt}]}
                r = requests.post("https://api.openai.com/v1/chat/completions", headers=headers, json=data, timeout=10)
                if r.ok:
                    return r.json()["choices"][0]["message"]["content"]
            except Exception as e:
                return f"LLM call failed: {e}"
        if context:
            return "[local-fallback] Context summary: " + json.dumps(context, default=str)[:300]
        return "[local-fallback] No API key and no context."
