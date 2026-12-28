from uuid import uuid4

from fastapi.testclient import TestClient

PAYLOAD = {"full_name": "Jane Doe", "email": "jane@example.com", "date_of_birth": "1990-01-01"}


def test_create_and_get_customer(client: TestClient) -> None:
    created = client.post("/api/customers", json=PAYLOAD)
    assert created.status_code == 201
    body = created.json()
    assert body["kyc_status"] == "pending"

    fetched = client.get(f"/api/customers/{body['id']}")
    assert fetched.status_code == 200
    assert fetched.json()["email"] == PAYLOAD["email"]


def test_list_customers(client: TestClient) -> None:
    client.post("/api/customers", json=PAYLOAD)
    resp = client.get("/api/customers")
    assert resp.status_code == 200
    assert len(resp.json()) == 1


def test_update_status(client: TestClient) -> None:
    customer_id = client.post("/api/customers", json=PAYLOAD).json()["id"]
    resp = client.patch(f"/api/customers/{customer_id}/status", json={"kyc_status": "approved"})
    assert resp.status_code == 200
    assert resp.json()["kyc_status"] == "approved"


def test_get_missing_customer_returns_404(client: TestClient) -> None:
    assert client.get(f"/api/customers/{uuid4()}").status_code == 404


def test_invalid_email_rejected(client: TestClient) -> None:
    resp = client.post("/api/customers", json={**PAYLOAD, "email": "not-an-email"})
    assert resp.status_code == 422
