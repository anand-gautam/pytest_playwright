from pages import landing_page_loc


class LocatorResolver:
    def __init__(self, page, locators):
        self.page = page
        self.locators = locators

    def get_locator(self, name):

        locator_def = self.locators.get(name)
        if locator_def is None:
            raise Exception(f"Locator '{name}' not found")

        locator_type = locator_def["type"]
        if locator_type in ["css", "xpath", "id", "select"]:
            return self.page.locator(locator_def["value"])
        elif locator_type == "role":
            return self.page.get_by_role(locator_def["role"], name=locator_def["name"])
        elif locator_type == "label":
            return self.page.get_by_label(locator_def["label"])
        elif locator_type == "text":
            return self.page.get_by_text(locator_def["value"])
        elif locator_type == "placeholder":
            return self.page.get_by_placeholder(locator_def["value"])
        elif locator_type == "test_id":
            return self.page.get_by_test_id(locator_def["value"])
        elif locator_type == "title":
            return self.page.get_by_title(locator_def["value"])
        elif locator_type == "alt_text":
            return self.page.get_by_alt_text(locator_def["value"])
        else:
            raise ValueError(f"Unknown locator type: {locator_type}")

