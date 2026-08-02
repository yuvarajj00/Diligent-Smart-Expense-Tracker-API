# Smart Expense Tracker API

A REST API built with Python and Flask to manage personal expenses, backed by a local JSON file.

## Project Structure

```
Diligent-Task/
├── README.md
├── AI_NOTES.md
├── requirements.txt
├── expenses.json
├── src/
│   ├── __init__.py
│   ├── app.py        # Flask app and routes
│   ├── models.py     # Expense dataclass and validation
│   ├── service.py    # Business logic
│   └── storage.py    # JSON file read/write
└── tests/
    ├── test_routes.py
    └── test_service.py
```

## Installation

```bash
pip install -r requirements.txt
```

## Run the Server

```bash
python src/app.py
```

The API runs at `http://localhost:5000`.

Swagger UI is available at `http://localhost:5000/apidocs`.

## Run Tests

```bash
pytest
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/expenses` | Add an expense |
| GET | `/expenses` | View all expenses |
| GET | `/expenses?category=Food` | Filter by category |
| GET | `/expenses/total` | Total of all expenses |
| GET | `/expenses/total?category=Food` | Total by category |
| DELETE | `/expenses/<id>` | Delete an expense |
| GET | `/expenses/summary/<year>/<month>` | Monthly summary |

## Sample Request

**POST /expenses**
```json
{
  "title": "Lunch",
  "amount": 250,
  "category": "Food",
  "date": "2026-08-01"
}
```

**Response (201)**
```json
{
  "id": "3f2a1b...",
  "title": "Lunch",
  "amount": 250.0,
  "category": "Food",
  "date": "2026-08-01"
}
```

**GET /expenses/summary/2026/8**
```json
{
  "year": 2026,
  "month": 8,
  "total": 550.0,
  "count": 3,
  "by_category": {
    "Food": 500.0,
    "Transport": 50.0
  }
}
```
