# HR and Payroll QA Portfolio Sample

This sample covers eight test cases across employee permissions, geofenced attendance, and payroll. The Playwright scripts use a fictional demo portal served through browser request interception. No server, external account, or live application is required.

- **Sample-Test-Cases.xlsx** contains the cases, priorities, test types, historical observations, and matching demo checks.
- **test_portfolio.py** runs the eight checks in Chromium.
- **demo_portal.html** contains the fictional roles, employees, attendance request, and payroll records.

## Run the demo

From this folder, run the following with Python installed.

```sh
python -m pip install playwright
python -m playwright install chromium
python -m unittest -v test_portfolio
```

All eight automated checks should pass. The geofence and bank-detail tests deliberately detect defects built into the fixture. A passing demo check means the script detected the intended condition. The workbook keeps those outcomes separate from historical results.

## What this sample shows

- **Role permissions.** The historical workbook recorded passing employee-list checks for three roles. Historical direct-link access remains **Not Verified**. The demo uses a fictional role matrix and tests both the allowed and denied outcomes.
- **Geofence configuration.** The historical check confirmed polygon drawing, and the notes recorded a deviation from the required 200 m radius. The demo checks for the same visible gap.
- **Payroll export.** Three historical CSV values failed the expected bank-account format. This could affect payment processing. Official severity and downstream payment outcomes were unavailable. The demo uses intentionally invalid fictional strings. The check covers format, with no checksum or bank verification.
- **Net pay.** The original assertion used full basic salary. Rechecking the saved export with prorated basic salary reconciled the three rows. The fictional fixture also exercises nonzero overtime and uses decimal arithmetic for the comparison.
