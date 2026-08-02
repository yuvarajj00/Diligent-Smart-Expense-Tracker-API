import pytest
import json
from unittest.mock import patch
from app import app
import service

EXPENSES = [
    {"id": "1", "title": "Lunch", "amount": 200.0, "category": "Food", "date": "2026-08-01"},
    {"id": "2", "title": "Bus", "amount": 50.0, "category": "Transport", "date": "2026-08-15"},
    {"id": "3", "title": "Dinner", "amount": 300.0, "category": "Food", "date": "2026-08-20"},
    {"id": "4", "title": "Flight", "amount": 1000.0, "category": "Travel", "date": "2026-09-01"},
]


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as c:
        yield c


@patch("service.storage")
def test_monthly_summary_totals(mock_storage):
    mock_storage.load.return_value = EXPENSES
    result = service.monthly_summary(2026, 8)
    assert result["year"] == 2026
    assert result["month"] == 8
    assert result["total"] == 550.0
    assert result["count"] == 3
    assert result["by_category"]["Food"] == 500.0
    assert result["by_category"]["Transport"] == 50.0


@patch("service.storage")
def test_monthly_summary_empty(mock_storage):
    mock_storage.load.return_value = EXPENSES
    result = service.monthly_summary(2026, 7)
    assert result["total"] == 0.0
    assert result["count"] == 0
    assert result["by_category"] == {}


@patch("service.storage")
def test_monthly_summary_excludes_other_months(mock_storage):
    mock_storage.load.return_value = EXPENSES
    result = service.monthly_summary(2026, 9)
    assert result["count"] == 1
    assert result["total"] == 1000.0


@patch("service.storage")
def test_monthly_summary_route(mock_storage, client):
    mock_storage.load.return_value = EXPENSES
    res = client.get("/expenses/summary/2026/8")
    assert res.status_code == 200
    body = res.get_json()
    assert body["total"] == 550.0
    assert body["count"] == 3


def test_monthly_summary_invalid_month(client):
    res = client.get("/expenses/summary/2026/13")
    assert res.status_code == 400
