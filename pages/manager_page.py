from playwright.sync_api import Page, expect

from pages import manager_page_loc
from pages.base_page import BasePage
from utils_common.locator_resolver import LocatorResolver


class ManagerPage():
    def __init__(self, page: Page):
        self.page = page

        # LOCATORS
        self.mgr_pg_btn_add_customer = page.get_by_role("button", name="Add Customer")
        self.mgr_pg_btn_open_account = page.get_by_role("button", name="Open Account")
        self.mgr_pg_btn_customers_list = page.get_by_role("button", name="Customers")
        self.mgr_pg_cell_data = 'td'

    def customer_tbl_columns(self, name: str):
        return self.page.locator("table tr", has_text=name)

    def manager_page_assertions(self):
        expect(self.mgr_pg_btn_add_customer).to_be_enabled()
        expect(self.mgr_pg_btn_open_account).to_be_enabled()
        expect(self.mgr_pg_btn_customers_list).to_be_enabled()

    def click_add_customer(self):
        self.mgr_pg_btn_add_customer.click()

    def click_customer_list(self):
        self.mgr_pg_btn_customers_list.click()

    def click_open_account(self):
        self.mgr_pg_btn_open_account.click()

    def get_corresponding_account_number_from_customer_list(self, f_name: str, idx: int):
        row_config = self.customer_tbl_columns(f_name)
        return row_config.locator(self.mgr_pg_cell_data).nth(idx)

    def customer_delete_check(self, f_name: str, idx: int, account_number: str):
        expect(self.get_corresponding_account_number_from_customer_list(f_name, idx)).not_to_have_text(account_number)