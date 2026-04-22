import re
import time

from playwright.sync_api import Page

from pages import manager_page
from pages.add_customer_page import AddCustomerPage
from pages.base_page import BasePage
from pages.manager_page import ManagerPage
from pages.shared_components import SharedLocators
from utils_common.test_utils import handle_dialog


class AccountOpenPage(BasePage):
    def __init__(self, page: Page):
        # self.dialog_msg = None
        super().__init__(page)
        self.page = page
        self.add_customer_page = AddCustomerPage(self.page)
        self.manager_page = ManagerPage(self.page)
        self.account_num = None
        self.shared_locators = SharedLocators(page)
        # self.helper = HandleDialog(self.page)

        # LOCATORS
        self.ac_open_pg_customer_name = page.locator("#userSelect")
        self.ac_open_pg_currency = page.locator("#currency")

    def open_account(self, full_name, tx_currency="Dollar"):
        # Fill dropdowns
        time.sleep(2)
        self.ac_open_pg_customer_name.select_option(full_name)
        self.ac_open_pg_currency.select_option(tx_currency)
        self.handle_dialog("accept", get_msg=True)
        self.shared_locators.shared_btn_submit.click()
        self.account_num = self.account_number
        return self.account_num

        # Extract account number
        # match = re.search(r'\d+', self.dialog_msg or "")
        # if match:
        #     self.account_number = match.group()
        #     print(f"Account Number created is: {self.account_number}")
        #     return self.account_number
        # return None

        # Attach listener before the click
        # async with self.page.expect_event("dialog") as dialog_info:
        #     await self.get("btn_submit").click()
        #
        # dialog = await dialog_info.value
        # print("Dialog appeared:", dialog.message)
        #
        # self.dialog_msg = dialog.message
        # await dialog.accept()  # or dialog.dismiss() if needed
        #
        # # Extract account number
        # match = re.search(r'\d+', self.dialog_msg or "")
        # if match:
        #     self.account_number = match.group()
        #     print(f"Account Number created is: {self.account_number}")
        #     return self.account_number
        #
        # raise Exception("Dialog was captured but no account number found!")

    # def add_account(self):
    #     self.get("btn_submit").click()