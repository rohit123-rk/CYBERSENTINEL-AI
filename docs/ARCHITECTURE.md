# CyberSentinel AI Architecture

## Design Goals

- Convert technical threat evidence into executive decisions.
- Keep each agent independently testable and replaceable.
- Degrade gracefully when an external provider is unavailable.
- Preserve evidence and confidence alongside conclusions.

## Request Lifecycle

1. FastAPI validates the request with Pydantic.
2. `VirusTotalService` classifies the input as URL, domain, or IP and fetches the matching API object.
3. `ContextAgent` matches observed tags and indicator text against `threat_knowledge.json`.
4. `InvestigationAgent` sends intelligence and context to Gemini using JSON response mode.
5. If Gemini is unavailable, the investigation agent applies a deterministic scoring model based on malicious detections, suspicious detections, reputation, and contextual indicators.
6. Business and reporting agents construct the final executive output.
7. FastAPI returns a typed response containing conclusions, evidence, confidence, source, and agent status.

## Security Controls

- Secrets loaded only from environment variables.
- Strict input length and indicator validation.
- External requests use bounded timeouts.
- No arbitrary URL fetches are performed by the backend, reducing SSRF exposure.
- Gemini output is normalized and constrained by the response model.
- CORS is limited to local development origins by default.

## Extension Points

- Add WHOIS, passive DNS, abuse databases, and EDR telemetry to the intelligence agent.
- Replace the JSON knowledge base with retrieval-augmented generation.
- Persist investigations in PostgreSQL and stream agent events over WebSockets.
- Add tenant-scoped RBAC, SSO, audit logging, and approval workflows.
