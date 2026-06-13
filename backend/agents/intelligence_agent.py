from services.virustotal_service import VirusTotalService


class IntelligenceAgent:
    name = "Intelligence Agent"

    def __init__(self, service: VirusTotalService) -> None:
        self.service = service

    async def run(self, value: str) -> dict:
        return await self.service.lookup(value)
