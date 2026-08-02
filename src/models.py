from dataclasses import dataclass, field
from datetime import date as date_type
import uuid


@dataclass
class Expense:
    title: str
    amount: float
    category: str
    date: str
    id: str = field(default_factory=lambda: str(uuid.uuid4()))

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "title": self.title,
            "amount": self.amount,
            "category": self.category,
            "date": self.date,
        }

    @staticmethod
    def validate(data: dict):
        errors = []
        for field_name in ("title", "amount", "category", "date"):
            if field_name not in data:
                errors.append(f"'{field_name}' is required")
        if "amount" in data:
            try:
                if float(data["amount"]) <= 0:
                    errors.append("'amount' must be a positive number")
            except (TypeError, ValueError):
                errors.append("'amount' must be a number")
        if "date" in data:
            try:
                date_type.fromisoformat(data["date"])
            except ValueError:
                errors.append("'date' must be in YYYY-MM-DD format")
        return errors
