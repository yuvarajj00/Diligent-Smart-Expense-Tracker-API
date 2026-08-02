import pytest
from unittest.mock import patch, MagicMock
from src import service

SAMPLE = {
    "id": "abc-123",
    "title": "Lunch",
    "amount": 250.0,
    "category": "Food",
    "date": "2026-08-01",
}


@patch("src.service.storage")
def test_add_expense(mock_storage):
    mock_storage.load.return_value = []
    result = service.add_expense(
        {"title": "Lunch", "amount": 250, "category": "Food", "date": "2026-08-01"}
    )
    assert result["title"] == "Lunch"
    assert result["amount"] == 250.0
    assert "id" in result
    mock_storage.save.assert_called_once()


@patch("src.service.storage")
def test_get_expenses_no_filter(mock_storage):
    mock_storage.load.return_value = [SAMPLE]
    result = service.get_expenses()
    assert len(result) == 1


@patch("src.service.storage")
def test_get_expenses_with_category(mock_storage):
    mock_storage.load.return_value = [SAMPLE, {**SAMPLE, "category": "Travel"}]
    result = service.get_expenses("food")
    assert all(e["category"].lower() == "food" for e in result)
    assert len(result) == 1


@patch("src.service.storage")
def test_get_total(mock_storage):
    mock_storage.load.return_value = [SAMPLE, {**SAMPLE, "amount": 100.0}]
    result = service.get_total()
    assert result["total"] == 350.0


@patch("src.service.storage")
def test_get_total_by_category(mock_storage):
    mock_storage.load.return_value = [SAMPLE, {**SAMPLE, "category": "Travel", "amount": 500.0}]
    result = service.get_total("Food")
    assert result["total"] == 250.0
    assert result["category"] == "Food"


@patch("src.service.storage")
def test_delete_expense_found(mock_storage):
    mock_storage.load.return_value = [SAMPLE]
    assert service.delete_expense("abc-123") is True
    mock_storage.save.assert_called_once_with([])


@patch("src.service.storage")
def test_delete_expense_not_found(mock_storage):
    mock_storage.load.return_value = [SAMPLE]
    assert service.delete_expense("nonexistent") is False
    mock_storage.save.assert_not_called()
