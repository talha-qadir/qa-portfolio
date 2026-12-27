import re

from playwright.sync_api import Page, expect


class LoginPage:
    def __init__(self, page: Page, base_url: str):
        self.page = page
        self.base_url = base_url
        self.username = page.locator('input[name="username"]')
        self.password = page.locator('input[name="password"]')
        self.submit = page.get_by_role("button", name="Login", exact=True)

    def open(self):
        self.page.goto(f"{self.base_url}/web/index.php/auth/login")
        expect(self.submit).to_be_visible()

    def sign_in(self, username: str, password: str):
        self.username.fill(username)
        self.password.fill(password)
        self.submit.click()

    def expect_login(self):
        expect(self.page).to_have_url(
            re.compile(r"/auth/login(?:[?#].*)?$")
        )
        expect(self.submit).to_be_visible()

    def required_messages(self):
        return self.page.get_by_text("Required", exact=True)
