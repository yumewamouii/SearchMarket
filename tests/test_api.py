import uuid

import pytest
from fastapi.testclient import TestClient

from searchmarket.api import dependencies
from searchmarket.app import app


@pytest.fixture(scope="module")
def client():
    if hasattr(dependencies.get_container, "cache_clear"):
        dependencies.get_container.cache_clear()
    return TestClient(app)


@pytest.fixture(scope="module")
def registered_service_id(client):
    payload = {
        "name": "ML сервис",
        "description": "desc",
        "category": "analytics",
        "sources": ["flamp-msk"],
        "tags": ["ml"],
    }
    response = client.post("/api/v1/services", json=payload)
    response.raise_for_status()
    return response.json()["id"]


def test_root_and_health(client):
    assert client.get("/").json()["message"] == "SearchMarket API"
    assert client.get("/health").status_code == 200


def test_service_listing_and_get(client, registered_service_id):
    listing = client.get("/api/v1/services").json()
    assert listing
    detail = client.get(f"/api/v1/services/{registered_service_id}")
    assert detail.status_code == 200


def test_service_get_not_found(client):
    resp = client.get(f"/api/v1/services/{uuid.uuid4()}")
    assert resp.status_code == 404


def test_service_get_invalid_uuid(client):
    resp = client.get("/api/v1/services/not-a-uuid")
    assert resp.status_code == 400


def test_sources_endpoint(client):
    resp = client.get("/api/v1/sources")
    assert resp.status_code == 200
    assert isinstance(resp.json(), list)


def test_review_aggregate_success_and_not_found(client, registered_service_id):
    ok = client.post("/api/v1/reviews/aggregate", json={"service_id": registered_service_id})
    assert ok.status_code == 200
    missing = client.post("/api/v1/reviews/aggregate", json={"service_id": str(uuid.uuid4())})
    assert missing.status_code == 404


def test_user_issue_and_register(client):
    issued = client.post("/api/v1/users/issue-id", json={"client_label": "tester"})
    client_id = issued.json()["client_id"]
    conflict = client.post("/api/v1/users/register", json={"client_id": client_id})
    assert conflict.status_code == 409
    success = client.post("/api/v1/users/register", json={"client_id": "brand-new"})
    assert success.status_code == 200
