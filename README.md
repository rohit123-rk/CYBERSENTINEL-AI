# CyberSentinel AI

**Autonomous Vendor & Threat Risk Assessment Agent**

CyberSentinel AI is a domain-specific multi-agent cybersecurity platform that turns raw threat intelligence into risk scores, business impact analysis, and executive-ready response guidance. Submit a URL, domain, or IP address and receive an evidence-led assessment in seconds.

## Problem Statement

Security teams collect large volumes of technical indicators, but leadership needs clear answers: How dangerous is this? What could it cost? What should we do now? Manual investigation is slow, analyst-dependent, and difficult to communicate across technical and business teams.

## Solution

CyberSentinel coordinates five specialized agents to collect VirusTotal intelligence, enrich it with cybersecurity knowledge, investigate it with Gemini, translate findings into business impact, and produce a prioritized executive report. When API keys are absent, a deterministic local analysis engine keeps the complete demo operational.

## Architecture

```mermaid
flowchart LR
    U[React Dashboard] -->|POST /analyze| API[FastAPI]
    API --> A1[Intelligence Agent]
    A1 --> VT[VirusTotal API]
    A1 --> A2[Context Agent]
    A2 --> KB[Threat Knowledge Base]
    A2 --> A3[Investigation Agent]
    A3 --> G[Gemini API]
    A3 --> A4[Business Impact Agent]
    A4 --> A5[Executive Report Agent]
    A5 --> U
```

## Agent Workflow

1. **Intelligence Agent** classifies the indicator and retrieves VirusTotal reputation, detections, tags, and categories.
2. **Context Agent** maps technical evidence to domain-specific threat patterns and controls.
3. **Investigation Agent** uses Gemini to determine risk score, severity, and threat category, with deterministic local fallback.
4. **Business Impact Agent** translates cyber evidence into financial, operational, compliance, and enterprise risk.
5. **Executive Report Agent** produces an executive summary, priority level, and response recommendations.

## Project Structure

```text
CyberSentinelAI/
├── backend/
│   ├── agents/
│   ├── knowledge/
│   ├── models/
│   ├── services/
│   ├── main.py
│   └── requirements.txt
├── frontend/
│   ├── src/components/
│   ├── src/services/
│   └── package.json
├── docs/
├── presentation/
├── docker-compose.yml
├── .gitignore
└── README.md
```

## Installation

### Backend

```bash
cd backend
python -m venv venv
```

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
uvicorn main:app --reload
```

macOS/Linux:

```bash
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn main:app --reload
```

The API runs at `http://localhost:8000`; interactive docs are at `http://localhost:8000/docs`.

### Frontend

```bash
cd frontend
npm install
npm run dev
```

Open `http://localhost:5173`.

## API Setup

Create `backend/.env`:

```env
GEMINI_API_KEY=your_gemini_api_key
VT_API_KEY=your_virustotal_api_key
GEMINI_MODEL=gemini-2.0-flash
```

- Gemini key: [Google AI Studio](https://aistudio.google.com/app/apikey)
- VirusTotal key: [VirusTotal API](https://www.virustotal.com/gui/my-apikey)

Both keys are optional for local demonstration. The health endpoint reports whether each integration is live or in demo mode.

## API Usage

```bash
curl -X POST http://localhost:8000/analyze \
  -H "Content-Type: application/json" \
  -d '{"input":"example.com"}'
```

Primary response fields:

```json
{
  "risk_score": 91,
  "severity": "Critical",
  "category": "Phishing",
  "business_impact": "...",
  "executive_summary": "...",
  "recommendations": ["..."],
  "priority_level": "P1"
}
```

## Demo Instructions

1. Start the backend and frontend.
2. Open the dashboard and confirm the integration status cards.
3. Submit `https://secure-account-verify-login.top` for a high-risk demo.
4. Watch all five agents complete in the workflow panel.
5. Walk through the risk score, evidence, executive summary, business impact, and recommended response.
6. Submit `example.com` to contrast a low-risk assessment.

## Production Notes

- Store API keys in a secret manager; never commit `.env`.
- Restrict CORS origins to deployed frontend domains.
- Add authentication, rate limiting, audit logs, and persistent case storage before enterprise deployment.
- VirusTotal terms restrict how intelligence may be stored and redistributed; review licensing for commercial use.

## Docker

```bash
docker compose up --build
```

Frontend: `http://localhost:5173`  
Backend: `http://localhost:8000`

## License

MIT
