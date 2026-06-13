import json
import os

import httpx


SYSTEM_PROMPT = """You are a Senior SOC Analyst and Enterprise Cybersecurity Consultant.

Analyze the provided VirusTotal intelligence and contextual threat knowledge.

Generate:

1. Risk Score
2. Severity
3. Threat Category
4. Executive Summary
5. Business Impact
6. Recommendations
7. Priority Level

Return JSON only."""


class GeminiService:
    def __init__(self) -> None:
        self.api_key = os.getenv("GEMINI_API_KEY", "").strip()
        self.model = os.getenv("GEMINI_MODEL", "gemini-2.0-flash").strip()

    @property
    def configured(self) -> bool:
        return bool(self.api_key)

    async def analyze(self, intelligence: dict, context: dict) -> dict | None:
        if not self.configured:
            return None

        url = f"https://generativelanguage.googleapis.com/v1beta/models/{self.model}:generateContent"
        prompt = f"{SYSTEM_PROMPT}\n\nINPUT DATA:\n{json.dumps({'intelligence': intelligence, 'context': context})}"
        body = {
            "contents": [{"parts": [{"text": prompt}]}],
            "generationConfig": {"responseMimeType": "application/json", "temperature": 0.2},
        }
        try:
            async with httpx.AsyncClient(timeout=30.0) as client:
                response = await client.post(url, params={"key": self.api_key}, json=body)
                response.raise_for_status()
            text = response.json()["candidates"][0]["content"]["parts"][0]["text"]
            return json.loads(text)
        except (httpx.HTTPError, KeyError, IndexError, json.JSONDecodeError):
            return None
