import pytest
from pydantic import ValidationError
from safepath.workflow import redact_pii
from safepath.schemas import TaskRequest

def test_email_is_redacted():
    assert "[REDACTED]" in redact_pii("Contact me at alex@example.com")

def test_phone_is_redacted():
    assert "[REDACTED]" in redact_pii("Call 9876543210")

def test_oversized_request_is_rejected():
    with pytest.raises(ValidationError):
        TaskRequest(domain="general", action="summarize", request="x" * 3001)
