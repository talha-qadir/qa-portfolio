# OrangeHRM UI automation

A Playwright/Python practice project against the public OrangeHRM demo, separate from my professional client work. It covers login, session access and employee-list filtering.

**Application:** [OrangeHRM public demo](https://opensource-demo.orangehrmlive.com/web/index.php/auth/login)

## Coverage

| Area | Cases |
| --- | ---: |
| Login, validation and session | 8 |
| Employee list, search and reset | 4 |
| Total | 12 |

The suite uses Pytest, page objects, Playwright's waiting assertions and a fresh browser context per test. Smoke and regression markers allow targeted runs. Scripts were developed with AI assistance.

The public demo is shared. The tests read employee-list data only; they do not add, change or delete records. Use the advertised public demo account or an authorized test instance only. Credentials are configured at runtime and are not committed.

## Execution results

27 December 2026: 12/12 cases passed on the live demo in headless Chromium after correcting a logout locator and PIM search synchronization. See the [execution summary](docs/execution-summary.md) and [Pytest HTML report](docs/execution-report.html).

## Run locally (Windows PowerShell)

From this directory:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m playwright install chromium
$env:ORANGEHRM_USERNAME = Read-Host "Demo username"
$env:ORANGEHRM_PASSWORD = Read-Host "Demo password"
python -m pytest --html=reports/report.html --self-contained-html --screenshot=only-on-failure --tracing=retain-on-failure
```

Use the demo credentials displayed on the login page. The password entry above is a local environment variable, not a repository setting. Use a dedicated demo account, not personal or employer credentials. For an independently hosted authorized instance, set `ORANGEHRM_BASE_URL` to its origin (without the login path).

To run only the essential smoke checks:

```powershell
python -m pytest -m smoke
```

To watch the browser:

```powershell
python -m pytest --headed
```

Open the generated HTML report in a browser. Failure screenshots and traces are kept locally in `test-results/`; do not publish artifacts containing credentials or data from the demo.

## Project files

- `pages/` — reusable page locators and actions
- `tests/` — test cases and shared fixtures
- `docs/test-plan.md` — scope, risks and criteria
- `docs/test-cases.md` — manual cases mapped to automated methods
- `docs/defect-report-template.md` — reporting format, not a claimed defect
- `docs/execution-summary.md` — execution status and limitations

## Limitations

The public demo can reset, change its sample employee data or go offline. These are test-environment risks, not automatically product defects. This is UI coverage, not a backend/API or production release assessment. CI is not configured in this project yet.
