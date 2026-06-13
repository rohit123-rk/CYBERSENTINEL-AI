from typing import Literal

from pydantic import BaseModel, Field, field_validator


class AnalyzeRequest(BaseModel):
    input: str = Field(..., min_length=3, max_length=2048)

    @field_validator("input")
    @classmethod
    def normalize_input(cls, value: str) -> str:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("Input cannot be empty")
        return cleaned


class AnalysisResponse(BaseModel):
    input: str
    input_type: Literal["url", "domain", "ip"]
    risk_score: int = Field(..., ge=0, le=100)
    severity: Literal["Low", "Medium", "High", "Critical"]
    category: str
    business_impact: str
    executive_summary: str
    recommendations: list[str]
    priority_level: Literal["P1", "P2", "P3", "P4"]
    confidence: int = Field(..., ge=0, le=100)
    evidence: list[str]
    agent_workflow: list[dict]
    data_source: str
