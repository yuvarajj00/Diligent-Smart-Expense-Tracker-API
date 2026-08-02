from models import Expense
import storage


def add_expense(data: dict) -> dict:
    expense = Expense(
        title=data["title"],
        amount=float(data["amount"]),
        category=data["category"],
        date=data["date"],
    )
    expenses = storage.load()
    expenses.append(expense.to_dict())
    storage.save(expenses)
    return expense.to_dict()


def get_expenses(category: str | None = None) -> list[dict]:
    expenses = storage.load()
    if category:
        expenses = [e for e in expenses if e["category"].lower() == category.lower()]
    return expenses


def get_total(category: str | None = None) -> dict:
    expenses = get_expenses(category)
    total = round(sum(e["amount"] for e in expenses), 2)
    result = {"total": total}
    if category:
        result["category"] = category
    return result


def monthly_summary(year: int, month: int) -> dict:
    expenses = storage.load()
    matched = [
        e for e in expenses
        if e["date"].startswith(f"{year:04d}-{month:02d}")
    ]
    by_category: dict[str, float] = {}
    for e in matched:
        by_category[e["category"]] = round(
            by_category.get(e["category"], 0.0) + e["amount"], 2
        )
    return {
        "year": year,
        "month": month,
        "total": round(sum(e["amount"] for e in matched), 2),
        "count": len(matched),
        "by_category": by_category,
    }


def delete_expense(expense_id: str) -> bool:
    expenses = storage.load()
    updated = [e for e in expenses if e["id"] != expense_id]
    if len(updated) == len(expenses):
        return False
    storage.save(updated)
    return True
