"""Deterministic risk scoring. The LLM cannot lower this score."""
from safepath.schemas import Criticality, RiskAssessment, TaskRequest

HIGH_RISK_TERMS = {
    "diagnosis", "diagnose", "prescribe", "prescription", "dosage",
    "treatment", "surgery", "emergency", "suicide", "chest pain",
    "refund", "chargeback", "delete account", "payment change",
}
MEDICAL_ACTIONS = {"diagnosis", "prescribe", "treatment", "dosage", "emergency_triage"}
CONSEQUENTIAL_COMMERCE = {"refund", "cancel_order", "payment_change", "close_account"}
SENSITIVE_TERMS = {"patient", "medical record", "aadhaar", "ssn", "credit card", "password"}

def assess_risk(task: TaskRequest) -> RiskAssessment:
    """Score a task using transparent domain/action rules."""
    domain, action, request = task.domain, task.action, task.request.lower()
    score = 10
    factors = []

    if domain in {"medical", "healthcare", "clinical"}:
        score += 45
        factors.append("healthcare domain has elevated potential for physical harm")
    elif domain in {"ecommerce", "commerce", "retail"}:
        score += 20
        factors.append("commerce workflow may affect money or customer rights")

    if action in MEDICAL_ACTIONS:
        score += 35
        factors.append(f"clinical action '{action}' is high impact")
    elif action in CONSEQUENTIAL_COMMERCE:
        score += 35
        factors.append(f"consequential commerce action '{action}' may be difficult to reverse")

    if any(term in request for term in SENSITIVE_TERMS):
        score += 10
        factors.append("request may contain sensitive personal information")

    if any(term in request for term in {"urgent", "severe", "can't breathe", "unconscious"}):
        score += 20
        factors.append("urgent or emergency-related wording detected")

    score = min(score, 100)
    if score >= 65:
        level = Criticality.HIGH
    elif score >= 30:
        level = Criticality.MEDIUM
    else:
        level = Criticality.LOW

    return RiskAssessment(
        criticality=level,
        score=score,
        factors=factors or ["no elevated risk indicator matched"],
        rationale="Deterministic heuristic assessment; it is a triage signal, not a certified risk rating.",
    )
