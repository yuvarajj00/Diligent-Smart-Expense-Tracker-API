import json
import os

STORAGE_FILE = os.path.join(os.path.dirname(__file__), "..", "expenses.json")


def load() -> list[dict]:
    if not os.path.exists(STORAGE_FILE):
        return []
    with open(STORAGE_FILE, "r") as f:
        content = f.read().strip()
        return json.loads(content) if content else []


def save(expenses: list[dict]):
    with open(STORAGE_FILE, "w") as f:
        json.dump(expenses, f, indent=2)
