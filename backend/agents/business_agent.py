class BusinessImpactAgent:
    name = "Business Impact Agent"

    def run(self, intelligence: dict, context: dict, investigation: dict) -> str:
        category = investigation["category"]
        severity = investigation["severity"]
        threats = context["matched_threats"][0]
        risks = ", ".join(threats.get("business_risks", ["security exposure"]))
        if investigation.get("gemini_result"):
            ai_impact = investigation["gemini_result"].get("business_impact") or investigation["gemini_result"].get("Business Impact")
            if ai_impact:
                return str(ai_impact)
        return (
            f"{severity} business exposure associated with {category}. Potential financial impact includes incident response, "
            f"recovery costs, fraud, and contractual penalties. Operational impact may include {risks}. Compliance exposure "
            "may trigger access-control, incident-response, privacy, and customer-notification obligations. Leadership should "
            "treat the indicator as a material cyber risk until containment and validation are complete."
        )
