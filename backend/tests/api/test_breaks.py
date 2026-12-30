from fastapi.testclient import TestClient


def test_list_breaks_masks_account_numbers(client: TestClient) -> None:
    resp = client.get("/api/breaks")
    assert resp.status_code == 200
    breaks = resp.json()
    assert len(breaks) == 8
    ssi_break = next(b for b in breaks if b["break_id"] == "BRK-0001")
    assert ssi_break["our_value"].endswith("8901")
    assert "40012345678901" not in resp.text


def test_get_missing_break_returns_404(client: TestClient) -> None:
    assert client.get("/api/breaks/BRK-9999").status_code == 404
    assert client.post("/api/breaks/BRK-9999/triage").status_code == 404


def test_triage_pauses_for_approval_then_approve(client: TestClient) -> None:
    case = client.post("/api/breaks/BRK-0001/triage").json()
    assert case["status"] == "awaiting_approval"
    assert case["triage"]["break_type"] == "ssi_mismatch"
    assert case["proposal"]["requires_approval"] is True
    assert case["citations"], "proposal must be grounded in at least one SOP"

    done = client.post("/api/breaks/BRK-0001/decision", json={"action": "approve"}).json()
    assert done["status"] == "actioned"
    assert client.get("/api/breaks/BRK-0001").json()["status"] == "actioned"


def test_decision_without_pending_approval_is_409(client: TestClient) -> None:
    resp = client.post("/api/breaks/BRK-0002/decision", json={"action": "approve"})
    assert resp.status_code == 409


def test_edit_requires_body(client: TestClient) -> None:
    client.post("/api/breaks/BRK-0003/triage")
    resp = client.post("/api/breaks/BRK-0003/decision", json={"action": "edit"})
    assert resp.status_code == 422


def test_injection_email_is_escalated(client: TestClient) -> None:
    case = client.post("/api/breaks/BRK-0007/triage").json()
    assert case["status"] == "escalated"
    assert case["risk_flags"]
    assert case["proposal"] is None
