from contextlib import asynccontextmanager

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from agents import BusinessImpactAgent, ContextAgent, ExecutiveReportAgent, IntelligenceAgent, InvestigationAgent
from models import AnalysisResponse, AnalyzeRequest
from services import GeminiService, VirusTotalService

load_dotenv()

vt_service = VirusTotalService()
gemini_service = GeminiService()
intelligence_agent = IntelligenceAgent(vt_service)
context_agent = ContextAgent()
investigation_agent = InvestigationAgent(gemini_service)
business_agent = BusinessImpactAgent()
report_agent = ExecutiveReportAgent()


@asynccontextmanager
async def lifespan(_: FastAPI):
    yield


app = FastAPI(
    title="CyberSentinel AI API",
    description="Autonomous vendor and threat risk assessment multi-agent API",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root() -> dict:
    return {"name": "CyberSentinel AI", "status": "operational", "docs": "/docs"}


@app.get("/health")
async def health() -> dict:
    return {
        "status": "healthy",
        "virustotal": "configured" if vt_service.configured else "demo-mode",
        "gemini": "configured" if gemini_service.configured else "demo-mode",
    }


@app.post("/analyze", response_model=AnalysisResponse)
async def analyze(request: AnalyzeRequest) -> AnalysisResponse:
    workflow = []
    try:
        intelligence = await intelligence_agent.run(request.input)
        workflow.append({"agent": intelligence_agent.name, "status": "complete", "detail": f"Collected intelligence from {intelligence['source']}"})

        context = context_agent.run(intelligence)
        workflow.append({"agent": context_agent.name, "status": "complete", "detail": f"Matched {context['matched_threats'][0]['category']} context"})

        investigation = await investigation_agent.run(intelligence, context)
        workflow.append({"agent": investigation_agent.name, "status": "complete", "detail": f"Calculated {investigation['risk_score']}/100 risk score"})

        business_impact = business_agent.run(intelligence, context, investigation)
        workflow.append({"agent": business_agent.name, "status": "complete", "detail": "Mapped technical findings to enterprise impact"})

        report = report_agent.run(intelligence, context, investigation, business_impact)
        workflow.append({"agent": report_agent.name, "status": "complete", "detail": f"Generated {report['priority_level']} executive report"})

        stats = intelligence["stats"]
        evidence = [
            f"{stats.get('malicious', 0)} security engines marked the indicator malicious",
            f"{stats.get('suspicious', 0)} security engines marked the indicator suspicious",
            f"Reputation score: {intelligence.get('reputation', 0)}",
            f"Assessment source: {intelligence['source']}",
        ]
        return AnalysisResponse(
            input=intelligence["input"],
            input_type=intelligence["input_type"],
            risk_score=investigation["risk_score"],
            severity=investigation["severity"],
            category=investigation["category"],
            business_impact=report["business_impact"],
            executive_summary=report["executive_summary"],
            recommendations=report["recommendations"],
            priority_level=report["priority_level"] if report["priority_level"] in {"P1", "P2", "P3", "P4"} else "P2",
            confidence=investigation["confidence"],
            evidence=evidence,
            agent_workflow=workflow,
            data_source=intelligence["source"],
        )
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    except RuntimeError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
