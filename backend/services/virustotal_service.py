import base64
import ipaddress
import os
from urllib.parse import urlparse

import httpx


class VirusTotalService:
    BASE_URL = "https://www.virustotal.com/api/v3"

    def __init__(self) -> None:
        self.api_key = os.getenv("VT_API_KEY", "").strip()

    @property
    def configured(self) -> bool:
        return bool(self.api_key)

    @staticmethod
    def classify(value: str) -> tuple[str, str]:
        candidate = value.strip()
        try:
            ipaddress.ip_address(candidate)
            return "ip", candidate
        except ValueError:
            pass

        if candidate.lower().startswith(("http://", "https://")):
            parsed = urlparse(candidate)
            if not parsed.hostname:
                raise ValueError("The URL does not contain a valid hostname")
            return "url", candidate

        domain = candidate.rstrip(".").lower()
        if "." not in domain or " " in domain or "/" in domain:
            raise ValueError("Enter a valid URL, domain, or IP address")
        return "domain", domain

    async def lookup(self, value: str) -> dict:
        input_type, normalized = self.classify(value)
        if not self.configured:
            return self._demo_intelligence(normalized, input_type)

        object_id = self._object_id(normalized, input_type)
        endpoint = {"url": "urls", "domain": "domains", "ip": "ip_addresses"}[input_type]
        headers = {"x-apikey": self.api_key, "accept": "application/json"}

        try:
            async with httpx.AsyncClient(timeout=20.0) as client:
                response = await client.get(f"{self.BASE_URL}/{endpoint}/{object_id}", headers=headers)
                response.raise_for_status()
                payload = response.json().get("data", {})
            attributes = payload.get("attributes", {})
            stats = attributes.get("last_analysis_stats", {})
            return {
                "input": normalized,
                "input_type": input_type,
                "source": "VirusTotal",
                "stats": {
                    "malicious": int(stats.get("malicious", 0)),
                    "suspicious": int(stats.get("suspicious", 0)),
                    "harmless": int(stats.get("harmless", 0)),
                    "undetected": int(stats.get("undetected", 0)),
                },
                "reputation": int(attributes.get("reputation", 0) or 0),
                "categories": list((attributes.get("categories") or {}).values()),
                "tags": attributes.get("tags", []),
                "last_analysis_date": attributes.get("last_analysis_date"),
            }
        except httpx.HTTPStatusError as exc:
            status = exc.response.status_code
            if status == 404:
                result = self._demo_intelligence(normalized, input_type)
                result["source"] = "VirusTotal (no record; heuristic enrichment)"
                return result
            raise RuntimeError(f"VirusTotal request failed with status {status}") from exc
        except httpx.HTTPError as exc:
            raise RuntimeError("VirusTotal is temporarily unavailable") from exc

    @staticmethod
    def _object_id(value: str, input_type: str) -> str:
        if input_type == "url":
            return base64.urlsafe_b64encode(value.encode()).decode().strip("=")
        return value

    @staticmethod
    def _demo_intelligence(value: str, input_type: str) -> dict:
        lowered = value.lower()
        suspicious_terms = ("login", "verify", "secure", "wallet", "bonus", "gift", "update", "download")
        hits = sum(term in lowered for term in suspicious_terms)
        risky_tld = lowered.endswith((".zip", ".top", ".click", ".work", ".xyz"))
        insecure_url = input_type == "url" and lowered.startswith("http://")
        malicious = min(12, hits * 2 + int(risky_tld) * 3)
        suspicious = min(8, hits + int(insecure_url) + int(risky_tld))
        return {
            "input": value,
            "input_type": input_type,
            "source": "Local demo intelligence",
            "stats": {"malicious": malicious, "suspicious": suspicious, "harmless": 0, "undetected": 70},
            "reputation": -(hits * 10 + int(risky_tld) * 20),
            "categories": [],
            "tags": [term for term in suspicious_terms if term in lowered],
            "last_analysis_date": None,
        }
