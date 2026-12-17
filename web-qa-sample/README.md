# Web QA Portfolio Sample

This sample contains 12 test cases and a Playwright suite for a fictional admin portal. The original testing work was AI-assisted. I defined the testing scenarios and used AI to help write the scripts. The demo adapts those scenarios with fictional data.

## What to review

- **Sample-Test-Cases.xlsx** contains the cases, expected behavior, historical evidence, demo outcomes, and matching test methods.
- **test_portfolio.py** runs the 12 cases. It intercepts requests and serves the fixture in the browser. It requires no server, account, or connection to a live app.
- **demo_portal.html** provides the fictional login, Market Rates, Surveys and Polls, and Product Workflow screens.

## Run the demo

With Python installed, run these commands from this folder.

```sh
python -m pip install playwright
python -m playwright install chromium
python -m unittest -v test_portfolio
```

The expected result is **11 passes and one expected failure**. Case QA-012 expects a clean browser console. The demo intentionally emits an error on Product Workflow so that case fails while the independent HTTP 200 smoke check, QA-007, passes. The fixture supplies the demo's HTTP response.

## Historical results

The historical smoke log recorded HTTP 200 and one console error for Product Workflow. The workbook preserves those two observations separately. Historical status for the other ten scenarios remains **Not Verified**. Passing demo checks do not establish historical results.

QA-007 checks the navigation response and module heading. QA-012 checks whether the browser emits errors during that same navigation.
