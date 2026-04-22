from playwright.sync_api import expect, Page

class SharedLocators:
    def __init__(self, page: Page):
        self.page = page

        self.shared_btn_home = page.get_by_role("button", name="Home")
        self.shared_btn_submit = page.locator("button[type='submit']")