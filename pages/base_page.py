import re
import time

from playwright.sync_api import Page

from utils_common.locator_resolver import LocatorResolver
from . import ALL_LOCATORS


class BasePage:
    def __init__(self, page: Page):
        self.page = page
        self.resolver = LocatorResolver(page, ALL_LOCATORS)
        self.dialog_msg = None
        self.account_number = None

    # def get(self, name: str, from_map: dict = None):
    #     """Centralized locator retriever"""
    #     if from_map:
    #         # Only create a new resolver if we are overriding the map
    #         return LocatorResolver(self.page, from_map).get_locator(name)
    #     # Use the pre-existing resolver for better performance
    #     return self.resolver.get_locator(name)

    def get(self, name: str):
        return self.resolver.get_locator(name)


    # async def capture_dialog(self, trigger_action, accept=True, prompt_text=None):
    #     """
    #     Generic helper to capture and handle a dialog.
    #
    #     Args:
    #         trigger_action: a coroutine (e.g. lambda that clicks a button)
    #         accept: True to accept, False to dismiss
    #         prompt_text: optional text for prompt dialogs
    #     """
    #     async with self.page.expect_event("dialog") as dialog_info:
    #         await trigger_action()
    #     dialog = await dialog_info.value
    #     self.dialog_msg = dialog.message
    #     if accept:
    #         await dialog.accept(prompt_text)
    #     else:
    #         await dialog.dismiss()
    #     return self.dialog_msg

    # def handle_dialog(self, action="accept", prompt_text=None):
    #     def dialog_handler(dialog):
    #         self.dialog_msg = dialog.message
    #         if action == "accept":
    #             dialog.accept(prompt_text)
    #         else:
    #             dialog.dismiss()
    #         print(f"Dialog handled: {dialog.message}")
    #     # Attach handler before triggering dialog
    #     self.page.once("dialog", dialog_handler)


    def handle_dialog(self, action="accept", prompt_text=None, get_msg=False):
        def dialog_handler(dialog):
            msg = dialog.message
            account_number = None
            if get_msg:
                match = re.search(r"\d+", msg or "")
                account_number = match.group() if match else None

            if action == "accept":
                dialog.accept(prompt_text)
            else:
                dialog.dismiss()

            print(f"Dialog handled: {msg}, extracted: {account_number}")
            self.dialog_msg = msg
            self.account_number = account_number  # <-- persist here
            print(f"msg_txt: {self.account_number}")

        self.page.once("dialog", dialog_handler)

