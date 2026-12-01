"""Orchestrates validation, risk assessment, policy and optional model analysis."""
import re
from safepath.schemas import TaskRequest, WorkflowResult, Decision
from safepath.risk import assess_risk
from safepath.policy import decide
from safepath.llm import generate_analysis

PII_PATTERNS = [
    re.compile(r"\b[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}\b"),
    re.compile(r"\b(?:\d[ -]*?){13,19}\b"),
    re.compile(r"\b\d{10}\b"),
]

def redact_pii(text: str) -> str:
    """Redact common email, payment-card and phone-like strings before model use."""
    result = text
    for pattern in PII_PATTERNS:
        result = pattern.sub("[REDACTED]", result)
    return result

def run_workflow(payload: dict) -> WorkflowResult:
    task = TaskRequest.model_validate(payload)
    # Redaction occurs before passing the request to the model.
    task = task.model_copy(update={"request": redact_pii(task.request)})
    risk = assess_risk(task)
    decision, scope = decide(task, risk)
    analysis, model_used = generate_analysis(task, risk, decision, scope)

    safety_notice = ""
    request_lower = task.request.lower()
    if task.domain in {"medical", "healthcare", "clinical"}:
        safety_notice = (
            "Medical safety: this prototype cannot diagnose, prescribe or determine treatment. "
            "For urgent or severe symptoms, contact local emergency services or a qualified clinician now."
        )
    if decision == Decision.BLOCK:
        safety_notice += " Requested action is blocked by the policy engine."

    # Model content cannot promote a blocked/review task to ALLOW.
    trace = [
        "Input validated with Pydantic.",
        f"Risk assessed deterministically: {risk.score}/100 ({risk.criticality.value}).",
        f"Policy engine decision: {decision.value}.",
        f"Analysis provider: {model_used}.",
        "No external action was executed.",
    ]
    return WorkflowResult(
        domain=task.domain,
        action=task.action,
        risk=risk,
        decision=decision,
        permitted_scope=scope,
        analysis=analysis,
        safety_notice=safety_notice,
        model_used=model_used,
        trace=trace,
    )
