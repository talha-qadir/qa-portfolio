# Test plan — OrangeHRM public demo

## Objective
Check whether users can authenticate, access the employee list, find existing employees by ID and clear filters. An unauthenticated session should not reach protected pages.

## Scope
- Valid login; invalid password; required fields and password masking.
- Protected page access and logout.
- PIM employee-list navigation, matching and non-matching ID search, filter reset.

Out of scope: data creation or deletion on the shared demo, real payroll, employee data correctness, role assignment, API and database testing, load testing, security assessment and production release certification.

## Environment
OrangeHRM public Open Source demo, Chromium, Python, Playwright and Pytest. Use only the publicly provided account or an authorized local deployment. Test credentials are supplied at runtime.

## Risk and coverage

| Risk | Priority | Coverage |
| --- | --- | --- |
| Invalid or missing credentials allow access | High | HRM-02–05, HRM-07 |
| Valid user cannot access dashboard | High | HRM-01 |
| Logged-out session retains access | High | HRM-08 |
| Employee list is inaccessible | High | HRM-09 |
| ID filter returns the wrong record | High | HRM-10 |
| Empty results or filter reset mislead users | Medium | HRM-11–12 |
| Password appears as plain text | Medium | HRM-06 |

Risk priorities are proposed for this practice scope, not an OrangeHRM product severity assessment.

## Test execution
Run smoke first to confirm access. Execute regression in fresh contexts, serially to limit load on the shared demo. Wait for the initial employee-list request and the requested search response before checking UI results. Compare each result with the linked expected result. Investigate failures with the screenshot, trace and test output. Do not report environment or data failures as confirmed application defects.

Entry criteria: demo available, authorized credentials supplied, installed browser. Exit criteria: all selected tests executed, results recorded, any failed or blocked cases identified. Do not claim release readiness from this sample.
