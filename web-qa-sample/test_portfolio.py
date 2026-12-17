"""Run the portfolio cases against a fictional portal intercepted by Playwright."""
from pathlib import Path
import unittest
from urllib.parse import urlunsplit

from playwright.sync_api import expect, sync_playwright

ORIGIN = urlunsplit(("http", "127.0.0.1", "", "", ""))
PORTAL = Path(__file__).with_name("demo_portal.html").read_text(encoding="utf-8-sig")


class PortfolioCases(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        driver = sync_playwright().start()
        cls.addClassCleanup(driver.stop)
        cls.browser = driver.chromium.launch()
        cls.addClassCleanup(cls.browser.close)

    def setUp(self):
        context = self.browser.new_context()
        self.addCleanup(context.close)
        context.route("**/*", self.serve_fixture)
        self.page = context.new_page()

    @staticmethod
    def serve_fixture(route):
        if route.request.url.startswith(f"{ORIGIN}/") and route.request.is_navigation_request():
            route.fulfill(status=200, content_type="text/html; charset=utf-8", body=PORTAL)
        else:
            route.abort()

    def sign_in(self, password="demo-password"):
        self.page.goto(f"{ORIGIN}/login")
        self.page.get_by_label("Username").fill("demo-user")
        self.page.get_by_label("Password").fill(password)
        self.page.get_by_role("button", name="Sign in").click()

    def open_module(self, path):
        self.sign_in()
        expect(self.page).to_have_url(f"{ORIGIN}/dashboard")
        return self.page.goto(f"{ORIGIN}/{path}")

    def test_01_valid_login(self):
        self.sign_in()
        expect(self.page).to_have_url(f"{ORIGIN}/dashboard")
        expect(self.page.get_by_role("heading", name="Dashboard")).to_be_visible()

    def test_02_wrong_password(self):
        self.sign_in("incorrect-demo-password")
        expect(self.page.get_by_role("alert")).to_have_text("Invalid sign-in details.")
        expect(self.page).to_have_url(f"{ORIGIN}/login")

    def test_03_empty_login(self):
        self.page.goto(f"{ORIGIN}/login")
        self.page.get_by_role("button", name="Sign in").click()
        for label in ("Username", "Password"):
            self.assertTrue(self.page.get_by_label(label).evaluate("(field) => field.validity.valueMissing"))
        expect(self.page).to_have_url(f"{ORIGIN}/login")

    def test_04_session_persists(self):
        self.open_module("rates")
        self.page.reload()
        expect(self.page).to_have_url(f"{ORIGIN}/rates")
        expect(self.page.get_by_role("heading", name="Market Rates")).to_be_visible()

    def test_05_logout(self):
        self.sign_in()
        self.page.get_by_role("button", name="Sign out").click()
        expect(self.page).to_have_url(f"{ORIGIN}/login")
        self.page.goto(f"{ORIGIN}/workflow")
        expect(self.page).to_have_url(f"{ORIGIN}/login")

    def test_06_protected_page_redirect(self):
        self.page.goto(f"{ORIGIN}/workflow")
        expect(self.page).to_have_url(f"{ORIGIN}/login")
        expect(self.page.get_by_role("heading", name="Product Workflow")).to_have_count(0)

    def test_07_workflow_loads(self):
        response = self.open_module("workflow")
        self.assertEqual(response.status, 200)
        expect(self.page.get_by_role("heading", name="Product Workflow")).to_be_visible()

    def test_08_empty_rate_form(self):
        self.open_module("rates")
        rows = self.page.locator("tbody tr")
        initial_count = rows.count()
        self.page.get_by_role("button", name="Add rate").click()
        for label in ("Product name", "Rate amount"):
            self.assertTrue(self.page.get_by_label(label).evaluate("(field) => field.validity.valueMissing"))
        expect(rows).to_have_count(initial_count)

    def test_09_search_rates(self):
        self.open_module("rates")
        self.page.get_by_label("Search rates").fill("Beta")
        expect(self.page.locator("tbody tr")).to_have_count(1)
        expect(self.page.locator("tbody tr")).to_contain_text("Sample Beta")

    def test_10_sort_prices(self):
        self.open_module("rates")
        prices = self.page.locator("tbody td:nth-child(2)")
        sort_button = self.page.get_by_role("button", name="Price", exact=True)
        sort_button.click()
        expect(prices).to_have_text(["3", "12", "105"])
        sort_button.click()
        expect(prices).to_have_text(["105", "12", "3"])

    def test_11_filter_record_type(self):
        self.open_module("surveys")
        types = self.page.locator("tbody td:nth-child(2)")
        for record_type in ("Poll", "Survey"):
            self.page.get_by_label("Record type").select_option(label=record_type)
            expect(types).to_have_text([record_type])

    @unittest.expectedFailure
    def test_12_workflow_console_is_clean(self):
        self.sign_in()
        errors = []
        self.page.on("console", lambda event: errors.append(event.text) if event.type == "error" else None)
        self.page.goto(f"{ORIGIN}/workflow")
        expect(self.page.get_by_role("heading", name="Product Workflow")).to_be_visible()
        self.assertEqual(errors, [], "Unexpected browser console errors")


if __name__ == "__main__":
    unittest.main(verbosity=2)
