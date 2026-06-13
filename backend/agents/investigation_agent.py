from services.gemini_service import GeminiService


class InvestigationAgent:
    name = "Investigation Agent"

    def __init__(self, gemini: GeminiService) -> None:
        self.gemini = gemini

    async def run(self, intelligence: dict, context: dict) -> dict:
        ai_result = await self.gemini.analyze(intelligence, context)
        if ai_result:
            return self._normalize(ai_result, intelligence, context, ai_generated=True)
        return self._heuristic_analysis(intelligence, context)

    def _heuristic_analysis(self, intelligence: dict, context: dict) -> dict:
        stats = intelligence["stats"]
        malicious = stats.get("malicious", 0)
        suspicious = stats.get("suspicious", 0)
        reputation = intelligence.get("reputation", 0)
        context_score = context["matched_threats"][0]["match_score"]
        risk = min(100, malicious * 12 + suspicious * 6 + max(0, -reputation) // 2 + context_score * 8)
        if malicious == 0 and suspicious == 0 and risk < 15:
            risk = 8
        severity = "Critical" if risk >= 80 else "High" if risk >= 60 else "Medium" if risk >= 30 else "Low"
        category = context["matched_threats"][0]["category"]
        if category == "Benign" and (malicious or suspicious):
            category = "Suspicious Infrastructure"
        confidence = min(98, 55 + malicious * 4 + suspicious * 2 + context_score * 5)
        return {
            "risk_score": risk,
            "severity": severity,
            "category": category,
            "confidence": confidence,
            "ai_generated": False,
        }

    @staticmethod
    def _normalize(result: dict, intelligence: dict, context: dict, ai_generated: bool) -> dict:
        raw_score = result.get("risk_score", result.get("Risk Score", 50))
        try:
            score = max(0, min(100, int(raw_score)))
        except (TypeError, ValueError):
            score = 50
        severity = str(result.get("severity", result.get("Severity", "Medium"))).title()
        if severity not in {"Low", "Medium", "High", "Critical"}:
            severity = "Critical" if score >= 80 else "High" if score >= 60 else "Medium" if score >= 30 else "Low"
        return {
            "risk_score": score,
            "severity": severity,
            "category": str(result.get("category", result.get("Threat Category", context["matched_threats"][0]["category"]))),
            "confidence": min(98, 70 + intelligence["stats"].get("malicious", 0) * 2),
            "ai_generated": ai_generated,
            "gemini_result": result,
        }
