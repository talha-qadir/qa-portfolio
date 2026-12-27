import os

import pytest
from playwright.sync_api import expect

from pages.dashboard_page import DashboardPage
from pages.employee_list_page import EmployeeListPage
from pages.login_page import LoginPage


@pytest.fixture(scope="session")
def hrm_url():
    return os.environ.get(
        "ORANGEHRM_BASE_URL", "https://opensource-demo.orangehrmlive.com"
    ).rstrip("/")


@pytest.fixture(scope="session")
def demo_credentials():
    username = os.environ.get("ORANGEHRM_USERNAME")
    password = os.environ.get("ORANGEHRM_PASSWORD")
    if not username or not password:
        pytest.fail(
            "Set ORANGEHRM_USERNAME and ORANGEHRM_PASSWORD to the authorized demo credentials.",
            pytrace=False,
        )
    return username, password


@pytest.fixture
def login_page(page, hrm_url):
    page.set_default_timeout(15_000)
    expect.set_options(timeout=10_000)
    login = LoginPage(page, hrm_url)
    login.open()
    return login


@pytest.fixture
def dashboard(login_page, demo_credentials):
    login_page.sign_in(*demo_credentials)
    dashboard_page = DashboardPage(login_page.page)
    dashboard_page.expect_loaded()
    return dashboard_page


@pytest.fixture
def employee_list(dashboard):
    dashboard.open_pim()
    employee_page = EmployeeListPage(dashboard.page)
    employee_page.expect_loaded()
    return employee_page
