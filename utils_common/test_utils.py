import random
import re


def get_random_item(items):
    return random.choice(items)

# class HandleDialog:
#     def __init__(self, page):
#         # self.dialog = dialog
#         # self.msg = msg
#         self.page = page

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