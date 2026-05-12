# TikTok E-commerce QA Automation Interview Demo

This repository is a compact automation framework you can discuss in a coding
interview for a Tech Lead, Quality Assurance Engineering role.

It shows:

- Python 3.11+ project structure and type hints
- pytest fixtures, markers, CLI options, skip gates, and reporting hooks
- Playwright UI automation with page objects
- Selenium UI automation with page objects
- API test coverage for an e-commerce product catalog
- Python practice code for language refresh and interview warm-up
- Failure artifacts: screenshots for Selenium/Playwright and Playwright trace files

## Project Layout

```text
automation_interview_demo/
  pytest.ini              # Markers and default pytest behavior
  requirements.txt        # Python dependencies
  framework/
    config.py              # Environment and runtime settings
    driver_factory.py      # Selenium browser creation
    pages/                 # Page objects for UI flows
    utils/                 # Retry, data, and assertion helpers
  tests/
    api/                   # API examples
    playwright/            # Playwright UI examples
    selenium/              # Selenium UI examples
    test_python_practice.py
  python_practice/         # Python refresher examples
```

## Architecture

```text
pytest tests
  -> pytest fixtures in tests/conftest.py
  -> framework config, page objects, API clients, and data builders
  -> browser UI or HTTP API of the application under test
```

The tests remain thin and readable. Framework code owns configuration, driver
creation, page interactions, API calls, wait/retry behavior, and test data.
That split is intentional: as the product grows, tests describe business risk
while the framework absorbs implementation details.

## Setup

Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m playwright install chromium
```

Optional: start the local shopping app in another terminal:

```powershell
cd ..\Online_Shopping
npm start
```

The tests default to `http://localhost:3000`, matching the local app in this
workspace.

## Run Examples

Fast Python refresher tests:

```powershell
python -m pytest tests/test_python_practice.py -q
```

API tests:

```powershell
python -m pytest tests/api -q --base-url http://localhost:3000
```

Playwright smoke tests:

```powershell
python -m pytest tests/playwright -q --browser chromium --headed false
```

Selenium smoke tests:

```powershell
python -m pytest tests/selenium -q --browser chrome
```

Generate an HTML report:

```powershell
python -m pytest -m "smoke or api" --html=reports/report.html --self-contained-html
```

If the target app is not reachable, API and UI tests skip cleanly instead of
failing during setup. This makes the project safer to run in CI smoke stages
where services may be provisioned separately.

## Interview Framing

For a QA tech lead interview, explain the framework in layers:

1. Business layer: tests describe checkout/catalog/admin behaviors.
2. Test layer: pytest markers separate smoke, regression, API, UI.
3. Page/API layer: page objects and API clients hide implementation details.
4. Driver layer: browser creation, config, timeouts, screenshots, tracing.
5. Platform layer: CI parallelism, artifacts, flaky-test quarantine, ownership.

The code is intentionally small, but the design scales to global e-commerce:
locales, currencies, payments, inventory, fraud, order states, and service/API
contracts can all be added without rewriting test style.
