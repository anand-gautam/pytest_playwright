import re

common_loc = {
    "btn_submit": {"type": "css", "value": "button[type='submit']"},
    "btn_home": {"type": "role", "role": "button", "name": "Home"},
}

landing_page_loc = {
    "main_header": {"type": "css", "value": ".mainHeading"},
    "btn_customer_login": {"type": "role", "role": "button", "name": "Customer Login"},
    "btn_home": {"type": "role", "role": "button", "name": "Home"},
    "btn_manager_login": {"type": "role", "role": "button", "name": "Bank Manager Login"},
}

manager_page_loc = {
    "btn_add_customer": {"type": "role", "role": "button", "name": "Add Customer"},
    "btn_open_account": {"type": "role", "role": "button", "name": "Open Account"},
    "btn_customers_list": {"type": "role", "role": "button", "name": "Customers"},
}

customer_page_loc = {
    "input_first_name": {"type": "role", "role": "textbox", "name": "First Name"},
    "input_last_name": {"type": "role", "role": "textbox", "name": "Last Name"},
    "input_post_code": {"type": "role", "role": "textbox", "name":  "Post Code"},
}

customer_list_page_loc = {
    "customer_search_box": {"type": "placeholder", "value": "Search Customer"},
    "customer_table": {"type": "css", "value": "table tr"}
}

account_opening_page_loc = {
    "customer_name": {"type": "id", "value": "#userSelect"},
    "currency": {"type": "id", "value": "#currency"},
}

customer_login_page_loc = {
    # "select_account": {"type": "id", "value": "#accountSelect"},
    # "select_account": {"type": "css", "value": "select[name='accountSelect']"},
    "select_account": { "type": "role", "role": "combobox", "name": "accountSelect"},
    "label_account": {"type": "xpath", "value": "(//strong[@class='ng-binding'])[1]"},
    "label_initial_balance": {"type": "xpath", "value": "(//strong[@class='ng-binding'])[2]"},
    "label_currency": {"type": "xpath", "value": "(//strong[@class='ng-binding'])[3]"},
    "btn_deposit": {"type": "role", "role": 'button', "name": re.compile(r"Deposit", re.IGNORECASE)},
    "input_amount": {"type": "css", "value": "input[placeholder='amount']"},
    "msg_deposited": {"type": "css", "value": "span[ng-show='message']"},
    "btn_withdrawn": {"type": "role", "role": "button", "name": re.compile(r"Withdrawn", re.IGNORECASE)},
    "input_withdrawal_amount": {"type": "xpath", "value": "//label[contains(text() , 'to be Withdrawn')]/..//input[@placeholder='amount']"},

}

ALL_LOCATORS = {
    **common_loc,
    **landing_page_loc,
    **manager_page_loc,
    **customer_page_loc,
    **customer_list_page_loc,
    **account_opening_page_loc,
}


