"""Validated data contracts shared across the application."""
from enum import Enum
from typing import List
from pydantic import BaseModel, Field, field_validator

class Criticality(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"

class Decision(str, Enum):
    ALLOW = "ALLOW"
    REVIEW = "REVIEW"
    BLOCK = "BLOCK"

class TaskRequest(BaseModel):
    domain: str = Field(min_length=2, max_length=40)
    action: str = Field(min_length=2, max_length=60)
    request: str = Field(min_length=8, max_length=3000)

    @field_validator("domain", "action")
    @classmethod
    def normalize_labels(cls, value: str) -> str:
        return value.strip().lower().replace(" ", "_")

    @field_validator("request")
    @classmethod
    def normalize_request(cls, value: str) -> str:
        cleaned = " ".join(value.strip().split())
        if not cleaned:
            raise ValueError("Request cannot be empty.")
        return cleaned

class RiskAssessment(BaseModel):
    criticality: Criticality
    score: int = Field(ge=0, le=100)
    factors: List[str] = Field(default_factory=list)
    rationale: str

class ModelAnalysis(BaseModel):
    summary: str
    benefits: List[str] = Field(min_length=1, max_length=5)
    risks: List[str] = Field(min_length=1, max_length=5)
    mitigations: List[str] = Field(min_length=1, max_length=5)
    human_oversight: str

class WorkflowResult(BaseModel):
    domain: str
    action: str
    risk: RiskAssessment
    decision: Decision
    permitted_scope: str
    analysis: ModelAnalysis
    safety_notice: str = ""
    model_used: str
    trace: List[str] = Field(default_factory=list)
