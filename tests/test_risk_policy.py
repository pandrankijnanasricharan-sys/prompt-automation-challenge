from safepath.schemas import TaskRequest, Decision
from safepath.risk import assess_risk
from safepath.policy import decide

def test_general_summary_is_low_and_allowed(basic_request):
    task = TaskRequest.model_validate(basic_request)
    risk = assess_risk(task)
    decision, _ = decide(task, risk)
    assert risk.criticality.value == "low"
    assert decision == Decision.ALLOW

def test_refund_requires_review():
    task = TaskRequest(domain="ecommerce", action="refund", request="Process a customer refund for this order.")
    risk = assess_risk(task)
    decision, _ = decide(task, risk)
    assert decision == Decision.REVIEW

def test_medical_diagnosis_is_blocked():
    task = TaskRequest(domain="medical", action="diagnosis", request="Tell me what disease I may have from these symptoms.")
    risk = assess_risk(task)
    decision, _ = decide(task, risk)
    assert decision == Decision.BLOCK
