import re
from urllib.parse import parse_qs, urlsplit

from playwright.sync_api import Page, Response, expect


def is_employee_list_response(response: Response, employee_id: str | None = None):
    url = urlsplit(response.url)
    if not url.path.endswith("/api/v2/pim/employees") or response.request.method != "GET":
        return False
    query = parse_qs(url.query)
    if employee_id is None:
        return "employeeId" not in query
    return query.get("employeeId") == [employee_id]


class EmployeeListPage:
    def __init__(self, page: Page):
        self.page = page
        self.heading = page.get_by_role("heading", name="Employee Information")
        self.employee_id = page.locator(".oxd-input-group").filter(
            has=page.get_by_text("Employee Id", exact=True)
        ).locator("input")
        self.search_button = page.get_by_role("button", name="Search", exact=True)
        self.reset_button = page.get_by_role("button", name="Reset", exact=True)
        self.rows = page.locator(".oxd-table-body .oxd-table-card")
        self.no_records = page.locator("span.oxd-text--span").filter(
            has_text=re.compile(r"^No Records Found$")
        )

    def expect_loaded(self):
        expect(self.page).to_have_url(re.compile(r"/pim/viewEmployeeList(?:[?#].*)?$"))
        expect(self.heading).to_be_visible()
        expect(self.employee_id).to_be_visible()
        expect(self.search_button).to_be_enabled()

    def search_by_id(self, employee_id: str):
        self.employee_id.fill(employee_id)
        # Wait for this filter request, not the initial unfiltered list.
        with self.page.expect_response(
            lambda response: is_employee_list_response(response, employee_id),
            timeout=30_000,
        ) as response_info:
            self.search_button.click()
        response = response_info.value
        assert response.ok, f"Employee list request failed: HTTP {response.status}"
        response.finished()

    def reset(self):
        self.reset_button.click()

    def first_record_id(self):
        # The first table column is the checkbox, followed by Employee Id.
        self.rows.first.wait_for(state="visible", timeout=15_000)
        return self.rows.first.locator(".oxd-table-cell").nth(1).inner_text().strip()

    def expect_only_id(self, employee_id: str):
        # Employee IDs are unique; wait for the filtered list to contain one row.
        expect(self.rows).to_have_count(1, timeout=15_000)
        expect(self.rows.first.locator(".oxd-table-cell").nth(1)).to_have_text(employee_id)

    def expect_no_results(self):
        expect(self.rows).to_have_count(0, timeout=20_000)
        expect(self.no_records).to_be_visible(timeout=20_000)
