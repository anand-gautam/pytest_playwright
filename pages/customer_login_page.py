import time

from playwright.sync_api import expect, Page

from pages import customer_page_loc
from pages.add_customer_page import AddCustomerPage
from pages.base_page import BasePage
from pages.shared_components import SharedLocators


class CustomerLoginPage():
    def __init__(self, page: Page):
        self.page = page
        self.shared_locators = SharedLocators(page)

        # LOCATORS
        self.cust_login_pg_customer_name = page.locator("#userSelect")
        self.cust_login_pg_select_account = page.locator("#accountSelect")
        self.cust_login_pg_lbl_account_no = page.locator("(//strong[@class='ng-binding'])[1]")
        self.cust_login_pg_lbl_initial_balance = page.locator("(//strong[@class='ng-binding'])[2]")
        self.cust_login_pg_lbl_currency = page.locator("(//strong[@class='ng-binding'])[3]")
        self.cust_login_pg_btn_deposit =  page.get_by_role("button", name="Deposit")
        self.cust_login_pg_btn_withdrawal = page.get_by_role("button", name="Withdrawl")
        self.cust_login_pg_btn_transactions = page.get_by_role("button", name="Transactions")
        self.cust_login_pg_input_deposit_amount = page.locator("input[placeholder='amount']")
        self.cust_login_pg_input_withdraw_amount = page.locator("//label[contains(text() , 'to be Withdrawn')]/..//input[@placeholder='amount']")



    def select_customer(self, full_name):
        self.cust_login_pg_customer_name.select_option(full_name)
        self.shared_locators.shared_btn_submit.click()


    def select_account_number(self, account_number):
        self.cust_login_pg_select_account.select_option(account_number)



    def get_account_summary(self, account_number, initial_balance, tx_currency):
        print(self.cust_login_pg_lbl_account_no.text_content())
        print(self.cust_login_pg_lbl_initial_balance.text_content())
        print(self.cust_login_pg_lbl_currency.text_content())

        expect(self.cust_login_pg_lbl_account_no).to_have_text(account_number)
        expect(self.cust_login_pg_lbl_initial_balance).to_have_text(initial_balance)
        expect(self.cust_login_pg_lbl_currency).to_have_text(tx_currency)

    def deposit_amount(self, amount: str):
        self.cust_login_pg_btn_deposit.click()
        self.cust_login_pg_input_deposit_amount.fill(amount)
        self.shared_locators.shared_btn_submit.click()

    def withdraw_amount(self, amount: str):
        self.cust_login_pg_btn_withdrawal.click()
        self.cust_login_pg_input_withdraw_amount.fill(amount)
        self.shared_locators.shared_btn_submit.click()







