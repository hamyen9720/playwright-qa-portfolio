# Playwright QA Portfolio (Python)

A small test automation project built to practice UI and API testing with Playwright and pytest.
Built as a learning project with AI assistance; I reviewed and ran every test myself.

## What is tested
- **UI** ([SauceDemo](https://www.saucedemo.com), a public demo shop): login (valid, locked-out, wrong password, missing fields), logout, cart, sorting, full checkout flow and checkout validation.
- **API** ([JSONPlaceholder](https://jsonplaceholder.typicode.com), a public demo REST API): GET, POST, PUT, DELETE, filtering, status codes, headers and JSON body checks.

## Tech
Python 3.10+, pytest, pytest-playwright, Page Object Model, parametrized tests, GitHub Actions CI.

## Structure
```
pages/            Page Objects (locators and actions per page)
tests/ui/         UI tests
tests/api/        API tests
conftest.py       shared fixtures (login, API client)
pytest.ini        base URL, browser, screenshot and trace settings
.github/workflows CI pipeline
```

## Run locally
```
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
playwright install chromium
pytest                           # all tests
pytest tests/api                 # API only
pytest -m smoke                  # smoke tests only
pytest --headed                  # watch the browser
```
Failed UI tests save a screenshot and a trace in `test-results/` (open a trace with `playwright show-trace <file>.zip`).
