import json
from pathlib import Path


class ContextAgent:
    name = "Context Agent"

    def __init__(self) -> None:
        path = Path(__file__).resolve().parent.parent / "knowledge" / "threat_knowledge.json"
        self.knowledge = json.loads(path.read_text(encoding="utf-8"))

    def run(self, intelligence: dict) -> dict:
        text = " ".join([
            intelligence["input"],
            *intelligence.get("categories", []),
            *intelligence.get("tags", []),
        ]).lower()
        matches = []
        for category, details in self.knowledge["categories"].items():
            score = sum(indicator in text for indicator in details["indicators"])
            if score:
                matches.append({"category": category, "match_score": score, **details})
        if not matches:
            matches.append({"category": "Benign", "match_score": 0, **self.knowledge["categories"]["Benign"]})
        matches.sort(key=lambda item: item["match_score"], reverse=True)
        return {"matched_threats": matches, "compliance_frameworks": self.knowledge["compliance"]}
