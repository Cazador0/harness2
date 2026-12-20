"""Optional OpenAI-compatible chat client (stdlib only).

Configure with H2_LLM_BASE_URL (e.g. https://api.openai.com/v1 or a local
server), H2_LLM_MODEL and, if the server needs one, H2_LLM_API_KEY.
"""

from __future__ import annotations

import json
import os
import re
import urllib.request
from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class LLMClient:
    base_url: str
    model: str
    api_key: str = ""
    timeout: float = 120.0

    @classmethod
    def from_env(cls) -> LLMClient | None:
        base = os.environ.get("H2_LLM_BASE_URL", "").strip()
        model = os.environ.get("H2_LLM_MODEL", "").strip()
        if not base or not model:
            return None
        return cls(base.rstrip("/"), model, os.environ.get("H2_LLM_API_KEY", ""))

    def chat(self, system: str, user: str) -> str:
        body = json.dumps(
            {
                "model": self.model,
                "temperature": 0,
                "messages": [
                    {"role": "system", "content": system},
                    {"role": "user", "content": user},
                ],
            }
        ).encode()
        headers = {"Content-Type": "application/json"}
        if self.api_key:
            headers["Authorization"] = f"Bearer {self.api_key}"
        req = urllib.request.Request(
            f"{self.base_url}/chat/completions", data=body, headers=headers, method="POST"
        )
        with urllib.request.urlopen(req, timeout=self.timeout) as resp:
            data = json.loads(resp.read().decode())
        return data["choices"][0]["message"]["content"]

    def chat_json(self, system: str, user: str) -> dict[str, Any]:
        text = self.chat(system, user)
        match = re.search(r"\{.*\}", text, re.DOTALL)
        if not match:
            raise ValueError(f"model reply had no JSON object: {text[:200]!r}")
        return json.loads(match.group(0))
