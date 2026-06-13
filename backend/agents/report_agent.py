class ExecutiveReportAgent:
    name = "Executive Report Agent"

    def run(self, intelligence: dict, context: dict, investigation: dict, business_impact: str) -> dict:
        score = investigation["risk_score"]
        priority = "P1" if score >= 80 else "P2" if score >= 60 else "P3" if score >= 30 else "P4"
        controls = context["matched_threats"][0].get("controls", [])
        ai = investigation.get("gemini_result") or {}
        summary = ai.get("executive_summary") or ai.get("Executive Summary")
        recommendations = ai.get("recommendations") or ai.get("Recommendations") or controls
        if isinstance(recommendations, str):
            recommendations = [item.strip(" -") for item in recommendations.split("\n") if item.strip()]
        if not summary:
            detections = intelligence["stats"].get("malicious", 0) + intelligence["stats"].get("suspicious", 0)
            summary = (
                f"CyberSentinel assessed {intelligence['input']} as {investigation['severity'].lower()} risk "
                f"({score}/100), categorized as {investigation['category']}. The assessment is supported by "
                f"{detections} malicious or suspicious engine detections plus contextual threat indicators. "
                f"Response priority is {priority}."
            )
        return {
            "executive_summary": str(summary),
            "recommendations": list(recommendations)[:6],
            "priority_level": str(ai.get("priority_level") or ai.get("Priority Level") or priority).upper(),
            "business_impact": business_impact,
        }
