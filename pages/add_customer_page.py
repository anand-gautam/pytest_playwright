import time

from playwright.sync_api import expect, Page

from pages import common_loc, customer_page_loc, landing_page_loc, manager_page_loc
from pages.base_page import BasePage
from pages.shared_components import SharedLocators
from testdata.test_data import *
from utils_common.locator_resolver import LocatorResolver
from utils_common import test_utils


class AddCustomerPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.page = page
        self.shared_locators = SharedLocators(page)
        # self.helper = HandleDialog(page)

        # LOCATORS
        self.cust_pg_first_name = page.get_by_role("textbox", name="First Name")
        self.cust_pg_last_name = page.get_by_role("textbox", name="Last Name")
        self.cust_pg_post_code = page.get_by_role("textbox", name="Post Code")


    def add_customer(self, f_name, l_name, p_code):
        self.cust_pg_first_name.fill(f_name)
        self.cust_pg_last_name.fill(l_name)
        self.cust_pg_post_code.fill(p_code)
        self.handle_dialog('accept', get_msg=True)
        self.shared_locators.shared_btn_submit.click()









