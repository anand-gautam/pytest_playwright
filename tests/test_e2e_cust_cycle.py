import allure
import pytest

from pages.account_opening_page import AccountOpenPage
from pages.add_customer_page import AddCustomerPage
from pages.customer_list_page import CustomerListPage
from pages.customer_login_page import CustomerLoginPage
from pages.landing_page import LandingPage
from pages.manager_page import ManagerPage
from testdata.test_data import *
from utils_common import test_utils



@pytest.mark.regression
def test_e2e_customer_cycle(page):
    with allure.step("Initialize page objects"):
        manager_page = ManagerPage(page)
        landing_page = LandingPage(page)
        customer_page = AddCustomerPage(page)
        customer_list_page = CustomerListPage(page)
        account_open_page = AccountOpenPage(page)
        customer_login_page = CustomerLoginPage(page)
    with allure.step("Generate Test Data"):
        first_name = test_utils.get_random_item(first_names)
        last_name = test_utils.get_random_item(last_names)
        po_code = test_utils.get_random_item(post_codes)
        full_name = first_name + " " + last_name
    with allure.step("Create Customer"):
        landing_page.click_manager_login()
        manager_page.manager_page_assertions()
        manager_page.click_add_customer()
        customer_page.add_customer(first_name, last_name, po_code)
        manager_page.click_customer_list()
        customer_list_page.customer_page_check(first_name)
    with allure.step("Open new account for the created customer"):
        manager_page.click_open_account()
        account_no = account_open_page.open_account(full_name, "Dollar")
        landing_page.click_home()
    with allure.step("Fetch newly created customer details"):
        landing_page.click_customer_login()
        customer_login_page.select_customer(full_name)
        print("full_name: ", full_name)
        customer_login_page.select_account_number(account_no)
        customer_login_page.get_account_summary(account_no, "0", "Dollar")
    with allure.step("Make transactions"):
        customer_login_page.deposit_amount("1000")
        customer_login_page.get_account_summary(account_no, "1000", "Dollar")
        customer_login_page.withdraw_amount("500")
        customer_login_page.get_account_summary(account_no, "500", "Dollar")
        landing_page.click_home()
    with allure.step("Delete customer"):
        landing_page.click_manager_login()
        manager_page.click_customer_list()
        manager_page.get_corresponding_account_number_from_customer_list(first_name, 4).click()
        manager_page.customer_delete_check(first_name, 4, account_no)

