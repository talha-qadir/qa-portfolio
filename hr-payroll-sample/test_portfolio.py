"""Run the portfolio cases against a fictional HR and payroll portal."""
import csv
from decimal import Decimal
from pathlib import Path
import re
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

    @staticmethod
    def serve_fixture(route):
        if route.request.url.startswith(f"{ORIGIN}/") and route.request.is_navigation_request():
            route.fulfill(status=200, content_type="text/html; charset=utf-8", body=PORTAL)
        else:
            route.abort()

    def open_as(self, role, path):
        context = self.browser.new_context(accept_downloads=True)
        self.addCleanup(context.close)
        context.route("**/*", self.serve_fixture)
        page = context.new_page()
        page.goto(f"{ORIGIN}/login")
        page.get_by_label("Demo role").select_option(role)
        page.get_by_role("button", name="Continue").click()
        expect(page.get_by_role("heading", name="Employees")).to_be_visible()
        page.goto(f"{ORIGIN}{path}")
        return page

    def payroll_rows(self):
        page = self.open_as("HR", "/payroll")
        with page.expect_download() as download:
            page.get_by_role("button", name="Export CSV").click()
        with download.value.path().open(encoding="utf-8-sig", newline="") as export:
            rows = list(csv.DictReader(export))
        self.assertEqual(len(rows), 2, "Expected both fictional payroll records")
        return rows

    def test_01_role_list_scope(self):
        scopes = {
            "Admin": ["DEMO-01", "DEMO-02", "DEMO-03"],
            "HR": ["DEMO-02"],
            "Supervisor": ["DEMO-01", "DEMO-03"],
        }
        for role, expected_ids in scopes.items():
            with self.subTest(role=role):
                page = self.open_as(role, "/employees")
                expect(page.locator("tbody td:first-child")).to_have_text(expected_ids)

    def test_02_direct_link_access(self):
        for path in ("/employees/create", "/employees/demo-01/edit"):
            with self.subTest(path=path):
                authorized = self.open_as("Admin", path)
                expect(authorized.get_by_role("heading", name="Employee form")).to_be_visible()
                restricted = self.open_as("Supervisor", path)
                expect(restricted.get_by_role("heading", name="Access denied")).to_be_visible()
                expect(restricted.get_by_role("button", name="Save employee")).to_have_count(0)

    def test_03_override_audit_details(self):
        page = self.open_as("HR", "/attendance/requests")
        expect(page.get_by_role("heading", name="Outside-geofence request")).to_be_visible()
        expect(page.locator("dd")).to_have_text(
            ["Approved field visit", "Demo Reviewer", "Location exception reviewed"]
        )
        expect(page.get_by_role("status")).to_have_text("Approved")

    def test_04_geofence_radius_gap(self):
        page = self.open_as("Admin", "/attendance/geofence")
        expect(page.get_by_role("heading", name="Geofence configuration")).to_be_visible()
        expect(page.get_by_role("button", name="Draw polygon")).to_be_visible()
        expect(page.get_by_label("Radius in meters")).to_have_count(0)

    def test_05_locked_controls(self):
        page = self.open_as("HR", "/payroll")
        expect(page.get_by_role("status")).to_have_text("Locked")
        expect(page.get_by_role("button", name="Export CSV")).to_be_visible()
        for action in ("Delete", "Recalculate"):
            expect(page.get_by_role("button", name=action, exact=True)).to_have_count(0)

    def test_06_overlap_rejected(self):
        page = self.open_as("HR", "/payroll")
        runs = page.get_by_role("table", name="Wage runs").locator("tbody tr")
        expect(runs).to_have_count(1)
        for start, end in (("2030-01-01", "2030-01-31"), ("2030-01-20", "2030-02-10")):
            with self.subTest(start=start, end=end):
                page.get_by_label("Start date").fill(start)
                page.get_by_label("End date").fill(end)
                page.get_by_role("button", name="Create wage run").click()
                expect(page.get_by_role("alert")).to_have_text("Period overlaps an existing wage run.")
                expect(runs).to_have_count(1)

    def test_07_invalid_iban_detected(self):
        rows = self.payroll_rows()
        invalid = [row["EmployeeID"] for row in rows if not re.fullmatch(r"SA[0-9]{22}", row["IBAN"])]
        self.assertEqual(invalid, ["DEMO-01", "DEMO-02"])

    def test_08_net_pay_reconciles(self):
        rows = self.payroll_rows()
        for row in rows:
            with self.subTest(employee=row["EmployeeID"]):
                prorated = Decimal(row["BasicSalaryProrated"])
                allowances = Decimal(row["Allowances"])
                deductions = Decimal(row["Deductions"])
                overtime = Decimal(row["OvertimePay"])
                net = Decimal(row["NetPay"])
                self.assertEqual(prorated + allowances - deductions + overtime, net)


if __name__ == "__main__":
    unittest.main(verbosity=2)
