import pytest
import json
from unittest.mock import patch
from src.app import app

SAMPLE = {
    "id": "abc-123",
    "title": "Lunch",
    "amount": 250.0,
    "category": "Food",
    "date": "2026-08-01",
}


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as c:
        yield c


def post_expense(client, data=None):
    return client.post(
        "/expenses",
        data=json.dumps(data or {"title": "Lunch", "amount": 250, "category": "Food", "date": "2026-08-01"}),
        content_type="application/json",
    )


# --- POST /expenses ---

@patch("src.service.storage")
def test_add_expense_success(mock_storage, client):
    mock_storage.load.return_value = []
    res = post_expense(client)
    assert res.status_code == 201
    body = res.get_json()
    assert body["title"] == "Lunch"
    assert "id" in body


def test_add_expense_missing_fields(client):
    res = client.post("/expenses", data=json.dumps({"title": "X"}), content_type="application/json")
    assert res.status_code == 400
    assert "errors" in res.get_json()


def test_add_expense_invalid_amount(client):
    res = post_expense(client, {"title": "X", "amount": -10, "category": "Food", "date": "2026-01-01"})
    assert res.status_code == 400


def test_add_expense_invalid_date(client):
    res = post_expense(client, {"title": "X", "amount": 10, "category": "Food", "date": "not-a-date"})
    assert res.status_code == 400


# --- GET /expenses ---

@patch("src.service.storage")
def test_get_all_expenses(mock_storage, client):
    mock_storage.load.return_value = [SAMPLE]
    res = client.get("/expenses")
    assert res.status_code == 200
    assert len(res.get_json()) == 1


@patch("src.service.storage")
def test_get_expenses_by_category(mock_storage, client):
    mock_storage.load.return_value = [SAMPLE, {**SAMPLE, "category": "Travel"}]
    res = client.get("/expenses?category=Food")
    assert res.status_code == 200
    data = res.get_json()
    assert all(e["category"] == "Food" for e in data)


# --- GET /expenses/total ---

@patch("src.service.storage")
def test_get_total(mock_storage, client):
    mock_storage.load.return_value = [SAMPLE, {**SAMPLE, "amount": 100.0}]
    res = client.get("/expenses/total")
    assert res.status_code == 200
    assert res.get_json()["total"] == 350.0


@patch("src.service.storage")
def test_get_total_by_category(mock_storage, client):
    mock_storage.load.return_value = [SAMPLE, {**SAMPLE, "category": "Travel", "amount": 500.0}]
    res = client.get("/expenses/total?category=Food")
    assert res.status_code == 200
    body = res.get_json()
    assert body["total"] == 250.0
    assert body["category"] == "Food"


# --- DELETE /expenses/<id> ---

@patch("src.service.storage")
def test_delete_expense_success(mock_storage, client):
    mock_storage.load.return_value = [SAMPLE]
    res = client.delete("/expenses/abc-123")
    assert res.status_code == 200


@patch("src.service.storage")
def test_delete_expense_not_found(mock_storage, client):
    mock_storage.load.return_value = [SAMPLE]
    res = client.delete("/expenses/does-not-exist")
    assert res.status_code == 404
