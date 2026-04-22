import time
from cmath import exp

from playwright.sync_api import expect

from pages import add_customer_page
from pages.add_customer_page import AddCustomerPage
from pages.base_page import BasePage


class CustomerListPage():
    def __init__(self, page):
        self.page = page
        self.add_customer_list_page = AddCustomerPage(self.page)

        # LOCATORS
        self.cust_list_pg_customer_search_box = page.get_by_placeholder("Search Customer")
        self.cust_list_pg_customer_table = page.locator("table tr")


    def customer_page_check(self, expected_name):
        expect(self.cust_list_pg_customer_search_box).to_be_visible()
        customer_row = self.cust_list_pg_customer_table.filter(has_text=expected_name)
        expect(customer_row).to_contain_text(expected_name)



