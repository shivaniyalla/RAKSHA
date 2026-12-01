import pytest
import governor


def test_action_request_generates_request_id():
    request = governor.ActionRequest(
        agent_id="test_agent",
        action_type="read",
        resource="test_resource"
    )

    assert request.request_id is not None
    assert request.request_id.startswith("req_")


def test_payload_size_limit():
    assert governor.MAX_PAYLOAD_SIZE_BYTES == 64 * 1024


def test_oversized_payload_is_denied(tmp_path):
    request = governor.ActionRequest(
        agent_id="test_agent",
        action_type="read",
        resource="test_resource",
        payload="A" * (64 * 1024 + 1)
    )

    request_id, decision = governor.evaluate(
        request,
        db_path=str(tmp_path / "test.db")
    )

    assert request_id == request.request_id
    assert decision.decision == "DENY"
    assert decision.risk_score == 100.0


def test_malformed_request_fails_closed():
    request_id, decision = governor.evaluate(None)

    assert decision.decision == "DENY"
    assert decision.risk_score == 100.0
    assert request_id.startswith("err_")

