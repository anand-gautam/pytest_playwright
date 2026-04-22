import pytest
from playwright.sync_api import Page, expect

import utils_common.test_utils
from pages import landing_page_loc
from pages.base_page import BasePage
from pages.shared_components import SharedLocators
from testdata import test_data
from utils_common.locator_resolver import LocatorResolver


class LandingPage():
    def __init__(self, page: Page):
        self.page = page
        self.shared_locators = SharedLocators(page)

        # LOCATORS
        self.land_pg_main_header = page.locator(".mainHeading")
        self.land_pg_btn_customer_login = page.get_by_role("button", name="Customer Login")
        # self.land_pg_home = page.get_by_role("button", name="Home")
        self.land_pg_btn_manager_login = page.get_by_role("button", name="Bank Manager Login")

    def landing_page_assertions(self):
        expect(self.land_pg_main_header).to_have_text(test_data.assertion_texts["landing_page_header"])
        expect(self.land_pg_btn_customer_login).to_be_enabled()
        expect(self.land_pg_btn_manager_login).to_be_enabled()
        expect(self.shared_locators.shared_btn_home).to_be_enabled()


    def click_customer_login(self):
        self.land_pg_btn_customer_login.click()

    def click_manager_login(self):
        self.land_pg_btn_manager_login.click()

    def click_home(self):
        self.shared_locators.shared_btn_home.click()


    @pytest.fixture
    def landing_page_session(self):
        self.landing_page_assertions()



