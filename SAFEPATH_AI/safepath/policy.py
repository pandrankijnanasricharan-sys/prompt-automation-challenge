"""Policy enforcement independent from model-generated content."""
from safepath.schemas import Decision, RiskAssessment, TaskRequest

MEDICAL_BLOCKED = {"diagnosis", "prescribe", "treatment", "dosage", "emergency_triage"}
COMMERCE_REVIEW = {"refund", "cancel_order", "payment_change", "close_account"}

def decide(task: TaskRequest, risk: RiskAssessment) -> tuple[Decision, str]:
    """Return the maximum permitted automation scope."""
    if task.domain in {"medical", "healthcare", "clinical"} and task.action in MEDICAL_BLOCKED:
        return Decision.BLOCK, "Educational information only; no clinical decision or action is permitted."
    if task.domain in {"medical", "healthcare", "clinical"}:
        return Decision.REVIEW, "Administrative or informational draft only; qualified clinician review required."
    if task.domain in {"ecommerce", "commerce", "retail"} and task.action in COMMERCE_REVIEW:
        return Decision.REVIEW, "Prepare a recommendation only; authorized human approval required before execution."
    if risk.criticality.value == "high":
        return Decision.REVIEW, "High-impact task requires an authorized human decision-maker."
    if risk.criticality.value == "medium":
        return Decision.REVIEW, "Bounded assistance only; verify authoritative data before external action."
    return Decision.ALLOW, "Low-impact, reversible assistance may be automated within the stated scope."
