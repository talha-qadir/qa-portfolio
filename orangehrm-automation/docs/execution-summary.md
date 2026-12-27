# Execution summary

**Date:** 27 December 2026  
**Application:** OrangeHRM public Open Source demo  
**Environment:** Linux, Python 3.12.16, Chromium 158.0.8127.0 (headless), Playwright 1.66.1, Pytest 9.2.0  
**Execution:** Serial, fresh browser context per test.

## Results

| Run | Passed | Failed | Duration |
| --- | ---: | ---: | ---: |
| Initial live run | 11 | 1 | 176.9s |
| Logout locator corrected | 11 | 1 | 178.4s |
| PIM synchronization corrected | 12 | 0 | 149.9s |

Final result: **12 passed, 0 failed, 0 errors, 0 skipped**. Two dependency deprecation warnings were reported; neither affected the results.

## Final case results

| ID | Result | Time (s) |
| --- | --- | ---: |
| HRM-01 | Pass | 13.24 |
| HRM-02 | Pass | 12.89 |
| HRM-03 | Pass | 8.40 |
| HRM-04 | Pass | 10.06 |
| HRM-05 | Pass | 9.59 |
| HRM-06 | Pass | 7.80 |
| HRM-07 | Pass | 12.61 |
| HRM-08 | Pass | 17.15 |
| HRM-09 | Pass | 14.83 |
| HRM-10 | Pass | 15.11 |
| HRM-11 | Pass | 14.60 |
| HRM-12 | Pass | 13.53 |

## Issues found during execution

- **HRM-08 — logout locator.** The first run could not locate Logout as a link. Live DOM inspection showed an anchor with an explicit menuitem role. Updated the locator to match that role; the logout scenario passed in both subsequent full runs.
- **HRM-11 — asynchronous employee-list loading.** A case that previously passed failed on the second run when an unfiltered list of 50 rows remained visible despite a no-records observation. Live inspection confirmed the filtered request returned HTTP 200 and zero rows when the initial list and filter requests completed in sequence. Added request-specific waiting for PIM navigation and search, and checked the final empty result and persistent no-records message. The final full run passed. The exact timing of the earlier failure is not asserted as a proven product defect.

These were automation reliability issues; no confirmed application defect is claimed.

## Environment notes

The standard Playwright browser download was unavailable in the development environment. A compatible Chromium package and the environment’s configured network proxy were used for the live runs. The temporary machine-specific launcher configuration is not part of the portfolio. The default documented installation uses Playwright’s own Chromium browser.

Raw screenshots, traces, demo credentials and sample employee records are not included. A generated [Pytest HTML report](execution-report.html) is included for the final run. This result applies only to the listed scenarios and the recorded environment/date, not to production quality or other browsers.
