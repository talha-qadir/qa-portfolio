# Marketplace and Escrow QA Portfolio Sample

This sample contains nine cases across escrow, disbursement, listing expiry, and disputes. The Playwright tests use a fictional fixture served through browser request interception. The demo needs no application server or account and makes no external payment requests.

- **Sample-Test-Cases.xlsx** contains the cases, priorities, test types, historical evidence, and matching demo tests.
- **test_portfolio.py** runs the nine cases in Chromium.
- **demo_marketplace.html** contains the fictional marketplace and escrow workflows.

## Run the demo

From this directory, run the following with Python installed.

```sh
python -m pip install playwright
python -m playwright install chromium
python -m unittest -v test_portfolio
```

All nine checks should pass. The auto-close check passes when it detects the fixture's intentionally missing refund request. The expected product behavior for that case is still to create a refund request.

## Historical evidence and demo outcomes

The saved results supported the standard versus milestone UI check. The inactivity freeze was recorded as a unit-test pass. The QA report recorded a failure when automatic closure created no refund request. Six other cases remain **Not Verified** historically. In particular, the listing-expiry result was informational and explicitly called for manual verification.

The demo uses fictional credits, dates, and thresholds. Payout and dispute decisions create simulated instructions. They do not show settlement through a payment provider.

## Automatic closure and refunds

The automatic closure case verifies the escrow status and refund-request count separately. The fixture reaches Closed and records zero refund requests, reproducing the behavior documented in the historical report.
