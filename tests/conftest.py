import pytest

@pytest.fixture
def basic_request():
    return {"domain": "general", "action": "summarize", "request": "Summarize this meeting agenda for the team."}
