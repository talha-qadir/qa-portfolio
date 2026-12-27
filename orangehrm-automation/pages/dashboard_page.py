import re

from playwright.sync_api import Page, expect

from pages.employee_list_page import is_employee_list_response


class DashboardPage:
    def __init__(self, page: Page):
        self.page = page
        self.heading = page.get_by_role("heading", name="Dashboard", exact=True)

    def expect_loaded(self):
        expect(self.page).to_have_url(re.compile(r"/dashboard/index(?:[?#].*)?$"))
        expect(self.heading).to_be_visible(timeout=20_000)

    def open_pim(self):
        with self.page.expect_response(is_employee_list_response, timeout=30_000) as response_info:
            self.page.get_by_role("link", name="PIM", exact=True).click()
        response = response_info.value
        assert response.ok, f"Employee list request failed: HTTP {response.status}"
        response.finished()

    def logout(self):
        self.page.locator(".oxd-userdropdown-tab").click()
        self.page.get_by_role("menuitem", name="Logout", exact=True).click()
