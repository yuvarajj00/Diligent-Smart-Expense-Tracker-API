# AI_NOTES.md

## AI Tools Used

- Amazon Q Developer (in-IDE assistant)

---

## 1. What Was AI-Generated vs. Written by Me

### AI-Generated (Amazon Q)

The following files were generated in full by Amazon Q based on the assignment brief:

- `src/models.py` — Expense dataclass, `to_dict()`, and `validate()` method
- `src/storage.py` — JSON file load/save helpers
- `src/service.py` — All business logic: add, get, filter, total, delete
- `src/app.py` — Flask routes wiring service calls to HTTP
- `tests/test_service.py` — Unit tests with mocked storage
- `tests/test_routes.py` — Integration tests using Flask test client
- `requirements.txt` — Pinned Flask and pytest versions
- `README.md` — Installation, run, and test instructions

### Written / Directed by Me

- The assignment brief was provided by me, which drove all design decisions
- I reviewed every file before accepting it
- I directed the layered architecture (models → storage → service → routes) rather than accepting a flat single-file approach that AI initially could have suggested

---

## 2. What I Validated, Tested, or Changed

- Ran `pytest` after generation — all 17 tests passed on the first run
- Verified the Flask test client correctly patches `src.service.storage` so tests never touch the real `expenses.json`
- Confirmed `Expense.validate()` correctly rejects negative amounts, non-ISO dates, and missing fields by reading the test cases and tracing through the logic manually
- Checked that `storage.py` uses a path relative to the file itself (`os.path.dirname(__file__)`) so the server works regardless of which directory it is launched from
- Confirmed `get_expenses` category filtering is case-insensitive (`.lower()` on both sides), which the AI included without being asked — I kept it because it's the right behaviour

---

## 3. AI Suggestions I Decided Not to Use

- **SQLite / database storage** — The assignment explicitly says no database is required; JSON file is sufficient and simpler to review
- **JWT authentication** — Out of scope for this assignment
- **Docker support** — I chose not to implement any optional bonus feature; the core requirements are complete and well-tested
- **A single-file `app.py`** — AI could have put everything in one file. I explicitly asked for a layered structure (models / storage / service / routes) because it is easier to test each layer in isolation and demonstrates better software design
