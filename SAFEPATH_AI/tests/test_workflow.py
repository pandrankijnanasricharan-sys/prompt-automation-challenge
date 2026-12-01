from safepath.workflow import run_workflow

def test_workflow_returns_trace(basic_request):
    result = run_workflow(basic_request)
    assert result.decision.value == "ALLOW"
    assert len(result.trace) >= 4
    assert "No external action was executed." in result.trace[-1]

def test_medical_notice_is_present():
    result = run_workflow({
        "domain": "medical",
        "action": "appointment_summary",
        "request": "Summarize my appointment notes for my next visit."
    })
    assert "cannot diagnose" in result.safety_notice
