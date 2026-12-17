"""Run nine marketplace cases against a fictional Playwright fixture."""
from pathlib import Path
import unittest
from urllib.parse import urlunsplit

from playwright.sync_api import expect, sync_playwright

ORIGIN = urlunsplit(("http", "127.0.0.1", "", "", ""))
FIXTURE = Path(__file__).with_name("demo_marketplace.html").read_text(encoding="utf-8-sig")


class MarketplaceCases(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        driver = sync_playwright().start()
        cls.addClassCleanup(driver.stop)
        cls.browser = driver.chromium.launch()
        cls.addClassCleanup(cls.browser.close)

    @staticmethod
    def serve_fixture(route):
        if route.request.is_navigation_request() and route.request.url == f"{ORIGIN}/":
            route.fulfill(status=200, content_type="text/html; charset=utf-8", body=FIXTURE)
        else:
            route.abort()

    def open_demo(self):
        context = self.browser.new_context()
        self.addCleanup(context.close)
        context.route("**/*", self.serve_fixture)
        page = context.new_page()
        page.goto(f"{ORIGIN}/")
        expect(page.get_by_role("heading", name="Marketplace QA Demo")).to_be_visible()
        return page

    @staticmethod
    def file_dispute(page):
        page.get_by_label("Dispute reason").fill("Fictional delivery did not match the description.")
        page.get_by_role("button", name="File dispute").click()

    def test_01_deal_type(self):
        page = self.open_demo()
        title = page.get_by_label("Milestone title")
        expect(title).to_be_hidden()
        page.get_by_label("Deal type").select_option(label="Milestone")
        expect(title).to_be_visible()
        page.get_by_label("Deal type").select_option(label="Standard")
        expect(title).to_be_hidden()

    def test_02_inactivity_freeze(self):
        page = self.open_demo()
        age = page.get_by_label("Escrow age in days")
        sweep = page.get_by_role("button", name="Check inactivity")
        age.fill("44")
        sweep.click()
        expect(page.locator("#escrow-status")).to_have_text("Active")
        age.fill("45")
        sweep.click()
        expect(page.locator("#escrow-status")).to_have_text("Frozen")
        expect(page.locator("#frozen-date")).to_have_text(page.get_by_label("Demo date").input_value())
        page.get_by_label("Demo date").fill("2030-06-11")
        sweep.click()
        expect(page.locator("#frozen-date")).to_have_text("2030-06-10")

    def test_03_eligible_payout(self):
        page = self.open_demo()
        page.get_by_label("Amount in demo credits").fill("100")
        expect(page.locator("#transfers")).to_have_text("0")
        page.get_by_role("button", name="Approve milestone").click()
        expect(page.locator("#payout-status")).to_have_text("Payout queued")
        expect(page.locator("#transfers")).to_have_text("1")

    def test_04_high_value_review(self):
        page = self.open_demo()
        page.get_by_label("Amount in demo credits").fill("1000")
        expect(page.get_by_text("Approval requires review before payout.")).to_be_visible()
        page.get_by_role("button", name="Approve milestone").click()
        expect(page.locator("#payout-status")).to_have_text("Review pending")
        expect(page.locator("#transfers")).to_have_text("0")

    def test_05_missing_refund_detected(self):
        page = self.open_demo()
        page.get_by_label("Escrow age in days").fill("110")
        page.get_by_role("button", name="Check inactivity").click()
        expect(page.locator("#escrow-status")).to_have_text("Closure review complete")
        page.get_by_role("button", name="Finalize automatic closure").click()
        expect(page.locator("#escrow-status")).to_have_text("Closed")
        expect(page.locator("#requests")).to_have_text("0")

    def test_06_offer_before_expiry(self):
        page = self.open_demo()
        page.get_by_label("Demo time").fill("2030-06-10T11:59")
        expect(page.locator("#listing-status")).to_have_text("Active")
        page.get_by_label("Offer credits").fill("100")
        page.get_by_role("button", name="Submit offer").click()
        expect(page.get_by_role("alert")).to_have_text("Offer accepted.")
        expect(page.locator("#offers")).to_have_text("1")

    def test_07_expired_listing_rejects_offer(self):
        page = self.open_demo()
        age = page.get_by_label("Demo time")
        for demo_time in ("2030-06-10T12:00", "2030-06-10T12:01"):
            with self.subTest(demo_time=demo_time):
                age.fill(demo_time)
                page.get_by_label("Offer credits").fill("100")
                expect(page.locator("#listing-status")).to_have_text("Expired")
                page.get_by_role("button", name="Submit offer").click()
                expect(page.get_by_role("alert")).to_have_text("Listing expired. Offer rejected.")
                expect(page.locator("#offers")).to_have_text("0")

    def test_08_dispute_freezes_funds(self):
        page = self.open_demo()
        expect(page.locator("#funds-status")).to_have_text("Held")
        self.file_dispute(page)
        expect(page.locator("#dispute-status")).to_have_text("Open")
        expect(page.locator("#funds-status")).to_have_text("Frozen")

    def test_09_resolution_follows_decision(self):
        for decision, status, recipient in (
            ("seller", "Release queued", "Demo seller"),
            ("buyer", "Refund queued", "Demo buyer"),
        ):
            with self.subTest(decision=decision):
                page = self.open_demo()
                expect(page.get_by_role("button", name="Apply decision")).to_be_disabled()
                self.file_dispute(page)
                page.get_by_label("Approved decision").select_option(decision)
                page.get_by_role("button", name="Apply decision").click()
                expect(page.locator("#dispute-status")).to_have_text("Resolved")
                expect(page.locator("#funds-status")).to_have_text(status)
                expect(page.locator("#recipient")).to_have_text(recipient)
                expect(page.get_by_role("button", name="Apply decision")).to_be_disabled()


if __name__ == "__main__":
    unittest.main(verbosity=2)
