import pytest
from playwright.sync_api import expect


@pytest.mark.smoke
def test_hrm_09_employee_list_opens(employee_list):
    employee_list.expect_loaded()
    expect(employee_list.reset_button).to_be_enabled()


@pytest.mark.regression
def test_hrm_10_search_existing_employee_id(employee_list):
    employee_id = employee_list.first_record_id()
    assert employee_id, "Expected a non-empty employee ID in demo data"
    employee_list.search_by_id(employee_id)
    employee_list.expect_only_id(employee_id)


@pytest.mark.regression
def test_hrm_11_search_unknown_employee_id(employee_list):
    # A synthetic ID, not a person's identifier. Public data may change.
    employee_list.search_by_id("QA9X7Z8K2")
    employee_list.expect_no_results()


@pytest.mark.regression
def test_hrm_12_reset_employee_filter(employee_list):
    employee_list.employee_id.fill("QA9X7Z8K2")
    employee_list.reset()
    expect(employee_list.employee_id).to_have_value("")
    expect(employee_list.search_button).to_be_enabled()
