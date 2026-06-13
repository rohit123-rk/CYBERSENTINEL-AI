# API Reference

## `GET /health`

Returns API health and integration mode.

## `POST /analyze`

Request:

```json
{ "input": "example.com" }
```

Accepted inputs are full HTTP/HTTPS URLs, domains, and IPv4/IPv6 addresses.

Response includes:

- `risk_score`: integer from 0 to 100
- `severity`: Low, Medium, High, or Critical
- `category`: contextual threat classification
- `business_impact`: executive impact narrative
- `executive_summary`: concise decision brief
- `recommendations`: prioritized actions
- `priority_level`: P1 through P4
- `confidence`: assessment confidence percentage
- `evidence`: key supporting facts
- `agent_workflow`: execution trace for all five agents
- `data_source`: live or fallback intelligence source

Validation errors return HTTP 422. Upstream service failures return HTTP 503.
