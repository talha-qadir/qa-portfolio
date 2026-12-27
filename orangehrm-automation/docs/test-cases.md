# Test cases

Preconditions: the authorized public or local demo is available. Each case uses a fresh browser session unless the steps include logout. Common login steps: open the login page, enter the advertised demo credentials, submit, confirm dashboard.

| ID | Priority | Type | Steps | Expected result | Automation method |
| --- | --- | --- | --- | --- | --- |
| HRM-01 | High | Smoke | Sign in with the valid demo account. | Dashboard loads. | test_hrm_01_valid_login |
| HRM-02 | High | Negative | Enter valid demo username and a deliberately incorrect password once; submit. | Invalid-credentials message; login remains required. | test_hrm_02_invalid_password |
| HRM-03 | High | Negative | Leave both fields empty; submit. | Both fields have Required messages; no login. | test_hrm_03_empty_credentials |
| HRM-04 | High | Negative | Enter a placeholder password, leave username empty; submit. | Username is marked Required; no login. | test_hrm_04_missing_username |
| HRM-05 | High | Negative | Enter a placeholder username, leave password empty; submit. | Password is marked Required; no login. | test_hrm_05_missing_password |
| HRM-06 | Medium | Functional | Inspect password field; enter a placeholder value. | Password field remains masked by default. | test_hrm_06_password_is_masked |
| HRM-07 | High | Negative | Without signing in, navigate directly to the employee-list URL. | Redirect to login. | test_hrm_07_protected_route_redirects |
| HRM-08 | High | Smoke/session | Sign in, open user menu, log out, then revisit dashboard URL. | Login page is shown; protected dashboard cannot be opened. | test_hrm_08_logout_blocks_protected_route |
| HRM-09 | High | Smoke | Sign in; open PIM. | Employee-list filter form is visible and usable. | test_hrm_09_employee_list_opens |
| HRM-10 | High | Functional | Open PIM; read one existing employee ID from the list; search by that ID. | Exactly one matching ID is returned. | test_hrm_10_search_existing_employee_id |
| HRM-11 | Medium | Negative | Search PIM by a synthetic ID not present in sample data. | No records message; no result rows. | test_hrm_11_search_unknown_employee_id |
| HRM-12 | Medium | Functional | Enter a synthetic employee ID; click Reset. | Employee ID clears and Search remains usable. | test_hrm_12_reset_employee_filter |

The live demo's sample records are not copied into the portfolio. Case IDs are traceable to Python test names. All results are tracked in the execution summary.
