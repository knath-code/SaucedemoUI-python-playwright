# Sauce Demo – Playwright / pytest Test Suite

End-to-end UI smoke suite covering **Feature 8 (Login)** and **Feature 9 (Inventory & Cart)** for [saucedemo.com](https://www.saucedemo.com).

## Tech Stack

| Layer | Choice |
|---|---|
| Language | Python 3.11+ |
| Browser automation | [Playwright](https://playwright.dev/python/) |
| Test runner | pytest |
| Reporting | pytest-html |
| Parallelism | pytest-xdist (optional) |

---

## Project Structure

```
saucedemo-tests/
├── conftest.py               # Shared fixtures + failure-capture hook
├── pytest.ini                # pytest / Playwright settings
├── requirements.txt
│
├── pages/                    # Page Object layer
│   ├── base_page.py          # Shared helpers (screenshot, HTML dump, waits)
│   ├── login_page.py         # Login page POM
│   ├── inventory_page.py     # Inventory / product listing POM
│   └── cart_page.py          # Cart page POM
│
├── tests/
│   ├── test_login.py         # Feature 8 – all login scenarios
│   └── test_inventory_cart.py# Feature 9 – inventory & cart scenarios
│
└── utils/
    └── constants.py          # URLs, credentials, expected error text
```

---

## Setup

```bash
# 1. Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

# 2. Install Python dependencies
pip install -r requirements.txt

# 3. Install Playwright browsers (Chromium only is enough)
playwright install chromium
```

---

## Running Tests

```bash
# All tests (headless Chromium)
pytest

# Smoke tests only
pytest -m smoke

# Login tests only
pytest -m login

# Cart tests only
pytest -m cart

# Run headed (watch the browser)
pytest --headed

# Run with Firefox
pytest --browser firefox

# Run in parallel (4 workers)
pytest -n 4

# Run a single test file
pytest tests/test_login.py -v
```

Reports are written to `reports/report.html`.  
Screenshots and HTML dumps on failure land in `reports/artifacts/`.

---

## Design Decisions

### Page Object Model
Every page inherits from `BasePage`, which holds shared helpers (explicit waits, screenshot, HTML dump).  
Locators use `data-test` attributes wherever Sauce Demo exposes them – these are far more stable than CSS class names.

### Explicit waits only
All waits use Playwright's built-in `expect(...).to_be_visible()` or `page.wait_for_url()`.  
There are **zero `time.sleep()` calls** in the codebase.

### Failure artefacts
`conftest.py` registers a `pytest_runtest_makereport` hook. When a test fails it automatically:
1. Saves a **full-page PNG screenshot** to `reports/artifacts/<test_id>.png`
2. Saves an **HTML dump** to `reports/artifacts/<test_id>.html`

Both are attached to the HTML report via `pytest-html` extras.

### Resilient locators
Preference order:
1. `data-test` attribute (Sauce Demo's own test hooks) – most resilient
2. Semantic role + accessible name
3. CSS class (last resort, only for structural containers)

---

## Test Scenarios Coverage

### Feature 8 – Login

| Scenario | Test |
|---|---|
| Successful login with valid credentials | `test_successful_login_redirects_to_inventory` |
| Login with invalid credentials | `test_login_invalid_credentials_shows_error` |
| Login with empty fields (no username) | `test_login_empty_username_shows_validation_error` |
| Login with empty fields (no password) | `test_login_empty_password_shows_validation_error` |
| Locked user login attempt | `test_locked_user_login_shows_locked_error` |

### Feature 9 – Inventory & Cart

| Scenario | Test |
|---|---|
| Verify product listing | `test_inventory_page_displays_products` |
| Add product to cart | `test_add_product_increases_cart_count` |
| Remove product from cart | `test_remove_product_updates_cart` |
| Cart persistence on refresh | `test_cart_persists_after_page_refresh` |
| Happy-path smoke (login → add → verify) | `test_happy_path_login_add_to_cart_and_verify` |
