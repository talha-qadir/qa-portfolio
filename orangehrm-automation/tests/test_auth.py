import pytest
from playwright.sync_api import expect

from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage


@pytest.mark.smoke
def test_hrm_01_valid_login(login_page, demo_credentials):
    login_page.sign_in(*demo_credentials)
    DashboardPage(login_page.page).expect_loaded()


@pytest.mark.regression
def test_hrm_02_invalid_password(login_page, demo_credentials):
    username, _ = demo_credentials
    login_page.sign_in(username, "invalid-portfolio-demo-password")
    expect(login_page.page.get_by_text("Invalid credentials", exact=True)).to_be_visible()
    login_page.expect_login()


@pytest.mark.regression
def test_hrm_03_empty_credentials(login_page):
    login_page.submit.click()
    expect(login_page.required_messages()).to_have_count(2)
    login_page.expect_login()


@pytest.mark.regression
def test_hrm_04_missing_username(login_page):
    login_page.password.fill("placeholder")
    login_page.submit.click()
    expect(login_page.required_messages()).to_have_count(1)
    expect(login_page.page.locator(".oxd-input-group").filter(
        has=login_page.username
    ).get_by_text("Required", exact=True)).to_be_visible()
    login_page.expect_login()


@pytest.mark.regression
def test_hrm_05_missing_password(login_page):
    login_page.username.fill("placeholder")
    login_page.submit.click()
    expect(login_page.required_messages()).to_have_count(1)
    expect(login_page.page.locator(".oxd-input-group").filter(
        has=login_page.password
    ).get_by_text("Required", exact=True)).to_be_visible()
    login_page.expect_login()


@pytest.mark.regression
def test_hrm_06_password_is_masked(login_page):
    expect(login_page.password).to_have_attribute("type", "password")
    login_page.password.fill("portfolio-input")
    expect(login_page.password).to_have_attribute("type", "password")


@pytest.mark.regression
def test_hrm_07_protected_route_redirects(login_page, hrm_url):
    login_page.page.goto(f"{hrm_url}/web/index.php/pim/viewEmployeeList")
    login_page.expect_login()


@pytest.mark.smoke
def test_hrm_08_logout_blocks_protected_route(dashboard, hrm_url):
    dashboard.logout()
    login = LoginPage(dashboard.page, hrm_url)
    login.expect_login()
    dashboard.page.goto(f"{hrm_url}/web/index.php/dashboard/index")
    login.expect_login()
